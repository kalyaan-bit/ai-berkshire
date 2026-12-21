#!/usr/bin/env python3
"""Stage-2 batches: which companies get a full /investment-checklist, where their reports go, and how far a run got.

    python3 tools/stage2.py select --name 2027-03-01-nifty50 --index nifty50 niftysmallcap100 [--verdict PASS REVIEW]
                                   [--add SYM ...] [--stale-days 180] [--date 2027-03-01] [--screen CSV]
    python3 tools/stage2.py status 2027-03-01-nifty50          # done / invalid / not started, and what to launch next
    python3 tools/stage2.py prompt 2027-03-01-nifty50 TITAN    # the exact per-company agent prompt (agents run this)
    python3 tools/stage2.py next 2027-03-01-nifty50 [-n 9]     # launch lines for the next wave; records launched_at
    python3 tools/stage2.py close 2027-03-01-nifty50 [--final] # after a wave: validate, summarise, index, git add
    python3 tools/stage2.py redate 2027-03-01-nifty50 [--date YYYY-MM-DD]   # move a not-yet-started batch to its run day
    python3 tools/stage2.py list

A Stage-2 batch (local/stage2/batches/{name}.json) is a named, dated list of companies chosen from a numbers screen:
    {"name", "date" (YYYY-MM-DD, used in every report file name), "rule" (how it was selected), "companies": [
        {"symbol", "company", "folder", "track", "industry", "stage1", "review", "fails",
         "roe", "ocf_ni", "profit_cagr", "pe_last_fy", "mcap_cr"}, ...]}
Selection: members of --index whose screen verdict is in --verdict, plus --add, minus companies that already have a
valid Checklist result dated within --stale-days. Folders: a company with a result keeps its folder; a new one gets
folder_name(company name). Results: local/stage2_results/{SYMBOL}.json (tools/checklist_result.py); a result counts
as done for a batch when it validates and its report is dated on or after the batch date.
Agents read one Stage-2 pack (local/stage2/pack.md), built by `next` (once per wave) or `pack` from the brief, the
Checklist result field docs (checklist_result.facts_doc) and named sections of the skills (PACK_SOURCES); `prompt`
refuses a pack older than its sources. The prompt adds the company, file names, date, track, stage-1 numbers, known
traps and the numbers sheet (or says why the sheet is missing).
    python3 tools/stage2.py pack               # rebuild the pack and print its size
Run history (22 Dec 2026): the brief is in git (tools/stage2_brief.md); each pack carries a content-hash version and
is kept in local/stage2/packs/{version}.md; `next` records launched_at and the pack version on each company and keeps
any earlier result in local/stage2_results/history/ before the agent replaces it; `close` stamps run = {batch,
launched_at, pack} on each done result.
    python3 tools/stage2.py gate 2027-03-01-nifty50   # price gate: mark companies not worth a full agent
Price gate (user decision 22 Dec 2026, backtested on 289 results: skipped 36, of which 30 FAIL, 6 GREY, 0 PASS): a
deliberately generous return from cached data (Yahoo EPS, adjusted NSE prices): EPS grows at the stage-1 profit
CAGR (capped at 30%) for 3 years, exit at the company's PE-band median (india_valuation), plus Yahoo's dividend yield. Below 5%/yr
the company is `gated` (no agent). Lenders/insurers, falling or loss-making earnings, listings under 2 years and
missing data always get an agent. A gated company is re-checked when its price falls 15% (tools/india_watch.py).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import checklist_result  # noqa: E402

BATCHES = REPO / "local" / "stage2" / "batches"
RESULTS = REPO / "local" / "stage2_results"
SCREENS = REPO / "reports" / "India-screens"
LAUNCH_AT_ONCE = 9
LEASE_HOURS = 2               # `next` does not hand out a company launched in the last LEASE_HOURS (22 Dec 2026)
BRIEF = REPO / "tools" / "stage2_brief.md"      # in git: every ruling's wording has a history (22 Dec 2026)
PACK = REPO / "local" / "stage2" / "pack.md"
PACKS = REPO / "local" / "stage2" / "packs"      # every pack handed to a wave, by version: {version}.md

# The Stage-2 pack: what one checklist agent needs, cut from the sources that own it. Each entry is (file, heading,
# drop); a section runs from its heading to the next heading of the same or higher level, and `drop` lists line
# prefixes whose block (that line up to the next blank line) is left out because the brief or the numbers sheet
# covers it for one agent. A missing heading or prefix is an error, so a renamed skill section breaks the build
# instead of silently changing the pack. Left out entirely (22 Dec 2026, they conflict with the brief or do not apply
# to one agent): investment-checklist 输出格式要求 (multi-company output), financial-data 执行规范 (macrotrends
# examples; the brief's two-source rule replaces it) and 股价与复权 (the numbers sheet is already adjusted).
INDIA_DROP = ("**Local NSE price tool**", "```bash", "Use it for price", "**Price-store caveat", "For `/industry-funnel`",
              "8. **Price adjustment:**", "10. **Cross-checking:**")
PACK_SOURCES = [
    ("AGENTS.md", "## 投研分析核心原则", ()),
    ("AGENTS.md", "## 报告语言与风格", ()),
    ("skills/investment-checklist.md", "### 第一步半", ()),
    ("skills/investment-checklist.md", "### 第三步", ()),
    ("skills/investment-checklist.md", "### 第四步", ()),
    ("skills/investment-checklist.md", "### 第五步", ()),
    ("skills/investment-checklist.md", "## 关键原则", ()),
    ("skills/financial-data.md", "### 印度股", INDIA_DROP),
]
FACTS_MARKER = "<!-- generated:facts -->"
PACK_OUTLINE = "reports/Titan/Titan-checklist-20261220.md"   # its headings become the report skeleton

GATE_SKIP_BELOW = 0.05        # generous return below this => gated, no agent (22 Dec 2026)
GATE_GROWTH_CAP = 0.30
GATE_MIN_HISTORY_DAYS = 730   # listings under 2 years always get an agent
GATE_RECHECK_DROP = 0.15      # a gated company is re-checked after a 15% fall from its gate price

# Known traps, matched on symbol or on Yahoo industry (prefix). Each matching trap goes into the agent prompt.
# Known traps (industry and company special cases) live in the register: tools/india_traps.py.


def _level(line: str) -> int:
    m = re.match(r"(#{1,6}) ", line)
    return len(m.group(1)) if m else 0


def section(text: str, heading: str) -> str:
    """The section of a markdown text that starts at the line beginning with `heading`, up to the next heading of
    the same or a higher level. Raises KeyError when no line starts with the heading. Fenced code is not headings."""
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines) if ln.startswith(heading)), None)
    if start is None:
        raise KeyError(heading)
    lvl, fence, end = _level(lines[start]), False, len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i].lstrip().startswith("```"):
            fence = not fence
        elif not fence and 0 < _level(lines[i]) <= lvl:
            end = i
            break
    return "\n".join(lines[start:end]).strip().strip("-").strip()


def without(text: str, prefixes: tuple[str, ...]) -> str:
    """text minus every block (a line starting with one of prefixes, up to the next blank line or the next numbered
    item). Raises KeyError for a prefix that matches nothing."""
    lines, out, skip, seen = text.splitlines(), [], False, set()
    for ln in lines:
        hit = next((x for x in prefixes if ln.startswith(x)), None)
        if hit:
            seen.add(hit)
            skip = True
            continue
        if skip and (not ln.strip() or re.match(r"\d+\. ", ln)):
            skip = False
        if not skip:
            out.append(ln)
    missing = [x for x in prefixes if x not in seen]
    if missing:
        raise KeyError(f"pack drop prefix not found: {missing[0]!r}")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def build_pack(repo: Path = REPO, brief: Path = BRIEF) -> str:
    """One self-contained instruction pack for a stage-2 checklist agent."""
    btext = brief.read_text(encoding="utf-8").strip()
    if FACTS_MARKER not in btext:
        raise KeyError(f"{brief.name} lacks {FACTS_MARKER}")
    btext = btext.replace(FACTS_MARKER, "\n".join(checklist_result.facts_doc()))
    parts = ["# Stage-2 pack: everything a checklist agent reads",
             "Built by `python3 tools/stage2.py pack` from tools/stage2_brief.md and sections of AGENTS.md, "
             "skills/investment-checklist.md and skills/financial-data.md. Do not open those files: this pack is the "
             "relevant part of them. Where the brief and a skill section differ, the brief wins (it overrides the "
             "skill's multi-company, parallel-agent and file-path steps).",
             "", btext]
    for fname, heading, drop in PACK_SOURCES:
        sec = section((repo / fname).read_text(encoding="utf-8"), heading)
        parts += ["", f"---\n\n<!-- from {fname}: {heading} -->", "", without(sec, drop) if drop else sec]
    heads = [("## Verdict   <- then the four generated blocks (Output, step 4)" if ln.startswith("## Verdict") else ln)
             for ln in (repo / PACK_OUTLINE).read_text(encoding="utf-8").splitlines() if _level(ln) in (1, 2)]
    parts += ["", "---", "", f"## Report skeleton (headings of {PACK_OUTLINE}; fill each, aim for 120–220 lines)", "",
              "```", *heads, "```"]
    body = "\n".join(parts) + "\n"
    return f"<!-- pack version {pack_version(body)} -->\n" + body


def pack_version(text: str) -> str:
    """A short content hash: the same instructions always get the same version."""
    import hashlib
    body = re.sub(r"^<!-- pack version \w+ -->\n", "", text)
    return hashlib.sha256(body.encode()).hexdigest()[:12]


def write_pack() -> str:
    """Build the pack and replace it atomically (agents running in parallel never read a half-written pack)."""
    text = build_pack()
    PACK.parent.mkdir(parents=True, exist_ok=True)
    if not PACK.exists() or PACK.read_text(encoding="utf-8") != text:
        tmp = PACK.with_suffix(".tmp")
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(PACK)
    PACKS.mkdir(parents=True, exist_ok=True)
    keep = PACKS / f"{pack_version(text)}.md"         # the exact instructions a result was produced under
    if not keep.exists():
        keep.write_text(text, encoding="utf-8")
    return text


def pack_problem() -> str | None:
    """Why the current pack must not be handed to an agent, or None: it is missing, or its sources (brief, field
    docs, skills, outline) would now build a different pack."""
    if not PACK.exists():
        return f"{PACK.relative_to(REPO)} is missing: run `python3 tools/stage2.py next` or `pack` first"
    try:
        current = build_pack()
    except (OSError, KeyError) as e:
        return f"the pack no longer builds ({e}): fix its sources first"
    if PACK.read_text(encoding="utf-8") != current:
        return (f"{PACK.relative_to(REPO)} is out of date (its sources changed): rebuild it with "
                "`python3 tools/stage2.py pack` before launching agents")
    return None


def gate_return(price: float, eps: float, exit_pe: float, growth: float, yld: float) -> float:
    """Generous 3-year return: EPS x (1 + growth)^3 at the company's PE-band median, vs today's price, plus yield."""
    g = min(growth, GATE_GROWTH_CAP)
    return round((exit_pe * eps * (1 + g) ** 3 / price) ** (1 / 3) - 1 + yld, 3)


def gate(track: str | None, price: float | None, eps: float | None, band_median: float | None, growth: float | None,
         yld: float, history_days: int | None) -> dict:
    """Price-gate decision for one company: {state: gated|launch, reason, return}."""
    def launch(why):
        return dict(state="launch", reason=why, ret=None)
    if track != "standard":
        return launch(f"track {track}: lenders/insurers always get an agent")
    if history_days is None or history_days < GATE_MIN_HISTORY_DAYS:
        return launch("listed under 2 years")
    if not (price and eps and eps > 0 and band_median):
        return launch("price, EPS or PE history missing")
    if growth is None or pd.isna(growth) or growth <= 0:
        return launch("profits not growing (possible trough): needs a full look")
    r = gate_return(price, eps, band_median, growth, yld)
    if r < GATE_SKIP_BELOW:
        return dict(state="gated", ret=r, reason=f"generous return {r:.1%}/yr < {GATE_SKIP_BELOW:.0%} "
                    f"(growth {min(growth, GATE_GROWTH_CAP):.0%}, exit {band_median:.1f}x PE-band median)")
    return dict(state="launch", ret=r, reason=f"generous return {r:.1%}/yr")


def gate_inputs(symbol: str, prices) -> dict:
    """Cached inputs for gate(): latest close, latest-period EPS, PE-band median (india_valuation), dividend yield
    (fraction) and trading history in days. Missing pieces come back as None."""
    import india_fundamentals
    import india_valuation
    px = prices.get(symbol)
    c = india_fundamentals.company(symbol)
    out = dict(price=None, eps=None, band_median=None, yld=0.0, history_days=None)
    if px is None or px.empty:
        return out
    out["price"] = float(px["close"].iloc[-1])
    out["history_days"] = int((px["date"].iloc[-1] - px["date"].iloc[0]).days)
    if c is None:
        return out
    out["yld"] = float(c.info.get("dividendYield") or 0) / 100          # Yahoo gives percent
    v = india_valuation.valuation(px, c)
    if v.latest_eps and v.latest_eps > 0:
        out["eps"], out["band_median"] = v.latest_eps, v.band.median
    return out


def dossier(symbol: str, prices) -> str:
    """Numbers sheet for one company (user decision 22 Dec 2026): what the cached NSE price store and Yahoo
    fundamentals say, so the agent need not run quote / marketcap and counts this as source 1 (Screener is
    source 2). Every line is unverified until cross-checked."""
    import india_data
    import india_fundamentals
    px = prices.get(symbol)
    L = [f"Numbers sheet (source 1: NSE price store + Yahoo annual statements; unverified, cross-check against Screener):"]
    if px is None or px.empty:
        return "\n".join(L + ["- no rows in the NSE price store: take price and market cap from Screener and say so"])
    last = px.iloc[-1]
    ld, close = last["date"], float(last["close"])
    yr = px[px["date"] > ld - pd.Timedelta(days=365)]
    rets = []
    for y in (1, 3, 5):
        start = india_data.price_on_or_before(px, ld - pd.DateOffset(years=y))
        c = india_data.cagr(start, float(last["adj_close"]), y) if start else None
        rets.append(f"{y}y {'n/a' if c is None else f'{c:+.1%}'}")
    L.append(f"- Close {ld:%d %b %Y}: ₹{close:,.2f}; 52-week ₹{yr['adj_low'].min():,.2f}–₹{yr['adj_high'].max():,.2f}; "
             f"adjusted price CAGR {', '.join(rets)}; avg turnover (20 sessions) ₹{px.tail(20)['turnover'].mean() / 1e7:,.1f} Cr; "
             f"history from {px['date'].iloc[0]:%b %Y}")
    acts = px[(px["ca_factor"] != 1.0) & (px["date"] > ld - pd.Timedelta(days=5 * 365))]
    if not acts.empty:
        L.append("- Corporate actions adjusted (5 yrs): " + ", ".join(f"{r.date:%Y-%m-%d} x{r.ca_factor:.4g}" for r in acts.itertuples()))
    if px["jump"].any() or px["ca_suspect"].any():
        L.append("- ⚠️ unexplained one-day moves or suspect corporate actions in the price history: distrust long-run returns and the PE band")
    c = india_fundamentals.company(symbol)
    if c is None:
        return "\n".join(L + ["- no Yahoo fundamentals cached: Screener is your only financial source; find a second (stockanalysis)"])
    a = c.annual.dropna(how="all").tail(5)
    ends = {d.month for d in a.index}
    note = "" if ends == {3} else " ⚠️ not all years end in March: check for a fiscal-year change or a short period"
    L.append(f"- Yahoo annual (₹ Cr; rows labelled by period end){note}:")
    L.append("  | Period end | Revenue | Net income | OCF | Capex | Equity | Debt | Shares (Cr) |")
    L.append("  |---|---|---|---|---|---|---|---|")
    cr = lambda v: "n/a" if pd.isna(v) else f"{v / 1e7:,.0f}"  # noqa: E731
    for d, r in a.iterrows():
        L.append(f"  | {d:%b %Y} | {cr(r['revenue'])} | {cr(r['net_income'])} | {cr(r['ocf'])} | {cr(r['capex'])} | "
                 f"{cr(r['equity'])} | {cr(r['debt'])} | {'n/a' if pd.isna(r['shares']) else f'{r.shares / 1e7:,.2f}'} |")
    if c.currency_note:
        L.append(f"- Yahoo reported in {c.currency_note}")
    import india_valuation
    v = india_valuation.valuation(px, c)
    if v.mcap:
        ymc = c.info.get("marketCap")
        gap = f"; Yahoo says ₹{ymc / 1e7:,.0f} Cr ({v.mcap / ymc - 1:+.1%})" if ymc else ""
        L.append(f"- Market cap = ₹{close:,.2f} × {v.shares / 1e7:,.2f} Cr shares ({v.shares_source}) = ₹{v.mcap / 1e7:,.0f} Cr{gap}; "
                 "reconcile the share count with Screener")
    if v.pe and v.pe > 300:
        L.append(f"- ⚠️ PE {v.pe:,.0f}x from these figures: Yahoo's numbers are probably off by a unit factor "
                 "(seen: 10x on INDOMIM). Rebuild from Screener and treat this sheet's money lines as unusable.")
    if v.pe:
        b = v.band
        yrs = ", ".join(f"{y.period_end:%b %Y} {y.median:.1f}x" + (" (part)" if y.partial else "")
                        for y in b.years if y.median is not None) or "n/a"
        left = "; ".join(f"{y.period_end:%b %Y}: {y.note}" for y in b.years if y.note and "loss" not in y.note)
        pct = b.percentile(v.pe)
        band = (f"; whole band median {b.median:.1f}x ({len(b.daily)} sessions), today at the {pct * 100:.0f}th percentile"
                if b.median else "")
        L.append(f"- Latest-period EPS (Yahoo net income / today's shares) ₹{v.latest_eps:,.2f} => PE {v.pe:.1f}x. "
                 f"Daily trailing PE band, median by year priced over the next 12 months: {yrs}{band}"
                 + (f"; {left}" if left else "")
                 + " (only ~4 years: extend with `india_data.py pe-band` using Screener's 10-year EPS)")
    L.append(f"- Yahoo dividend yield {float(c.info.get('dividendYield') or 0) / 100:.2%} (may include specials: use regular dividends only)")
    return "\n".join(L)


def folder_name(company: str) -> str:
    """Report folder for a new company: NSE name without Ltd./Limited and a trailing Company/Co., apostrophes dropped,
    '&' -> 'and', everything else non-alphanumeric -> '-', ASCII only. "Dr. Reddy's Laboratories Ltd." ->
    Dr-Reddys-Laboratories."""
    n = unicodedata.normalize("NFKD", company).encode("ascii", "ignore").decode()
    n = re.sub(r"[\s.,]*\b(Ltd|Limited)\b\.?\s*$", "", n.strip(), flags=re.I)
    n = re.sub(r"[\s.,]*\b(Company|Co)\b\.?\s*$", "", n, flags=re.I)
    n = n.replace("'", "").replace("’", "").replace("&", " and ")
    return re.sub(r"[^A-Za-z0-9]+", "-", n).strip("-")


def result_date(r: dict) -> date | None:
    m = re.search(r"-(\d{8})\.md$", r.get("report", ""))
    return datetime.strptime(m.group(1), "%Y%m%d").date() if m else None


def load_results(folder: Path = RESULTS) -> dict:
    """Valid results by symbol; rejected and stale results are reported on stderr, never dropped silently."""
    loaded = checklist_result.load_dir(folder, repo=REPO)
    if loaded.summary():
        print(loaded.summary(), file=sys.stderr)
    return loaded.results


def traps_for(c: dict) -> list[str]:
    import india_traps
    return india_traps.traps_for(c["symbol"], c.get("industry"))


def _num(x, nd=3):
    return None if x is None or pd.isna(x) else round(float(x), nd)


SELECTION_RULE = ("numbers-screen verdict Pass or Review, not checklisted in the last 180 days, then the price gate "
                  "(companies whose generous 3-year return is below 5%/yr wait for a 15% price fall)")


def select(screen: pd.DataFrame, members: set, verdicts=("PASS", "REVIEW"), results: dict | None = None,
           add=(), stale_days: int = 180, today: date | None = None) -> list[dict]:
    """Companies for a batch, largest market cap first. screen: a numbers-screen CSV (india_screen.py)."""
    results = {} if results is None else results
    today = today or date.today()
    s = screen.set_index("symbol")
    chosen = {x for x in members if x in s.index and s.at[x, "verdict"] in verdicts} | set(add)
    fresh = {k for k, r in results.items() if (d := result_date(r)) and (today - d).days <= stale_days}
    out = []
    for sym in chosen - fresh:
        r = s.loc[sym] if sym in s.index else pd.Series(dtype=object)
        txt = lambda k: r.get(k) if isinstance(r.get(k), str) else None  # noqa: E731
        name = txt("company") or sym
        folder = Path(results[sym]["report"]).parent.name if sym in results else folder_name(name)
        out.append(dict(symbol=sym, company=name, folder=folder, track=txt("track"),
                        industry=txt("yf_industry") or txt("nse_industry"), stage1=txt("verdict"),
                        review=txt("review") or "", fails=txt("fails") or "",
                        roe=_num(r.get("roe_avg")), ocf_ni=_num(r.get("ocf_to_ni")), profit_cagr=_num(r.get("eps_cagr")),
                        pe_last_fy=_num(r.get("pe_last_fy")), mcap_cr=_num(r.get("mcap_cr"), 1)))
    return sorted(out, key=lambda c: -(c["mcap_cr"] or 0))


def batch_path(name: str) -> Path:
    return BATCHES / f"{name}.json"


def load_batch(name: str) -> dict:
    p = batch_path(name)
    if not p.exists():
        sys.exit(f"no batch {name!r} in {BATCHES.relative_to(REPO)}; see `python3 tools/stage2.py list`")
    return json.loads(p.read_text())


def report_file(b: dict, c: dict) -> str:
    return f"reports/{c['folder']}/{c['folder']}-checklist-{b['date'].replace('-', '')}.md"


def status(b: dict, results_dir: Path = RESULTS, repo: Path = REPO, history: dict[str, int] | None = None) -> list[dict]:
    """Per company: 'done' (valid result dated on/after the batch), 'invalid' (problems listed), 'not started' or
    'gated'. A done row lists wording drift under 'stale'. history: trading days by symbol (default: price store),
    so the recent-listing exit cap is judged as the agent's own `validate` judged it. A schema-3 result whose track
    differs from the batch's is invalid."""
    start = date.fromisoformat(b["date"])
    if history is None:
        history = checklist_result.trading_days([c["symbol"] for c in b["companies"]
                                                 if (results_dir / f"{c['symbol']}.json").exists()])
    rows = []
    for c in b["companies"]:
        f = results_dir / f"{c['symbol']}.json"
        if not f.exists():
            gated = (c.get("gate") or {}).get("state") == "gated"
            rows.append(dict(symbol=c["symbol"], state="gated" if gated else "not started",
                             problems=[c["gate"]["reason"]] if gated else []))
            continue
        try:
            d = json.loads(f.read_text())
        except ValueError as e:
            rows.append(dict(symbol=c["symbol"], state="invalid", problems=[f"not JSON: {e}"]))
            continue
        problems = checklist_result.validate(d, history_days=history.get(c["symbol"]), filename=f.name, repo=repo)
        if isinstance(d, dict) and d.get("schema") == 3 and c.get("track") and d.get("track") != c["track"]:
            problems.append(f"track {d.get('track')!r} differs from the batch's {c['track']!r}: copy it from the prompt")
        when = result_date(d) if isinstance(d, dict) else None
        if not problems and (when is None or when < start):
            rows.append(dict(symbol=c["symbol"], state="not started", problems=[f"only an older result ({when})"]))
        else:
            rows.append(dict(symbol=c["symbol"], state="invalid" if problems else "done", problems=problems,
                             stale=[] if problems else checklist_result.stale(d, repo)))
    return rows


def recheck(b: dict, prices, results: dict | None = None) -> list[dict]:
    """Price-gated companies of a batch without a result whose close fell GATE_RECHECK_DROP or more from the gate
    price: they get a full checklist after all."""
    results = results or {}
    out = []
    for c in b["companies"]:
        g = c.get("gate") or {}
        if g.get("state") != "gated" or not g.get("price") or c["symbol"] in results:
            continue
        px = prices.get(c["symbol"])
        if px is not None and not px.empty and float(px["close"].iloc[-1]) <= g["price"] * (1 - GATE_RECHECK_DROP):
            out.append(dict(symbol=c["symbol"], gate_price=g["price"], gate_date=g.get("date"), batch=b["name"],
                            price=float(px["close"].iloc[-1])))
    return out


def next_wave(b: dict, rows: list[dict], n: int = LAUNCH_AT_ONCE, now: datetime | None = None,
              rechecked: tuple[str, ...] = ()) -> list[str]:
    """The next companies to launch: invalid results first (re-runs), then not started in batch order, then gated
    companies whose price has fallen enough (rechecked). A company launched in the last LEASE_HOURS is skipped."""
    now = now or datetime.now()
    lease = {c["symbol"]: c.get("launched_at") for c in b["companies"]}
    def free(sym):
        t = lease.get(sym)
        return not t or now - datetime.fromisoformat(t) >= timedelta(hours=LEASE_HOURS)
    by = {st: [r["symbol"] for r in rows if r["state"] == st] for st in ("invalid", "not started")}
    order = by["invalid"] + by["not started"] + [s for s in rechecked if s not in by["not started"]]
    return [s for s in order if free(s)][:n]


def launch_line(b: dict, symbol: str) -> str:
    """The whole launch message for a stage2-checklist agent: it fetches its own prompt."""
    return f"Stage-2 checklist: batch {b['name']}, symbol {symbol}"


def prompt(b: dict, symbol: str, asof: str | None = None, sheet: str | None = None) -> str:
    c = next((x for x in b["companies"] if x["symbol"] == symbol.upper()), None)
    if c is None:
        raise KeyError(f"{symbol} is not in batch {b['name']}")
    pct = lambda x: "n/a" if x is None else f"{x:.0%}"  # noqa: E731
    ocf = "n/a" if c["ocf_ni"] is None else f"{c['ocf_ni']:.2f}"
    pe = "n/a" if c["pe_last_fy"] is None else f"{c['pe_last_fy']:.1f}x"
    mc = "n/a" if c["mcap_cr"] is None else f"₹{c['mcap_cr']:,.0f} Cr"
    nums = f"avg ROE {pct(c['roe'])}, OCF/NI {ocf}, profit CAGR {pct(c['profit_cagr'])}, PE last FY {pe}, market cap {mc}"
    stage1 = (c["stage1"] or "n/a") + (f" (review: {c['review']})" if c["review"] else "") \
        + (f" (fails: {c['fails']})" if c["fails"] else "")
    today = f"- Today is {date.fromisoformat(b['date']):%d %b %Y}" + (f"; latest NSE close in the local store: {asof}" if asof else "")
    lines = [f"Run a full investment checklist on {c['company']} (NSE: {c['symbol']}). Read {PACK.relative_to(REPO)} "
             "first and follow it exactly; it is the only instruction file you need.", "",
             today + ". Work out the latest filed results from today's date (SEBI: 45 days after a quarter, 60 after "
             "the fiscal year).",
             f"- Report: {report_file(b, c)}",
             f"- Result: local/stage2_results/{c['symbol']}.json (a Checklist result, schema 3: you record the facts, "
             f"`python3 tools/checklist_result.py verdict local/stage2_results/{c['symbol']}.json --write` decides the "
             f"verdict, then it must pass `python3 tools/checklist_result.py validate local/stage2_results/{c['symbol']}.json`)",
             f"- Screen track: {c['track']} (Yahoo industry: {c['industry']}): record `\"track\": \"{c['track']}\"` in the "
             f"result. Stage-1 verdict: {stage1}",
             f"- Stage-1 numbers (Yahoo, re-verify): {nums}",
             "", "Known traps:"] + [f"- {t}" for t in traps_for(c)]
    if sheet:
        lines += ["", sheet]
    return "\n".join(lines)


def latest_screen(index: str = "nifty500") -> Path:
    shots = sorted(SCREENS.glob(f"{index}-screen-*.csv"))
    if not shots:
        sys.exit(f"no {index} screen in {SCREENS.relative_to(REPO)}; run tools/india_screen.py first")
    return shots[-1]


def cmd_select(a) -> None:
    import india_data
    screen_file = Path(a.screen).resolve() if a.screen else latest_screen()
    members = set().union(*(set(india_data.load_index(i, refresh=False)["Symbol"]) for i in a.index))
    when = date.fromisoformat(a.date) if a.date else date.today()
    comps = select(pd.read_csv(screen_file), members, tuple(a.verdict), load_results(), a.add, a.stale_days, when)
    p = batch_path(a.name)
    if p.exists() and not a.force:
        sys.exit(f"{p.relative_to(REPO)} exists (use --force to overwrite)")
    src = str(screen_file.relative_to(REPO)) if screen_file.is_relative_to(REPO) else str(screen_file)
    rule = dict(screen=src, index=a.index, verdict=a.verdict, add=a.add, stale_days=a.stale_days)
    BATCHES.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dict(name=a.name, date=when.isoformat(), rule=rule, companies=comps), ensure_ascii=False, indent=1))
    print(f"wrote {p.relative_to(REPO)}: {len(comps)} companies (est. ${2 * len(comps)}-{4 * len(comps)} at $2-4 each)")


def cmd_status(a) -> None:
    b = load_batch(a.name)
    rows = status(b)
    by = {k: [r for r in rows if r["state"] == k] for k in ("done", "invalid", "not started", "gated")}
    print(f"{b['name']} ({b['date']}): {len(by['done'])} done, {len(by['invalid'])} invalid, "
          f"{len(by['not started'])} not started, {len(by['gated'])} price-gated, of {len(rows)}")
    for r in by["invalid"]:
        print(f"  INVALID {r['symbol']}: " + "; ".join(r["problems"]))
    todo = [r["symbol"] for r in by["invalid"] + by["not started"]]
    if todo:
        print(f"next {min(LAUNCH_AT_ONCE, len(todo))} to launch: {' '.join(todo[:LAUNCH_AT_ONCE])}")


def cmd_gate(a) -> None:
    import india_prices
    b = load_batch(a.name)
    prices = india_prices.load_prices(c["symbol"] for c in b["companies"])
    today = date.today().isoformat()
    n = {"gated": 0, "launch": 0}
    for c in b["companies"]:
        x = gate_inputs(c["symbol"], prices)
        g = gate(c.get("track"), x["price"], x["eps"], x["band_median"], c.get("profit_cagr"), x["yld"], x["history_days"])
        c["gate"] = dict(state=g["state"], reason=g["reason"], ret=g["ret"], price=x["price"], date=today)
        n[g["state"]] += 1
    batch_path(a.name).write_text(json.dumps(b, ensure_ascii=False, indent=1))
    gated = [c["symbol"] for c in b["companies"] if c["gate"]["state"] == "gated"]
    print(f"{b['name']}: {n['gated']} price-gated, {n['launch']} to launch (est. saving ${2 * n['gated']}-{4 * n['gated']})")
    print("gated: " + " ".join(gated))


def cmd_pack(a) -> None:
    text = write_pack()
    print(f"wrote {PACK.relative_to(REPO)}: {len(text.encode()):,} bytes, {len(text.splitlines())} lines")


def numbers_sheet(symbol: str) -> tuple[str | None, str]:
    """(latest store date, the numbers sheet or a line saying why it is missing). Never raises."""
    try:
        import india_prices
        prices = india_prices.load_prices([symbol])
        asof = f"{prices.asof:%d %b %Y}" if getattr(prices, "asof", None) is not None else None
    except Exception as e:  # noqa: BLE001 - any failure becomes a visible line in the prompt
        return None, f"Numbers sheet unavailable ({type(e).__name__}: {e}); take all figures from Screener and the filings."
    try:
        return asof, dossier(symbol, prices)
    except Exception as e:  # noqa: BLE001
        return asof, f"Numbers sheet unavailable ({type(e).__name__}: {e}); take all figures from Screener and the filings."


def cmd_prompt(a) -> None:
    b = load_batch(a.name)
    bad = pack_problem()
    if bad:
        sys.exit(bad)
    asof, sheet = numbers_sheet(a.symbol.upper())
    try:
        print(prompt(b, a.symbol.upper(), asof, sheet))
    except KeyError as e:
        sys.exit(e.args[0])


def cmd_next(a) -> None:
    import india_prices
    b = load_batch(a.name)
    rows = status(b)
    gated = [c["symbol"] for c in b["companies"] if (c.get("gate") or {}).get("state") == "gated"]
    prices = india_prices.load_prices(gated) if gated else {}
    re = [g["symbol"] for g in recheck(b, prices, load_results())]
    wave = next_wave(b, rows, a.n, rechecked=tuple(re))
    if not wave:
        print(f"{b['name']}: nothing to launch")
        return
    text = write_pack()                                  # one pack for the whole wave, built before any agent starts
    print(f"pack: {PACK.relative_to(REPO)} ({len(text.encode()):,} bytes)", file=sys.stderr)
    start_wave(b, wave, pack_version(text))
    batch_path(a.name).write_text(json.dumps(b, ensure_ascii=False, indent=1))
    for s in wave:
        print(launch_line(b, s))


def start_wave(b: dict, wave: list[str], version: str, results_dir: Path = RESULTS, now: datetime | None = None) -> None:
    """Record a wave's launch on the batch (launched_at, pack version) and keep any earlier result of a company
    being re-run in the results history, so the agent's new file never destroys the old one."""
    stamp = (now or datetime.now()).isoformat(timespec="seconds")
    for c in b["companies"]:
        if c["symbol"] in wave:
            c["launched_at"], c["pack"] = stamp, version
            checklist_result.archive(results_dir / f"{c['symbol']}.json")


def stamp_runs(b: dict, rows: list[dict], results_dir: Path = RESULTS) -> list[str]:
    """Write run = {batch, launched_at, pack} into each done result of this batch that lacks it. Returns the symbols
    stamped."""
    by = {c["symbol"]: c for c in b["companies"]}
    out = []
    for r in rows:
        f = results_dir / f"{r['symbol']}.json"
        if r["state"] != "done" or not f.exists():
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if "run" in d:
            continue
        c = by[r["symbol"]]
        d["run"] = dict(batch=b["name"], launched_at=c.get("launched_at"), pack=c.get("pack"))
        f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out.append(r["symbol"])
    return out


def close(b: dict, rows: list[dict], results: dict) -> tuple[list[str], list[str], list[str]]:
    """After a wave: (table lines for companies done in this batch, PASSes without an audit, report folders to stage)."""
    done = [r["symbol"] for r in rows if r["state"] == "done"]
    pct = lambda x: "n/a" if x is None else f"{x:.1%}"  # noqa: E731
    lines = ["| Symbol | Verdict | Base return | Veto |", "|---|---|---|---|"]
    for s in done:
        d = results[s]
        lines.append(f"| {s} | {checklist_result.verdict_label(d)} | {pct((d.get('computed') or {}).get('base_return'))} | "
                     f"{checklist_result.veto_text(d)} |")
    unaudited = [s for s in done if results[s]["verdict"] == "PASS" and "audit" not in results[s]]
    folders = sorted({str(Path(results[s]["report"]).parent) for s in done})
    return lines, unaudited, folders


def cmd_close(a) -> None:
    import subprocess
    b = load_batch(a.name)
    rows = status(b)
    bad = [r for r in rows if r["state"] == "invalid"]
    for r in bad:
        print(f"INVALID {r['symbol']}: " + "; ".join(r["problems"]))
    stamped = stamp_runs(b, rows)
    if stamped:
        print(f"stamped the run (batch, launch time, pack version) on {len(stamped)} result(s)")
    lines, unaudited, folders = close(b, rows, load_results())
    print("\n".join(lines))
    print(f"\nPASS without an audit: {' '.join(unaudited) or 'none'}")
    drift = [r["symbol"] for r in rows if r.get("stale")]
    if drift:
        print(f"stale wording (valid; fix with `python3 tools/checklist_result.py recompute --write`): {' '.join(drift)}")
    sys.stdout.flush()
    run = lambda *c: subprocess.run([sys.executable, *c], cwd=REPO, check=True)  # noqa: E731
    if a.final:
        for i in ("nifty50", "niftysmallcap100"):
            run("tools/india_index_report.py", "--index", i)
        run("tools/india_index_report.py", "--index", "nifty500", "--checked-only", "--notes", "local/stage2_notes.md")
        run("tools/india_site.py")
    # the index only lists reports already staged in git, so stage the reports first, then rebuild and stage the index
    subprocess.run(["git", "add", *folders] + (["reports/India-screens"] if a.final else []), cwd=REPO, check=True)
    run("tools/reports_index.py")
    subprocess.run(["git", "add", "README.md", "reports/README.md", "reports/index.json"], cwd=REPO, check=True)
    run("tools/reports_index.py", "--check")
    print(f"staged {len(folders)} report folder(s) and the index; review, then commit "
          f"({len(bad)} invalid result(s) to re-run with `next`)")


def cmd_redate(a) -> None:
    b = load_batch(a.name)
    done = [r["symbol"] for r in status(b) if r["state"] != "not started"]
    if done:
        sys.exit(f"{b['name']} already has results ({' '.join(done[:5])}...): its date stays {b['date']}")
    b["date"] = a.date or date.today().isoformat()
    batch_path(a.name).write_text(json.dumps(b, ensure_ascii=False, indent=1))
    print(f"{b['name']}: report date now {b['date']}")


def cmd_list(a) -> None:
    for p in sorted(BATCHES.glob("*.json")):
        b = json.loads(p.read_text())
        st = status(b)
        print(f"{b['name']}: {len(b['companies'])} companies, {sum(r['state'] == 'done' for r in st)} done")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("select")
    s.add_argument("--name", required=True)
    s.add_argument("--index", nargs="+", required=True)
    s.add_argument("--verdict", nargs="+", default=["PASS", "REVIEW"])
    s.add_argument("--add", nargs="*", default=[])
    s.add_argument("--stale-days", type=int, default=180)
    s.add_argument("--date", default=None, help="batch date YYYY-MM-DD (default today); used in report file names")
    s.add_argument("--screen", default=None, help="numbers-screen CSV (default: latest nifty500 screen)")
    s.add_argument("--force", action="store_true")
    t = sub.add_parser("status")
    t.add_argument("name")
    p = sub.add_parser("prompt")
    p.add_argument("name")
    p.add_argument("symbol")
    nx = sub.add_parser("next", help="launch lines for the next wave (records launched_at)")
    nx.add_argument("name")
    nx.add_argument("-n", type=int, default=LAUNCH_AT_ONCE)
    cl = sub.add_parser("close", help="after a wave: validate, summarise, refresh the index, git add")
    cl.add_argument("name")
    cl.add_argument("--final", action="store_true", help="end of batch: also rebuild index summaries and the site")
    r = sub.add_parser("redate")
    r.add_argument("name")
    r.add_argument("--date", default=None)
    sub.add_parser("list")
    sub.add_parser("pack")
    gp = sub.add_parser("gate")
    gp.add_argument("name")
    a = ap.parse_args(argv)
    {"select": cmd_select, "status": cmd_status, "prompt": cmd_prompt, "redate": cmd_redate, "list": cmd_list,
     "pack": cmd_pack, "gate": cmd_gate, "next": cmd_next, "close": cmd_close}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
