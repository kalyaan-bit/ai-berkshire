#!/usr/bin/env python3
"""Price watch: which checklisted companies trade at or near their estimated entry price.

    python3 tools/india_watch.py [--near 0.10]

Reads Checklist results (tools/checklist_result.py) and the latest NSE close (tools/india_data.py), writes
local/alerts/price-watch-YYYYMMDD.md and prints a one-line summary (used by scripts/india_weekly.sh).
A company is listed when price <= entry x (1 + near). Compare only like with like: entries carry a basis.
Also lists price-gated batch companies (tools/stage2.py gate) whose price fell 15% from the gate price: re-check them.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import checklist_result  # noqa: E402
import india_data  # noqa: E402
import india_prices  # noqa: E402
import stage2  # noqa: E402


def gated_recheck(results: dict) -> list[dict]:
    """Price-gated companies without a Checklist result whose price fell GATE_RECHECK_DROP from the gate price."""
    gated = {}
    for p in sorted(stage2.BATCHES.glob("*.json")):
        for c in json.loads(p.read_text()).get("companies", []):
            g = c.get("gate") or {}
            if g.get("state") == "gated" and g.get("price") and c["symbol"] not in results:
                gated[c["symbol"]] = dict(symbol=c["symbol"], gate_price=g["price"], gate_date=g["date"], batch=p.stem)
    prices = india_prices.load_prices(gated)
    out = []
    for sym, g in gated.items():
        eq = prices.get(sym)
        if eq is not None and float(eq.iloc[-1]["close"]) <= g["gate_price"] * (1 - stage2.GATE_RECHECK_DROP):
            out.append(dict(g, price=float(eq.iloc[-1]["close"])))
    return out


def watch(near: float) -> tuple[list[dict], str | None]:
    results, _ = checklist_result.load_dir(REPO / "local" / "stage2_results", repo=REPO)
    prices = india_prices.load_prices(results)                          # one read of the price store
    rows, last = [], None
    for r in results.values():
        eq = prices.get(r["symbol"])
        if not r["entry_price"] or eq is None:
            continue
        px, d = float(eq.iloc[-1]["close"]), eq.iloc[-1]["date"]
        last = max(last, d) if last is not None else d
        gap = px / r["entry_price"] - 1
        if gap <= near:
            rows.append(dict(symbol=r["symbol"], verdict=r["verdict"], price=px, entry=r["entry_price"],
                             basis=r["entry_basis"], gap=gap, veto=r["veto"], report=r["report"],
                             base=r["target_base"], bear=r["target_bear"]))
    rows.sort(key=lambda x: x["gap"])
    return rows, None if last is None else f"{last:%d %b %Y}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--near", type=float, default=0.10, help="list when price <= entry x (1 + near); default 0.10")
    a = ap.parse_args(argv)
    rows, asof = watch(a.near)
    out = REPO / "local" / "alerts" / f"price-watch-{date.today():%Y%m%d}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    L = [f"# Price watch ({date.today():%d %b %Y}; NSE close {asof})", "",
         f"Checklisted companies at or within {a.near:.0%} of their estimated entry price. Verdicts are as of each report's "
         "date; a name here is a prompt to re-check the report, not a buy signal.", "",
         "| Symbol | Verdict | Price | Entry (basis) | Price vs entry | 3-yr base target | To base | To bear | Veto | Report |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        veto = "" if r["veto"] is None else f"{r['veto']['status']}: {r['veto']['rule']}"
        L.append(f"| {r['symbol']} | {r['verdict']} | ₹{r['price']:,.2f} | ₹{r['entry']:,.0f} ({r['basis']}) | {r['gap']:+.0%} | "
                 + (f"₹{r['base']:,.0f} | {r['base'] / r['price'] - 1:+.0%} | {r['bear'] / r['price'] - 1:+.0%} | " if r["base"] else "n/a | | | ")
                 + f"{veto} | {r['report']} |")
    if not rows:
        L.append("| — | none | | | | | | | | |")
    results, _ = checklist_result.load_dir(REPO / "local" / "stage2_results", repo=REPO)
    re = gated_recheck(results)
    L += ["", f"## Price-gated companies down {stage2.GATE_RECHECK_DROP:.0%}+ since gating: give them a full checklist", "",
          "| Symbol | Batch | Gated at | Price now |", "|---|---|---|---|"]
    L += [f"| {g['symbol']} | {g['batch']} | ₹{g['gate_price']:,.2f} ({g['gate_date']}) | ₹{g['price']:,.2f} |" for g in re] or ["| — | | | |"]
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    below = [r["symbol"] for r in rows if r["gap"] <= 0]
    print(f"{len(rows)} near entry ({len(below)} below: {', '.join(below) or 'none'}); {len(re)} price-gated to re-check; "
          f"prices to {asof}; {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
