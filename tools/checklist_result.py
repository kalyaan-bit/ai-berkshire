#!/usr/bin/env python3
"""Checklist result: the structured outcome of one /investment-checklist run (one company, one JSON file).

Single source of truth for the stage-2 contract between research agents and the reports that consume them.

    python3 tools/checklist_result.py example                 # print a valid, filled-in (schema 3) result
    python3 tools/checklist_result.py verdict FILE [--write]  # compute the verdict from the result's facts
    python3 tools/checklist_result.py audit FILE --source S [--date D]   # after an audit corrected the facts
    python3 tools/checklist_result.py render FILE             # refresh the report's generated blocks from the result
    python3 tools/checklist_result.py validate FILE [FILE...]  # exit 1 and list problems if any file is invalid

    python3 tools/checklist_result.py recompute [--write]    # after a ruling or wording change: every schema-2/3 result

Library use:
    loaded = load_dir(Path("local/stage2_results"))   # .results {symbol: dict}, .rejects, .stale [(file, [msgs])]
    problems = validate(data, history_days=1800, filename="BLS.json")   # [] when valid; stale() for wording drift

Invariants (enforced by validate):
- verdict is PASS, GREY or FAIL; a FIRED veto forces FAIL; a CONTESTED veto allows GREY (never PASS).
- all five stars present, whole numbers 1-5.
- target_bear / target_base / target_bull: 3-year share-price targets of the report's scenario table, ex-dividends; all
  three numbers (bear <= base <= bull) or all null. target_base is the scenario the entry price was derived from.
- entry_price / pe_ttm are numbers (or null when genuinely not meaningful), each with a basis from a fixed list.
- the symbol matches the file name; the report path exists (relative to the repo root).
- data_issues is a list of strings; audit, if present, has date (YYYY-MM-DD), source and outcome.

Schema 2 ("schema": 2): the agent records Checklist facts and the verdict is computed, not judged.
- facts: price, dividend_yield (regular only), eps_reported, eps_base_3y, price_note, encumbrance, receivables,
  auditor, other_vetoes, downgrade (see FACT_KEYS and compute_verdict()).
- verdict(), veto and computed are derived from facts + target_base by compute_verdict(); validate rejects a schema-2 result
  whose stored verdict, veto or computed block differs from a fresh computation.
- report blocks: a schema-2 report carries `<!-- render:NAME -->...<!-- /render -->` for each of RENDER_BLOCKS
  (verdict, price, redflags, stars), filled by render(); validate rejects a report whose blocks are missing or stale.
Schema 3 (22 Dec 2026) adds the exit multiple to the facts: exit_pe (the base case's exit PE), pe_band {median, source,
years} and, for listings under 2 years of trading, listing {ipo_pe, peer_median_pe, peers}; encumbrance may carry
rising_quarters. target_base is computed (exit_pe x eps_base_3y), and validate rejects an exit PE above its cap
(the band median, or for a recent listing the lower of the IPO PE and the listed-peer median: exit_cap()).
The code also fires the cash-conversion veto (5-yr OCF/PAT < 0.5) and the contested rising-pledge veto itself.
A schema-3 result names its screen track (standard | financial, copied from the batch): on the standard track a missing
5-yr OCF/PAT caps a PASS at GREY; on the financial track OCF/PAT plays no part (22 Dec 2026), except for fee businesses
(facts.financial_type "fee": distributors, brokers, asset managers), which take the standard cash checks (23 Dec 2026).

Invalid vs stale: a result is invalid when its facts are malformed or its stored verdict, veto (rule and status),
target or computed figures differ from a fresh computation. It is stale (still valid and loaded) when only wording
differs: the computed reasons, the veto detail or the report's generated blocks. `recompute --write` fixes both.

Results without "schema" are schema 1 (legacy): verdict and veto as the agent recorded them, checked as before.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import NamedTuple

REPO = Path(__file__).resolve().parent.parent

VERDICTS = ("PASS", "GREY", "FAIL")
STAR_KEYS = ("competence", "business", "moat", "management", "safety")
VETO_STATUS = ("fired", "contested")
PE_BASIS = ("reported", "underlying", "normalised")
ENTRY_BASIS = ("price-only", "incl-dividends")
AUDIT_OUTCOME = ("confirmed", "downgraded", "upgraded")
TARGETS = ("target_bear", "target_base", "target_bull")
# Verdict rules. Each threshold is a user ruling; change one only with a new ruling (and a commit saying so).
HORIZON_YEARS = 3
FAIL_BELOW = 0.08          # base-case return (price CAGR to target_base + regular dividend yield) < 8%/yr => FAIL (21 Dec 2026)
PASS_FROM = 0.12           # 8% to <12% => GREY at best; >= 12% => PASS possible (21 Dec 2026)
FLAT_PASS_FROM = 0.12      # a PASS must also return >= 12%/yr at today's PE on reported EPS, else GREY (21 Dec 2026)
ENCUMBRANCE_LINE = 25.0    # % of promoter shares pledged or under a non-disposal undertaking (20-21 Dec 2026)
CASH_CONVERSION_LINE = 0.5 # 5-yr cumulative OCF / PAT below this => cash-conversion veto fired (standard track; lenders record null)
PLEDGE_RISING_QUARTERS = 2 # pledged % rising this many consecutive latest quarters, at or under the 25% line => contested (22 Dec 2026)
RECENT_LISTING_DAYS = 730  # under 2 years of trading: exit PE capped by the listing facts instead of the band (22 Dec 2026)
TARGET_TOLERANCE = 0.01    # schema 3: target_base must equal exit_pe x eps_base_3y within 1%
RECEIVABLES_OCF_PAT = 1.0  # receivables outgrowing revenue: contested at 5-yr OCF/PAT >= 1.0x, fired below (21 Dec 2026)
RECEIVABLES_MATERIAL = 0.05  # schema 3: the full year "outgrows" only when receivables growth beats revenue growth by
                             # at least 5 percentage points (22 Dec 2026, after wave 2.1: Grindwell's 0.18 points)
# Schema 3 (22 Dec 2026): "outgrowing" is computed from the latest audited full year's receivables vs revenue growth,
# confirmed by the latest half-year (year on year); a half-year that reverses it makes the finding contested.
GROWTH_CAP_MAX = 0.20      # schema 3: base-case EPS growth <= lower of the 5-yr EPS CAGR and 20%/yr (22 Dec 2026);
                           # no positive 5-yr CAGR (loss year, decline, short history) or a scope break inside the 5
                           # years (facts.eps_scope_break) => growth not anchored: PASS capped at GREY. The latest year's
                           # EPS is replaced by eps_underlying when that is lower (23 Dec 2026). Soft cap (23 Dec 2026):
                           # base-case growth above the 3-yr EPS CAGR caps a PASS at GREY (growth above the recent trend).
RECEIVABLES_V3 = ("ocf_pat_5y", "recv_growth_fy", "rev_growth_fy", "recv_growth_h1", "rev_growth_h1", "detail")
RECEIVABLES_V3_OPTIONAL = ("recv_growth_3y", "rev_growth_3y")   # 22 Dec 2026: 3 audited years, base-effect check
RETURN_DP = 3              # returns compared at 0.1 percentage point, as reports print them (22 Dec 2026)
# A PASS needs encumbrance and auditor verified (non-null); null caps it at GREY (22 Dec 2026). On the standard track
# 5-yr OCF/PAT must be verified too; on the financial track it is ignored (22 Dec 2026).
TRACKS = ("standard", "financial")
# 23 Dec 2026: the financial track splits by business. lender (banks, NBFCs, HFCs: F1-F5), insurer (F6), fee
# (distributors, brokers, asset managers: the standard cash and receivables checks, no lender checks) and holdco
# (holding companies: no cash or lender checks). Inferred as lender / insurer from facts.lender / facts.insurer when
# not recorded; a financial-track result with none of these caps a PASS at GREY.
FIN_TYPES = ("lender", "insurer", "fee", "holdco")
PEER_PE_MAX, PEER_MIN = 150.0, 2   # 23 Dec 2026: the listed-peer median is computed from peers with 0 < PE <= 150x;
                                   # fewer than 2 such peers => no peer anchor (the IPO PE alone caps the exit PE)
# 23 Dec 2026: a renamed company's earlier NSE symbols, joined to its price history before the recent-listing test.
SYMBOL_ALIASES = {"IIFLCAPS": ("IIFLSEC",), "TSFINV": ("SUNDARMHLD",), "ALIVUS": ("GLS",)}
# 23 Dec 2026: a mid-term auditor resignation is contested, not fired, only when all three are recorded true / false
# as named: no concerns stated by the auditor, the audit continues (joint or successor auditor in place), and the next
# annual opinion is clean. Any of them missing => fired.
RESIGNATION_CLEAR = {"concerns_stated": False, "audit_continues": True, "next_annual_clean": True}

SECURES = ("promoter_borrowing", "company_funding", "no_loan")
AUDITOR_FINDINGS = ("clean", "annual_qualified", "resignation", "quarterly_only", "comparatives_only")
FACT_KEYS = ("price", "dividend_yield", "eps_reported", "eps_base_3y", "price_note", "encumbrance", "receivables",
             "auditor", "other_vetoes", "downgrade")
FACT_KEYS_V3 = FACT_KEYS + ("exit_pe", "pe_band", "listing", "eps_history")   # schema 3 (22 Dec 2026): the exit multiple is checked
PE_BAND_SOURCES = ("screener-10y", "sheet-4y", "other")
SCHEMAS = (2, 3)
OPTIONAL_FACTS = ("eps_underlying", "enforcement", "lender", "insurer", "financial_type", "eps_scope_break")   # 22 Dec 2026: flat-multiple test takes the lower of reported / underlying
COMPUTED_KEYS = ("base_return", "flat_return", "ceiling", "reasons")
RULE_ENCUMBRANCE = "Promoter pledge/encumbrance >25%"
RULE_RECEIVABLES = "Receivables outgrowing revenue"
RULE_AUDITOR = "Auditor opinion"
RULE_CASH = "Cash conversion (5-yr OCF/PAT < 0.5)"
RULE_PLEDGE_RISING = "Promoter pledge rising"
RULE_ENFORCEMENT = "Regulatory enforcement"
# Financial track (22 Dec 2026, F1-F6): banks, NBFCs and HFCs record facts.lender; general insurers facts.insurer.
RULE_CAPITAL = "Thin capital buffer"
RULE_NNPA = "Net bad loans"
RULE_COVERAGE = "Low provision coverage"
RULE_CLEANUP = "Bad-loan clean-up by write-off or sale"
CAPITAL_BUFFER = 1.5        # F1: core capital within 1.5 points of the RBI minimum => contested
NNPA_CONTESTED, NNPA_FIRED = 2.0, 4.0   # F2: net bad loans (% of net advances) > 2 contested, > 4 fired
COVERAGE_MIN, COVERAGE_GNPA = 60.0, 2.0  # F3: provision coverage < 60% while gross bad loans > 2% => contested
ROA_ANCHOR = 1.0            # F5: 5-yr average ROA < 1.0% => PASS capped at GREY
COMBINED_RATIO_LINE, COMBINED_RATIO_YEARS = 100.0, 3   # F6: combined ratio > 100 in 3+ of the last 5 years => cap
LENDER_KEYS = ("cet1", "cet1_min", "gnpa", "gnpa_1y_ago", "nnpa", "pcr", "writeoff_sale_ttm", "roa_5y", "detail")
LENDER_OPTIONAL = ("writeoff_sale_5y_avg",)   # 23 Dec 2026: F4 counts only write-offs above the lender's normal rate
ENFORCEMENT_RECENT_YEARS = 5   # 22 Dec 2026: an open SEBI/ED/SFIO/CBI action fires only when the alleged conduct is
                               # within 5 years of the report or a charge-sheet / conviction exists; else contested

FIELDS = ("symbol", "verdict", "veto", "stars", "pe_ttm", "pe_basis", "pe_note", "entry_price", "entry_basis",
          "entry_note") + TARGETS + ("one_line", "report", "data_issues")
OPTIONAL = ("audit", "run")   # run: {batch, launched_at, pack} stamped by `stage2.py close` (22 Dec 2026)
HISTORY = "history"           # earlier versions of a result: {results folder}/history/{SYMBOL}-{YYYYMMDDTHHMMSS}.json
V2_FIELDS = ("schema", "facts", "computed")
V3_FIELDS = V2_FIELDS + ("track",)

EXAMPLE_V1 = {
    "symbol": "CANFINHOME",
    "verdict": "PASS",
    "veto": None,
    "stars": {"competence": 4, "business": 4, "moat": 3, "management": 3, "safety": 4},
    "pe_ttm": 9.1,
    "pe_basis": "normalised",
    "pe_note": "EPS ₹81.04 (est.) after removing a one-off Q4 FY26 tax credit; 8.6x reported; 1st pct of 10-yr band",
    "entry_price": 868,
    "entry_basis": "price-only",
    "entry_note": "price for ~12%/yr in the base case (11% EPS growth, 11x exit), est.",
    "target_bear": 648,
    "target_base": 1219,
    "target_bull": 1726,
    "one_line": "~20% ROE home lender at 9x earnings / 1.5x book; risks: SMA pool, slower growth, two branch frauds.",
    "report": "reports/Can-Fin-Homes/Can-Fin-Homes-checklist-20261220.md",
    "data_issues": ["related-party note not read"],
    "audit": {"date": "2026-12-20", "source": "company filings (Q2 FY27 results, FY26 AR, Sep-26 SHP)",
              "outcome": "confirmed"},
}


EXAMPLE_FACTS = {
    "price": 740.0,
    "dividend_yield": 0.02,
    "eps_reported": 86.0,
    "eps_base_3y": 117.0,
    "price_note": "",
    "encumbrance": {"pct_promoter": 0.0, "secures": "no_loan", "detail": "no pledge or NDU in Sep-26 SHP"},
    "receivables": None,
    "auditor": {"finding": "clean", "detail": "FY26 annual opinion unmodified"},
    "other_vetoes": [],
    "downgrade": None,
}


# ---------------------------------------------------------------- the agent-facing field docs (one source)
# Each schema-3 field an agent records, in the order agents should fill them. `stage2.py pack` writes these lines
# into the pack in place of the brief's `<!-- generated:facts -->` marker, so the docs cannot drift from the code.
def facts_doc() -> list[str]:
    """Markdown bullets describing every field an agent records, with the allowed values taken from the code."""
    q = lambda xs: " | ".join(f"`{x}`" for x in xs)  # noqa: E731
    return [
        f"- `track` (top level, beside `facts`): {q(TRACKS)}, copied from your task prompt (`stage2.py status` rejects "
        "a mismatch). Standard: a null `receivables` or `ocf_pat_5y` caps a PASS at GREY (cash conversion not "
        "verified). Financial: record `financial_type` in `facts`, one of "
        f"{q(FIN_TYPES)} (none recorded and no `lender` / `insurer` block => a PASS is capped at GREY). `lender` (banks, "
        "NBFCs, HFCs) and `insurer`: OCF/PAT plays no part, record `receivables` null and fill `lender` / `insurer`. "
        "`fee` (distributors, brokers, asset and alternatives managers, exchanges): record `receivables` as on the "
        "standard track; the cash-conversion and receivables checks apply and no lender checks run. `holdco` (holding "
        "companies): no cash or lender checks; leave `lender` out.",
        "- `price`: today's close used in the report. `dividend_yield`: **regular** dividends only, as a fraction "
        "(0.012 = 1.2%); mention specials in the report but leave them out. `eps_reported`: trailing EPS **as reported** "
        "(no one-offs removed; may be ≤0). Optional `eps_underlying`: trailing EPS without one-offs (est.), when they are "
        "material; the code then uses the **lower** flat-multiple return of the two (22 Dec 2026). `eps_base_3y`: your "
        "base-case EPS three years out.",
        f"- `exit_pe`: the base case's exit PE. The code sets `target_base` (top level) = exit_pe × eps_base_3y when you "
        f"run `verdict --write` (within {TARGET_TOLERANCE:.0%}); use that figure in the scenario table. Base-case return = "
        f"(target_base / price)^(1/{HORIZON_YEARS}) − 1 + yield; flat-multiple return = (eps_base_3y / "
        f"eps_reported)^(1/{HORIZON_YEARS}) − 1 + yield.",
        f"- `pe_band`: {{`median`, `source`: {q(PE_BAND_SOURCES)}, `years`: int}}. `screener-10y` = you ran "
        "`india_data.py pe-band` with Screener's EPS; `sheet-4y` = the numbers sheet's band. `validate` rejects an "
        "`exit_pe` above the median: lower the exit multiple, never edit the median.",
        f"- `listing`: null for seasoned companies; under {RECENT_LISTING_DAYS} days of trading, {{`ipo_pe`, "
        "`peer_median_pe`, `peers`: [{`name`, `pe`}] (every listed peer you found, `pe` null for a loss maker)}: "
        "`exit_pe` is then capped at the lower of the IPO PE and the median the code takes from `peers` with a PE of "
        f"0-{PEER_PE_MAX:g}x (fewer than {PEER_MIN} such peers: the IPO PE alone). `validate` decides \"recent\" itself "
        "from the price history, joining a renamed company's earlier symbols.",
        f"- `encumbrance`: null (not verified; caps a PASS at GREY), or {{`pct_promoter` (% of promoter shares pledged "
        f"or under a non-disposal undertaking), `secures`: {q(SECURES)}, `detail`, `rising_quarters` (consecutive latest "
        f"quarters the pledged % has risen; 0 if not)}}. Record it even when ≤{ENCUMBRANCE_LINE:g}%. Over "
        f"{ENCUMBRANCE_LINE:g}%: fired when it secures `promoter_borrowing`, else contested. Rising "
        f"{PLEDGE_RISING_QUARTERS}+ quarters at or under {ENCUMBRANCE_LINE:g}%: contested. `promoter_borrowing` = pledges "
        "and NDUs securing the promoter group's or sponsor's own loans (e.g. Affle 3i, Sagility); `company_funding` = "
        "covenants on the company's own refinance (e.g. NHB NDUs at Aadhar, Home First); `no_loan` = contractual "
        "lock-ins, retention agreements (e.g. 360 ONE).",
        f"- `receivables`: null (financial track; or not verified), or {{`ocf_pat_5y` (5-yr cumulative consolidated OCF / "
        "consolidated PAT before minority interest, the same scope on both sides; null if unknown), `recv_growth_fy` / `rev_growth_fy` (receivables and revenue growth in the latest audited full year, as "
        "fractions; receivables from the audited balance sheet, not estimated from debtor days unless it is not filed, and "
        "then say so in `detail`), `recv_growth_h1` / `rev_growth_h1` (receivables at the latest half-year end vs the "
        "same date a year earlier, from the half-year statement of assets and liabilities filed with the Q2 / Q4 "
        "results under SEBI Reg 33 (both dates appear in the current and prior-year filings); revenue for the same two "
        "halves. Never estimate these from debtor days; null only when a filing cannot be found, and then list the "
        "filings you tried in `data_issues`), `recv_growth_3y` / `rev_growth_3y` (optional: receivables and revenue "
        "growth over the last 3 audited years, e.g. Mar-23 to Mar-26), `detail`}}. Below {CASH_CONVERSION_LINE:g} OCF/PAT the code fires the cash-conversion veto (standard "
        f"track). The code decides \"receivables outgrowing revenue\": the full year outgrows when receivables growth "
        f"beats revenue growth by at least {RECEIVABLES_MATERIAL * 100:g} percentage points; it outgrows and the "
        "half-year confirms (any outgrowth) "
        f"(or is null) => fired below {RECEIVABLES_OCF_PAT:g}x OCF/PAT, contested at or above; the full year outgrows but "
        "the half-year reverses it, or the 3-year growth does not outgrow by the same margin (a low base) => contested; "
        f"the full year under the margin but the half-year outgrowing by it, with the 3 years outgrowing by it too or "
        f"OCF/PAT below {RECEIVABLES_OCF_PAT:g}x => contested; otherwise no finding.",
        f"- `eps_history`: [{{`period`, `eps`}}, ...] oldest first, the last entry the latest full year, at least six "
        "years (Screener's annual EPS on today's share basis); null only when there is no history. The code takes the "
        f"5-yr EPS CAGR and caps the base case's EPS growth at the lower of it and {GROWTH_CAP_MAX:.0%}/yr (the latest "
        "year taken at `eps_underlying` when that is lower): `validate` rejects a higher `eps_base_3y` (growth measured "
        "from `eps_underlying` when recorded, else `eps_reported`). No positive 5-yr CAGR (loss year, decline, under "
        "six years) => growth not anchored: a PASS is capped at GREY. Base-case growth above the 3-yr EPS CAGR also "
        "caps a PASS at GREY (growth above the recent trend). Optional "
        "`eps_scope_break`: the first period of `eps_history` on a new scope (an acquisition, merger or demerger that "
        "makes earlier EPS not comparable); inside the last five years it leaves growth not anchored.",
        f"- `auditor`: null (not verified; caps a PASS at GREY), or {{`finding`: {q(AUDITOR_FINDINGS)}, `detail`}}. "
        "`annual_qualified` (qualified/adverse annual opinion) and `resignation` (mid-term) fire the veto. A "
        "resignation is contested instead when you record all three of `concerns_stated`: false (the auditor's letter "
        "and the company state no concerns), `audit_continues`: true (a joint or successor auditor is in place) and "
        "`next_annual_clean`: true (the next annual opinion is unmodified); leave them out when not verified. "
        "`quarterly_only` (Reg 33 / limited-review qualification, annual clean) and `comparatives_only` (an annual "
        "qualification that only carries an earlier year's point into the comparatives) are contested.",
        "- `lender` (financial track, banks / NBFCs / HFCs; leave out otherwise): {`cet1` (core capital: CET1 for "
        "banks, Tier 1 for NBFCs/HFCs, %), `cet1_min` (the RBI minimum for that ratio incl. buffers, %), `gnpa`, "
        "`gnpa_1y_ago` (gross bad loans, % of gross advances, latest quarter and a year earlier), `nnpa` (net, %), "
        "`pcr` (provision coverage excluding technical write-offs, %), `writeoff_sale_ttm` (write-offs plus loans sold "
        "to ARCs over the last 12 months, % of gross advances), `roa_5y` (5-yr average ROA, %), `detail`, optional "
        "`writeoff_sale_5y_avg` (the 5-yr average of the same yearly ratio, for lenders whose normal write-offs are "
        "high, e.g. card issuers: the clean-up check then counts only write-offs above it)}; null for "
        "a figure not found. Percentages are plain numbers (1.43 for 1.43%). The code: core capital within "
        f"{CAPITAL_BUFFER:g} points of the minimum, net bad loans over {NNPA_CONTESTED:g}% (fired over "
        f"{NNPA_FIRED:g}%), coverage under {COVERAGE_MIN:g}% with gross bad loans over {COVERAGE_GNPA:g}%, or a fall in "
        "gross bad loans of over a third in a year that write-offs and sales explain more than half of => contested; "
        f"a 5-yr average ROA under {ROA_ANCHOR:g}%, or `cet1` / `nnpa` / `roa_5y` null => a PASS is capped at GREY.",
        "- `insurer` (financial track, general insurers only): {`combined_ratios` (last 5 years, %, oldest first), "
        f"`detail`}}. Above {COMBINED_RATIO_LINE:g}% in {COMBINED_RATIO_YEARS} or more of the 5 years, or fewer than 5 "
        "years recorded => a PASS is capped at GREY.",
        "- `enforcement` (optional): open SEBI, ED, SFIO or CBI actions against the company (or entities merged into "
        "it) or its promoters for fraud, fund diversion, insider trading or price manipulation, as [{`agency`, "
        "`against`, `conduct_to` (year the alleged conduct ended, an integer), `charge_sheet` (true if a charge-sheet "
        f"is filed or anyone is convicted), `detail`}}]. The code fires the veto when `charge_sheet` is true or the "
        f"conduct is within {ENFORCEMENT_RECENT_YEARS} years of the report date; otherwise it is contested.",
        f"- `other_vetoes`: every other veto that applies, as {{`rule`, `detail`, `status`: {q(VETO_STATUS)}}} (e.g. "
        "related-party loans or guarantees). The cash-conversion, rising-pledge, encumbrance, receivables, auditor and "
        "enforcement vetoes are computed: leave them out.",
        "- `downgrade`: null, or {`to`: `GREY` | `FAIL`, `reason`} when weak business, moat or management gates warrant "
        "a lower verdict than price and vetoes allow. It can only lower. Stars never change the verdict.",
        "- `price_note`: \"\" normally; when any of price, dividend_yield, eps_reported or eps_base_3y is null "
        "(recent listing, loss or trough earnings), say why. Missing data gives GREY, never PASS or FAIL.",
    ]


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0

ORDER = {"FAIL": 0, "GREY": 1, "PASS": 2}


def _lower(a: str, b: str) -> str:
    return a if ORDER[a] <= ORDER[b] else b


def _ret(end, start, yld) -> float | None:
    if not (_num(end) and _num(start)) or not isinstance(yld, (int, float)) or isinstance(yld, bool) or yld < 0:
        return None
    return round((end / start) ** (1 / HORIZON_YEARS) - 1 + yld, RETURN_DP)


def fin_type(f: dict, track: str | None) -> str | None:
    """The financial-track business type: facts.financial_type, else lender / insurer inferred from facts.lender /
    facts.insurer, else None. None off the financial track."""
    if track != "financial":
        return None
    return f.get("financial_type") or ("lender" if f.get("lender") else "insurer" if f.get("insurer") else None)


def cash_checked(f: dict, track: str | None) -> bool:
    """Whether the cash-conversion checks apply: the standard track, and fee businesses on the financial track."""
    return track == "standard" or fin_type(f, track) == "fee"


def _vetoes(f: dict, track: str | None = None, as_of: int | None = None) -> list[dict]:
    """Veto findings ({rule, detail, status}) from the facts; rulings decide fired vs contested. The cash-conversion
    veto does not apply on the financial track."""
    out = []
    e = f.get("encumbrance")
    if e and isinstance(e.get("pct_promoter"), (int, float)) and e["pct_promoter"] > ENCUMBRANCE_LINE:
        status = "fired" if e.get("secures") == "promoter_borrowing" else "contested"
        out.append(dict(rule=RULE_ENCUMBRANCE, status=status,
                        detail=f"{e['pct_promoter']:g}% of promoter shares, secures {e.get('secures')}: {e.get('detail', '')}".rstrip(": ")))
    elif e and isinstance(e.get("rising_quarters"), int) and e["rising_quarters"] >= PLEDGE_RISING_QUARTERS \
            and isinstance(e.get("pct_promoter"), (int, float)) and e["pct_promoter"] > 0:
        out.append(dict(rule=RULE_PLEDGE_RISING, status="contested",
                        detail=f"pledged share rising {e['rising_quarters']} consecutive quarters to {e['pct_promoter']:g}%"))
    r = f.get("receivables")
    ocf5 = (r or {}).get("ocf_pat_5y")
    if (track is None or cash_checked(f, track)) and isinstance(ocf5, (int, float)) and not isinstance(ocf5, bool) \
            and round(ocf5, 2) < CASH_CONVERSION_LINE:
        out.append(dict(rule=RULE_CASH, status="fired", detail=f"5-yr OCF/PAT {ocf5:.2f}x"))
    trend = receivables_trend(r)
    if trend:
        ocf = r.get("ocf_pat_5y")
        known = isinstance(ocf, (int, float)) and not isinstance(ocf, bool)
        status = "fired" if trend == "outgrows" and known and round(ocf, 2) < RECEIVABLES_OCF_PAT else "contested"
        ocf_txt = f"5-yr OCF/PAT {ocf:.2f}x" if known else "5-yr OCF/PAT not known"
        why = _growth_text(r) if "recv_growth_fy" in r else ""
        out.append(dict(rule=RULE_RECEIVABLES, status=status,
                        detail="; ".join(x for x in (ocf_txt, why) if x) + (f": {r['detail']}" if r.get("detail") else "")))
    a = f.get("auditor")
    if a and a.get("finding") in ("annual_qualified", "resignation", "quarterly_only", "comparatives_only"):
        cleared = a["finding"] == "resignation" and all(a.get(k) is v for k, v in RESIGNATION_CLEAR.items())
        status = "contested" if a["finding"] in ("quarterly_only", "comparatives_only") or cleared else "fired"
        note = " (no concerns stated, audit continues, next annual opinion clean)" if cleared else ""
        out.append(dict(rule=RULE_AUDITOR, status=status,
                        detail=f"{a['finding']}{note}: {a.get('detail', '')}".rstrip(": ")))
    year = as_of or _today_year()
    for c in f.get("enforcement") or []:
        recent = year - c["conduct_to"] <= ENFORCEMENT_RECENT_YEARS
        status = "fired" if c["charge_sheet"] or recent else "contested"
        why = "charge-sheet / conviction" if c["charge_sheet"] else \
            f"alleged conduct to {c['conduct_to']}, {'within' if recent else 'over'} {ENFORCEMENT_RECENT_YEARS} years, no charge-sheet"
        out.append(dict(rule=RULE_ENFORCEMENT, status=status,
                        detail=f"{c['agency']} vs {c['against']} ({why}): {c['detail']}"))
    out += _lender_vetoes(f.get("lender")) if fin_type(f, track) == "lender" else []
    out += [dict(rule=v["rule"], detail=v["detail"], status=v["status"]) for v in f.get("other_vetoes") or []]
    return out


def _lender_vetoes(L: dict | None) -> list[dict]:
    """F1-F4 from facts.lender (percentages as numbers, e.g. 1.43 for 1.43%). A null figure skips its check."""
    if not L:
        return []
    out, n = [], lambda k: L.get(k) if isinstance(L.get(k), (int, float)) and not isinstance(L.get(k), bool) else None
    if n("cet1") is not None and n("cet1_min") is not None and round(n("cet1") - n("cet1_min"), 2) < CAPITAL_BUFFER:
        out.append(dict(rule=RULE_CAPITAL, status="contested",
                        detail=f"core capital {n('cet1'):g}% vs RBI minimum {n('cet1_min'):g}%: under {CAPITAL_BUFFER:g} points of buffer"))
    if n("nnpa") is not None and n("nnpa") > NNPA_CONTESTED:
        out.append(dict(rule=RULE_NNPA, status="fired" if n("nnpa") > NNPA_FIRED else "contested",
                        detail=f"net bad loans {n('nnpa'):g}% of net advances (lines {NNPA_CONTESTED:g}% / {NNPA_FIRED:g}%)"))
    if n("pcr") is not None and n("gnpa") is not None and n("pcr") < COVERAGE_MIN and n("gnpa") > COVERAGE_GNPA:
        out.append(dict(rule=RULE_COVERAGE, status="contested",
                        detail=f"provision coverage {n('pcr'):g}% with gross bad loans {n('gnpa'):g}%"))
    g0, g1, w, w5 = n("gnpa_1y_ago"), n("gnpa"), n("writeoff_sale_ttm"), n("writeoff_sale_5y_avg")
    excess = None if w is None else max(w - w5, 0) if w5 is not None else w
    if g0 and g1 is not None and excess is not None and round(g0 - g1, 2) > round(g0 / 3, 2) \
            and round(excess, 2) > round((g0 - g1) / 2, 2):
        base = f" ({excess:g} points above its 5-yr average {w5:g}%)" if w5 is not None else ""
        out.append(dict(rule=RULE_CLEANUP, status="contested",
                        detail=f"gross bad loans {g0:g}% -> {g1:g}% in a year; write-offs and loan sales {w:g}% of loans"
                               f"{base} explain over half of the fall"))
    return out


def financial_caps(f: dict, track: str | None = "financial") -> list[str]:
    """F5 / F6 reasons that cap a PASS at GREY on the financial track; also any lender key fact left null, and a
    business type not recorded. Holding companies and fee businesses skip the lender and insurer caps."""
    t = fin_type(f, track)
    if t is None:
        return [f"financial business type not recorded (facts.financial_type: {' | '.join(FIN_TYPES)})"]
    out = []
    L, I = (f.get("lender") if t == "lender" else None), (f.get("insurer") if t == "insurer" else None)
    if t == "lender" and not L:
        out.append("lender facts not verified (facts.lender)")
    if t == "insurer" and not I:
        out.append("insurer facts not verified (facts.insurer)")
    if L:
        missing = [k for k in ("cet1", "nnpa", "roa_5y") if L.get(k) is None]
        if missing:
            out.append(f"lender facts not verified ({', '.join(missing)})")
        elif L["roa_5y"] < ROA_ANCHOR:
            out.append(f"5-yr average ROA {L['roa_5y']:g}% < {ROA_ANCHOR:g}%")
    if I:
        cr = I.get("combined_ratios") or []
        bad = sum(1 for x in cr if x > COMBINED_RATIO_LINE)
        if len(cr) < 5:
            out.append("insurer combined ratios not verified (need 5 years)")
        elif bad >= COMBINED_RATIO_YEARS:
            out.append(f"combined ratio above {COMBINED_RATIO_LINE:g}% in {bad} of the last 5 years")
    return out


def receivables_trend(r: dict | None) -> str | None:
    """'outgrows', 'conflict' (full year outgrows, latest half-year reverses it), 'base' (full year outgrows but the
    last 3 audited years do not: a low base), 'halfyear' (full year under the margin, the half-year outgrows by it and
    the 3 years or weak cash conversion confirm) or None. Schema 2 records the call
    itself (outgrow_revenue); schema 3 records the growth rates and the code makes the call."""
    if not r:
        return None
    if "recv_growth_fy" not in r:
        return "outgrows" if r.get("outgrow_revenue") is True else None
    h1, rh1 = r.get("recv_growth_h1"), r.get("rev_growth_h1")
    g3, rg3 = r.get("recv_growth_3y"), r.get("rev_growth_3y")
    if round(r["recv_growth_fy"] - r["rev_growth_fy"], 3) < RECEIVABLES_MATERIAL:
        # 23 Dec 2026: the half-year alone can only contest: it outgrows by the margin and either the 3 years do too
        # or 5-yr OCF/PAT is below RECEIVABLES_OCF_PAT
        ocf = r.get("ocf_pat_5y")
        h1_out = h1 is not None and rh1 is not None and round(h1 - rh1, 3) >= RECEIVABLES_MATERIAL
        y3_out = g3 is not None and rg3 is not None and round(g3 - rg3, 3) >= RECEIVABLES_MATERIAL
        weak = isinstance(ocf, (int, float)) and not isinstance(ocf, bool) and round(ocf, 2) < RECEIVABLES_OCF_PAT
        return "halfyear" if h1_out and (y3_out or weak) else None
    if h1 is not None and rh1 is not None and round(h1, 3) <= round(rh1, 3):
        return "conflict"
    if g3 is not None and rg3 is not None and round(g3 - rg3, 3) < RECEIVABLES_MATERIAL:
        return "base"
    return "outgrows"


def _growth_text(r: dict) -> str:
    fy = f"full year receivables {r['recv_growth_fy']:+.1%} vs revenue {r['rev_growth_fy']:+.1%}"
    if r.get("recv_growth_h1") is None or r.get("rev_growth_h1") is None:
        out = fy + "; half-year n/a"
    else:
        out = fy + f"; latest half-year {r['recv_growth_h1']:+.1%} vs {r['rev_growth_h1']:+.1%}"
    if r.get("recv_growth_3y") is not None and r.get("rev_growth_3y") is not None:
        out += f"; 3 years {r['recv_growth_3y']:+.1%} vs {r['rev_growth_3y']:+.1%}"
    return out


def eps_cagr(history, years: int = 5, end: float | None = None) -> float | None:
    """EPS CAGR over the last `years` from facts.eps_history (oldest first; last = latest full year), ending at `end`
    when given (else the latest year): None when the history is too short or either end is not positive."""
    if not isinstance(history, list) or len(history) < years + 1:
        return None
    a, b = history[-years - 1].get("eps"), history[-1].get("eps") if end is None else end
    if not (_num(a) and _num(b)):
        return None
    return round((b / a) ** (1 / years) - 1, RETURN_DP)


def eps_cagr_5y(history) -> float | None:
    """5-yr EPS CAGR from facts.eps_history: None with fewer than six years or a non-positive end."""
    return eps_cagr(history, 5)


def implied_growth(f: dict) -> float | None:
    """The base case's EPS growth per year: eps_base_3y vs today's EPS (underlying when recorded)."""
    start = f.get("eps_underlying") or f.get("eps_reported")
    return round((f["eps_base_3y"] / start) ** (1 / HORIZON_YEARS) - 1, RETURN_DP) \
        if _num(f.get("eps_base_3y")) and _num(start) else None


def _cagr_end(f: dict) -> float | None:
    """eps_underlying when it is below the latest year's EPS (one-offs only tighten the growth tests), else None."""
    h = f.get("eps_history")
    last = h[-1].get("eps") if isinstance(h, list) and h and isinstance(h[-1], dict) else None
    u = f.get("eps_underlying")
    return u if _num(u) and _num(last) and u < last else None


def trend_gap(f: dict) -> str | None:
    """Soft cap (23 Dec 2026): the reason a PASS is capped at GREY when the base case's EPS growth is above the 3-yr
    EPS CAGR (growth above the recent trend), else None."""
    g, c3 = implied_growth(f), eps_cagr(f.get("eps_history"), 3, _cagr_end(f))
    if g is None or not isinstance(f.get("eps_history"), list) or len(f["eps_history"]) < 4:
        return None
    if c3 is None or g > c3:
        return f"base-case EPS growth {g:.1%}/yr above the 3-yr EPS CAGR {'n/a' if c3 is None else f'{c3:.1%}'}"
    return None


def growth_cap(f: dict) -> tuple[float | None, str]:
    """(cap, why): the lower of the 5-yr EPS CAGR and GROWTH_CAP_MAX, or (None, reason) when not anchored. The latest
    year's EPS is replaced by eps_underlying when that is lower (one-offs only tighten the cap); a scope break
    (facts.eps_scope_break, a period inside the last five years) leaves growth not anchored."""
    h = f.get("eps_history")
    brk = f.get("eps_scope_break")
    if brk and isinstance(h, list) and brk in [y.get("period") for y in h[-5:]]:
        return None, f"scope break in {brk} inside the 5-yr window"
    end = _cagr_end(f)
    c5 = eps_cagr(h, 5, end)
    if c5 is None:
        return None, "facts.eps_history lacks six positive-ended years"
    if c5 <= 0:
        return None, f"5-yr EPS CAGR {c5:.1%} is not positive"
    tail = " (latest year on underlying EPS)" if end is not None else ""
    return min(c5, GROWTH_CAP_MAX), f"lower of 5-yr EPS CAGR {c5:.1%} and {GROWTH_CAP_MAX:.0%}{tail}"


def _today_year() -> int:
    import datetime
    return datetime.date.today().year


def as_of_year(d: dict) -> int | None:
    """The year of the result's report date (…-YYYYMMDD.md), the as-of date for age-based rulings."""
    m = re.search(r"-(\d{4})\d{4}\.md$", str(d.get("report") or ""))
    return int(m.group(1)) if m else None


def compute_verdict(facts: dict, target_base, track: str | None = None, as_of: int | None = None) -> dict:
    """The verdict from Checklist facts: {verdict, veto, computed}. Rules, in order:
    1. a fired veto => FAIL;
    2. price ceiling from the base-case return: not computable => GREY, < FAIL_BELOW => FAIL, < PASS_FROM => GREY,
       else PASS; a PASS whose flat-multiple return is not computable or < FLAT_PASS_FROM, or whose encumbrance or
       auditor fact is null (not verified), or on the standard track whose 5-yr OCF/PAT is null, is capped at GREY;
    3. a contested veto caps at GREY; 4. the agent's downgrade (never an upgrade) lowers it further.
    Returns are rounded to 0.1 percentage point before comparing. Stars play no part."""
    f = facts or {}
    reasons: list[str] = []
    yld = f.get("dividend_yield")
    base = _ret(target_base, f.get("price"), yld)
    flat = _ret(f.get("eps_base_3y"), f.get("eps_reported"), yld)
    flat_u = _ret(f.get("eps_base_3y"), f.get("eps_underlying"), yld) if f.get("eps_underlying") else None
    if flat is not None and flat_u is not None and flat_u < flat:
        reasons.append(f"flat-multiple on underlying EPS {flat_u:.1%}/yr is lower than on reported {flat:.1%}/yr: "
                       "the lower is used (one-offs can only make the test harder)")
        flat = flat_u
    if base is None:
        ceiling = "GREY"
        reasons.append("price test not computable" + (f" ({f['price_note']})" if f.get("price_note") else ""))
    elif base < FAIL_BELOW:
        ceiling = "FAIL"
        reasons.append(f"base-case return {base:.1%}/yr < {FAIL_BELOW:.0%}")
    elif base < PASS_FROM:
        ceiling = "GREY"
        reasons.append(f"base-case return {base:.1%}/yr: {FAIL_BELOW:.0%} to <{PASS_FROM:.0%} caps at GREY")
    else:
        ceiling = "PASS"
        reasons.append(f"base-case return {base:.1%}/yr >= {PASS_FROM:.0%}")
        if flat is None:
            ceiling = "GREY"
            reasons.append("flat-multiple return not computable: PASS capped at GREY")
        elif flat < FLAT_PASS_FROM:
            ceiling = "GREY"
            reasons.append(f"flat-multiple return {flat:.1%}/yr < {FLAT_PASS_FROM:.0%}: PASS capped at GREY")
        else:
            reasons.append(f"flat-multiple return {flat:.1%}/yr >= {FLAT_PASS_FROM:.0%}")
    unverified = [k for k in ("encumbrance", "auditor") if f.get(k) is None]
    if cash_checked(f, track) and (f.get("receivables") or {}).get("ocf_pat_5y") is None:
        unverified.append("cash conversion (receivables.ocf_pat_5y)")
    if "eps_history" in f and ceiling == "PASS" and growth_cap(f)[0] is None:
        ceiling = "GREY"
        reasons.append(f"growth not anchored ({growth_cap(f)[1]}): PASS capped at GREY")
    if "eps_history" in f and ceiling == "PASS" and (gap := trend_gap(f)):
        ceiling = "GREY"
        reasons.append(f"{gap}: PASS capped at GREY")
    if track == "financial" and ceiling == "PASS":
        for why in financial_caps(f, track):
            ceiling = "GREY"
            reasons.append(f"{why}: PASS capped at GREY")
    if ceiling == "PASS" and unverified:
        ceiling = "GREY"
        reasons.append(f"not verified: {', '.join(unverified)}: PASS capped at GREY")
    v = ceiling
    vetoes = _vetoes(f, track, as_of)
    fired = [x for x in vetoes if x["status"] == "fired"]
    contested = [x for x in vetoes if x["status"] == "contested"]
    for x in fired:
        reasons.append(f"fired veto: {x['rule']} => FAIL")
    for x in contested:
        reasons.append(f"contested veto: {x['rule']} => GREY at most")
    if fired:
        v = "FAIL"
    elif contested:
        v = _lower(v, "GREY")
    d = f.get("downgrade")
    if d and d.get("to") in ORDER and ORDER[d["to"]] < ORDER[v]:
        v = d["to"]
        reasons.append(f"downgraded to {v}: {d.get('reason', '')}")
    veto = (fired or contested or [None])[0]
    return dict(verdict=v, veto=veto, computed=dict(base_return=base, flat_return=flat, ceiling=ceiling, reasons=reasons))


RENDER_BLOCKS = ("verdict", "price", "redflags", "stars")
LABEL = {"PASS": "✅ Pass", "GREY": "❓ Grey", "FAIL": "❌ Fail"}   # the one verdict label (reports, index summary, site)


# ---------------------------------------------------------------- display: plain text, callers escape for HTML

LEGACY = "(legacy)"   # schema 1: verdict judged by the agent before 22 Dec 2026, not recomputed from facts


def verdict_label(d: dict) -> str:
    return LABEL[d["verdict"]] + (" 🔍" if "audit" in d else "") + ("" if "schema" in d else f" {LEGACY}")


def pe_text(d: dict) -> str:
    return f"{d['pe_ttm']:.1f}x {d['pe_basis']}" if d.get("pe_ttm") else "n/a"


def entry_text(d: dict) -> str:
    return f"₹{d['entry_price']:,.0f} · {d['entry_basis']}" if d.get("entry_price") else "n/a"


def veto_text(d: dict, detail: bool = False) -> str:
    v = d.get("veto")
    if v is None:
        return "none"
    return f"{v['status']}: {v['rule']}" + (f" ({v['detail']})" if detail else "")


def targets_text(d: dict, bold: tuple[str, str] = ("**", "**")) -> str:
    if d.get("target_base") is None:
        return "n/a"
    return f"₹{d['target_bear']:,.0f} / {bold[0]}₹{d['target_base']:,.0f}{bold[1]} / ₹{d['target_bull']:,.0f}"


def moves_text(d: dict, price: float | None) -> str:
    """Move from today's price to the base and bear targets."""
    if not price or d.get("target_base") is None:
        return "n/a"
    return f"{d['target_base'] / price - 1:+.0%} · {d['target_bear'] / price - 1:+.0%}"


def stars_text(d: dict) -> str:
    st = d.get("stars") or {}
    return " ".join(str(st.get(k, "?")) for k in STAR_KEYS)
_BLOCK_RE = re.compile(r"<!-- render:(\w+) -->.*?<!-- /render -->", re.S)


def _pct(x) -> str:
    return "n/a" if x is None else f"{x:.1%}"


def render_block(name: str, d: dict) -> str:
    """The markdown for one generated report block of a schema-2 result."""
    f, c = d.get("facts") or {}, d.get("computed") or {}
    if name == "verdict":
        L = [f"**Verdict: {LABEL[d['verdict']]}** (computed by `tools/checklist_result.py` from the recorded facts)", "",
             f"- Base-case return {_pct(c.get('base_return'))}/yr · flat-multiple return {_pct(c.get('flat_return'))}/yr · "
             f"price ceiling {c.get('ceiling')}"]
        L += [f"- {r}" for r in c.get("reasons", [])]
        v = d.get("veto")
        L.append("- Veto: none" if v is None else f"- Veto ({v['status']}): {v['rule']}: {v['detail']}")
        return "\n".join(L)
    if name == "price":
        price = f.get("price")
        mv = lambda t: "" if not (t and price) else f" ({t / price - 1:+.0%})"  # noqa: E731
        tgt = lambda k: "n/a" if d.get(k) is None else f"₹{d[k]:,.0f}{mv(d[k])}"  # noqa: E731
        y = f.get("dividend_yield")
        return "\n".join([
            "| Price | Regular yield | PE (basis) | Entry (basis) | Bear (3y) | Base (3y) | Bull (3y) |",
            "|---|---|---|---|---|---|---|",
            f"| {'n/a' if price is None else f'₹{price:,.2f}'} | {'n/a' if y is None else f'{y:.1%}'} | "
            f"{'n/a' if d.get('pe_ttm') is None else f'{d['pe_ttm']:.1f}x ({d['pe_basis']})'} | "
            f"{'n/a' if d.get('entry_price') is None else f'₹{d['entry_price']:,.0f} ({d['entry_basis']})'} | "
            f"{tgt('target_bear')} | {tgt('target_base')} | {tgt('target_bull')} |"]
            + ([f"", f"Exit PE {f['exit_pe']:g}x × base-case EPS ₹{f['eps_base_3y']:,.2f} = base target; cap "
                   f"{_cap_text(f)}"] if f.get("exit_pe") and f.get("eps_base_3y") else [])
            + ([f"", f"Base-case EPS growth {_pct(implied_growth(f))}/yr; cap "
                   + (f"{growth_cap(f)[0]:.1%} ({growth_cap(f)[1]})" if growth_cap(f)[0] is not None
                      else f"none ({growth_cap(f)[1]})")] if "eps_history" in f else [])
            + ([f"", f"Price note: {f['price_note']}"] if f.get("price_note") else []))
    if name == "redflags":
        def row(check, val, fmt, empty="not verified"):
            return f"| {check} | {empty if val is None else fmt(val)} |"
        L = ["| Check | Finding |", "|---|---|",
             row("Promoter pledge / encumbrance", f.get("encumbrance"),
                 lambda e: f"{e['pct_promoter']:g}% of promoter shares, secures {e['secures']}"
                           + (f", rising {e['rising_quarters']} quarters" if e.get("rising_quarters") else "") + f": {e['detail']}"),
             row("Receivables vs revenue", f.get("receivables"),
                 lambda r: f"{ {'outgrows': 'outgrowing', 'conflict': 'full year outgrowing, half-year reverses', 'base': 'full year outgrowing, 3 years not (low base)', 'halfyear': 'half-year outgrowing (full year under the margin)', None: 'not outgrowing'}[receivables_trend(r)]} revenue"
                           + (f" ({_growth_text(r)})" if "recv_growth_fy" in r else "")
                           + f"; 5-yr OCF/PAT {'n/a' if r.get('ocf_pat_5y') is None else f'{r['ocf_pat_5y']:.2f}x'}: {r['detail']}",
                 "n/a (financial track)" if d.get("track") == "financial" and not cash_checked(f, "financial") else "not verified"),
             row("Auditor", f.get("auditor"), lambda a: f"{a['finding']}: {a['detail']}")]
        pc = lambda x: "n/a" if x is None else f"{x:g}%"  # noqa: E731
        if f.get("financial_type"):
            L.append(f"| Financial business type | {f['financial_type']} |")
        if f.get("lender"):
            x = f["lender"]
            L.append(f"| Lender quality | core capital {pc(x['cet1'])} (min {pc(x['cet1_min'])}); gross bad loans "
                     f"{pc(x['gnpa_1y_ago'])} -> {pc(x['gnpa'])}, net {pc(x['nnpa'])}; coverage {pc(x['pcr'])}; "
                     f"write-offs + sales 12m {pc(x['writeoff_sale_ttm'])}; 5-yr ROA {pc(x['roa_5y'])}: {x['detail']} |")
        if f.get("insurer"):
            L.append(f"| Combined ratio | {', '.join(f'{c:g}%' for c in f['insurer']['combined_ratios'])}: "
                     f"{f['insurer']['detail']} |")
        L += [f"| {v['rule']} | {v['status']}: {v['detail']} |"
              for v in (_lender_vetoes(f.get("lender")) if fin_type(f, d.get("track")) == "lender" else [])]
        L += [f"| {v['rule']} | {v['status']}: {v['detail']} |" for v in f.get("other_vetoes") or []]
        dg = f.get("downgrade")
        if dg:
            L.append(f"| Downgrade | to {dg['to']}: {dg['reason']} |")
        return "\n".join(L)
    if name == "stars":
        st = d.get("stars") or {}
        return " · ".join(f"{k.capitalize()} {'★' * st[k]}{'☆' * (5 - st[k])}" for k in STAR_KEYS if k in st)
    raise KeyError(name)


def _cap_text(f: dict) -> str:
    li, b = f.get("listing"), f.get("pe_band")
    if li:
        pm = peer_median(li)
        return (f"IPO PE {li['ipo_pe'] if li['ipo_pe'] else 'n/a'}x / listed-peer median "
                f"{pm if pm else 'n/a'}x (recent listing; peers with PE 0-{PEER_PE_MAX:g}x)")
    return f"PE-band median {b['median']:.1f}x ({b['source']}, {b['years']} yrs)" if b else "n/a"


def render_report(text: str, d: dict) -> tuple[str, list[str]]:
    """Fill every `<!-- render:NAME -->` block in a report from the result: (new text, blocks missing from it)."""
    found = set()

    def fill(m):
        name = m.group(1)
        found.add(name)
        if name not in RENDER_BLOCKS:
            return m.group(0)
        return f"<!-- render:{name} -->\n{render_block(name, d)}\n<!-- /render -->"
    out = _BLOCK_RE.sub(fill, text)
    return out, [b for b in RENDER_BLOCKS if b not in found]


def _facts_problems(f: object, schema: int = 2) -> list[str]:
    if not isinstance(f, dict):
        return ["facts must be an object"]
    p = []
    keys = FACT_KEYS_V3 if schema == 3 else FACT_KEYS
    missing = [k for k in keys if k not in f]
    if missing:
        p.append(f"facts missing: {', '.join(missing)}")
    extra = [k for k in f if k not in keys + OPTIONAL_FACTS]
    if extra:
        p.append(f"facts has unknown keys: {', '.join(extra)}")
    for k in ("price", "eps_base_3y", "eps_underlying"):
        if f.get(k) is not None and not _num(f[k]):
            p.append(f"facts.{k} must be a positive number or null")
    eps = f.get("eps_reported")
    if eps is not None and not (isinstance(eps, (int, float)) and not isinstance(eps, bool)):
        p.append("facts.eps_reported must be a number or null (zero or negative: flat-multiple not computable)")
    y = f.get("dividend_yield")
    if y is not None and not (isinstance(y, (int, float)) and not isinstance(y, bool) and 0 <= y < 0.5):
        p.append("facts.dividend_yield must be a fraction (0.012 = 1.2%), regular dividends only")
    if not isinstance(f.get("price_note", ""), str):
        p.append("facts.price_note must be a string")
    if any(f.get(k) is None for k in ("price", "dividend_yield", "eps_reported", "eps_base_3y")) and not f.get("price_note"):
        p.append("facts.price_note must say why a price fact is null")
    e = f.get("encumbrance")
    if e is not None and not (isinstance(e, dict) and isinstance(e.get("pct_promoter"), (int, float))
                              and e.get("secures") in SECURES and isinstance(e.get("detail"), str)
                              and (e.get("rising_quarters") is None or (isinstance(e["rising_quarters"], int)
                                                                        and not isinstance(e["rising_quarters"], bool)
                                                                        and e["rising_quarters"] >= 0))):
        p.append(f"facts.encumbrance must be null or {{pct_promoter, secures: {'|'.join(SECURES)}, detail"
                 + (", rising_quarters: int}" if schema == 3 else "}"))
    if schema == 3:
        p += _exit_problems(f)
    r = f.get("receivables")
    isnum = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)  # noqa: E731
    if schema == 3:
        if r is not None and not (isinstance(r, dict) and set(RECEIVABLES_V3) <= set(r) <= set(RECEIVABLES_V3 + RECEIVABLES_V3_OPTIONAL)
                                  and all(r.get(k) is None or isnum(r[k]) for k in RECEIVABLES_V3_OPTIONAL)
                                  and isnum(r["recv_growth_fy"]) and isnum(r["rev_growth_fy"])
                                  and all(r[k] is None or isnum(r[k]) for k in ("ocf_pat_5y", "recv_growth_h1", "rev_growth_h1"))
                                  and isinstance(r["detail"], str)):
            p.append("facts.receivables must be null or {ocf_pat_5y: number|null, recv_growth_fy, rev_growth_fy "
                     "(fractions), recv_growth_h1, rev_growth_h1 (fractions or null), detail}")
    elif r is not None and not (isinstance(r, dict) and isinstance(r.get("outgrow_revenue"), bool)
                                and (r.get("ocf_pat_5y") is None or isinstance(r.get("ocf_pat_5y"), (int, float)))
                                and isinstance(r.get("detail"), str)):
        p.append("facts.receivables must be null or {outgrow_revenue: bool, ocf_pat_5y: number|null, detail}")
    a = f.get("auditor")
    if a is not None and not (isinstance(a, dict) and a.get("finding") in AUDITOR_FINDINGS and isinstance(a.get("detail"), str)
                              and set(a) <= {"finding", "detail", *RESIGNATION_CLEAR}
                              and all(isinstance(a[k], bool) for k in RESIGNATION_CLEAR if k in a)):
        p.append(f"facts.auditor must be null or {{finding: {'|'.join(AUDITOR_FINDINGS)}, detail}}, a resignation "
                 f"optionally with {', '.join(RESIGNATION_CLEAR)} (booleans)")
    ft = f.get("financial_type")
    if ft is not None and ft not in FIN_TYPES:
        p.append(f"facts.financial_type must be one of {FIN_TYPES} (financial track) or left out")
    sb = f.get("eps_scope_break")
    if sb is not None and not (isinstance(sb, str) and sb in [y.get("period") for y in f.get("eps_history") or []
                                                              if isinstance(y, dict)]):
        p.append("facts.eps_scope_break must be a period in facts.eps_history (the first year on the new scope)")
    L = f.get("lender")
    if L is not None and not (isinstance(L, dict) and set(LENDER_KEYS) <= set(L) <= set(LENDER_KEYS + LENDER_OPTIONAL)
                              and isinstance(L["detail"], str)
                              and all(L[k] is None or isnum(L[k]) for k in L if k != "detail")):
        p.append(f"facts.lender must be null or {{{', '.join(LENDER_KEYS)}}} (percent figures as numbers, null if unknown)")
    I = f.get("insurer")
    if I is not None and not (isinstance(I, dict) and set(I) == {"combined_ratios", "detail"} and isinstance(I["detail"], str)
                              and isinstance(I["combined_ratios"], list) and all(isnum(x) for x in I["combined_ratios"])):
        p.append("facts.insurer must be null or {combined_ratios: [last 5 years, %], detail}")
    en = f.get("enforcement")
    if en is not None and not (isinstance(en, list) and all(
            isinstance(c, dict) and set(c) == {"agency", "against", "conduct_to", "charge_sheet", "detail"}
            and isinstance(c["conduct_to"], int) and not isinstance(c["conduct_to"], bool)
            and isinstance(c["charge_sheet"], bool) and all(isinstance(c[k], str) for k in ("agency", "against", "detail"))
            for c in en)):
        p.append("facts.enforcement must be a list of {agency, against, conduct_to: year, charge_sheet: bool, detail}")
    ov = f.get("other_vetoes")
    if not isinstance(ov, list) or not all(isinstance(v, dict) and set(v) == {"rule", "detail", "status"}
                                           and v["status"] in VETO_STATUS for v in ov):
        p.append("facts.other_vetoes must be a list of {rule, detail, status: fired|contested}")
    dg = f.get("downgrade")
    if dg is not None and not (isinstance(dg, dict) and dg.get("to") in ("GREY", "FAIL")
                               and isinstance(dg.get("reason"), str) and dg["reason"].strip()):
        p.append("facts.downgrade must be null or {to: GREY|FAIL, reason}")
    return p


def _exit_problems(f: dict) -> list[str]:
    """Schema-3 exit-multiple facts: exit_pe, pe_band {median, source, years}, listing {ipo_pe, peer_median_pe, peers}."""
    p = []
    x = f.get("exit_pe")
    if x is not None and not _num(x):
        p.append("facts.exit_pe must be a positive number or null (the base case's exit PE)")
    b = f.get("pe_band")
    if b is not None and not (isinstance(b, dict) and _num(b.get("median")) and b.get("source") in PE_BAND_SOURCES
                              and isinstance(b.get("years"), int) and not isinstance(b.get("years"), bool)):
        p.append(f"facts.pe_band must be null or {{median, source: {'|'.join(PE_BAND_SOURCES)}, years: int}}")
    h = f.get("eps_history")
    if h is not None and not (isinstance(h, list) and all(isinstance(y, dict) and set(y) == {"period", "eps"}
                                                          and isinstance(y["period"], str)
                                                          and isinstance(y["eps"], (int, float)) for y in h)):
        p.append("facts.eps_history must be null or [{period, eps}, ...] oldest first, last = latest full year")
    li = f.get("listing")
    if li is not None and not (isinstance(li, dict) and set(li) == {"ipo_pe", "peer_median_pe", "peers"}
                               and all(li[k] is None or _num(li[k]) for k in ("ipo_pe", "peer_median_pe"))
                               and (li["ipo_pe"] or li["peer_median_pe"] or li["peers"])
                               and isinstance(li["peers"], list)
                               and all(isinstance(q, dict) and set(q) == {"name", "pe"} for q in li["peers"])):
        p.append("facts.listing must be null or {ipo_pe, peer_median_pe (at least one a number), peers: [{name, pe}]}")
    return p


def peer_median(li: dict | None) -> float | None:
    """The listed-peer median PE the code uses: the median of facts.listing.peers with 0 < PE <= PEER_PE_MAX (loss
    makers and trough-earnings outliers left out); None with fewer than PEER_MIN such peers. When no peer carries a
    PE, the recorded peer_median_pe is used (an older result)."""
    if not li:
        return None
    pes = [q["pe"] for q in li.get("peers") or [] if isinstance(q, dict) and _num(q.get("pe"))]
    if not pes:
        return li.get("peer_median_pe") if not li.get("peers") else None
    ok = sorted(x for x in pes if x <= PEER_PE_MAX)
    if len(ok) < PEER_MIN:
        return None
    m = len(ok) // 2
    return round(ok[m] if len(ok) % 2 else (ok[m - 1] + ok[m]) / 2, 2)


def exit_cap(facts: dict, history_days: int | None) -> tuple[float | None, str]:
    """The highest exit PE the rulings allow, and why: under RECENT_LISTING_DAYS of trading, the lower of the IPO PE
    and the listed-peer median; otherwise the company's own PE-band median. (None, reason) when the facts lack it.
    history_days None (unknown) => the listing facts are used if given, else the band."""
    li, b = facts.get("listing"), facts.get("pe_band")
    recent = history_days is not None and history_days < RECENT_LISTING_DAYS
    if recent or (history_days is None and li):
        caps = [v for v in ((li or {}).get("ipo_pe"), peer_median(li)) if _num(v)]
        if not caps:
            return None, (f"listed under 2 years: facts.listing needs an IPO PE or at least {PEER_MIN} listed peers "
                          f"with a PE of 0-{PEER_PE_MAX:g}x")
        return min(caps), "lower of IPO PE and listed-peer median (recent listing)"
    if not b:
        return None, "facts.pe_band (the company's PE-band median) is required"
    return b["median"], f"PE-band median ({b['source']}, {b['years']} yrs)"


def target_from_facts(facts: dict) -> float | None:
    """Schema 3: target_base = exit_pe x eps_base_3y."""
    x, e = facts.get("exit_pe"), facts.get("eps_base_3y")
    return round(x * e, 2) if _num(x) and _num(e) else None


def exit_check(d: dict, history_days: int | None = None) -> list[str]:
    """Schema-3 checks that tie target_base to the exit multiple and the exit multiple to its cap."""
    f, p = d.get("facts") or {}, []
    t, want = d.get("target_base"), target_from_facts(f)
    if t is not None and f.get("exit_pe") is None:
        p.append("facts.exit_pe is required when target_base is set (target_base = exit_pe x eps_base_3y)")
    if want is not None:
        if not _num(t) or abs(t / want - 1) > TARGET_TOLERANCE:
            p.append(f"target_base {t!r} is not exit_pe x eps_base_3y = {want:,.2f}: run `verdict FILE --write`")
        cap, why = exit_cap(f, history_days)
        if cap is None:
            p.append(why)
        elif round(f["exit_pe"], 1) > round(cap, 1):
            p.append(f"exit_pe {f['exit_pe']:g}x is above the cap {cap:.1f}x ({why}): lower the base-case exit multiple")
    g, (gcap, gwhy) = implied_growth(f), growth_cap(f)
    if g is not None and gcap is not None and g > round(gcap, RETURN_DP):
        p.append(f"eps_base_3y implies {g:.1%}/yr EPS growth, above the cap {gcap:.1%} ({gwhy}): lower eps_base_3y")
    return p


def apply_verdict(d: dict) -> dict:
    """Return a copy of a schema-2/3 result with verdict, veto and computed filled from its facts (schema 3: and
    target_base = exit_pe x eps_base_3y)."""
    out = dict(d)
    if d.get("schema") == 3 and target_from_facts(d.get("facts") or {}) is not None:
        out["target_base"] = target_from_facts(d["facts"])
    out.update(compute_verdict(out.get("facts") or {}, out.get("target_base"), out.get("track"), as_of_year(out)))
    return out


def validate(d: object, *, history_days: int | None, filename: str | None = None, repo: Path = REPO) -> list[str]:
    """Return every problem that makes one result invalid (empty list = valid). Never raises on bad data.
    history_days: days of trading history of the symbol (trading_days(); None when the price store has none). It is
    required so that every caller judges the recent-listing exit cap the same way. Wording drift is not a problem
    here: see stale()."""
    if not isinstance(d, dict):
        return ["result is not a JSON object"]
    p: list[str] = []
    v2 = "schema" in d
    if v2 and d["schema"] not in SCHEMAS:
        return [f"schema must be 2 or 3 (or absent for a legacy result), got {d['schema']!r}"]
    required = FIELDS + ((V3_FIELDS if d["schema"] == 3 else V2_FIELDS) if v2 else ())
    missing = [k for k in required if k not in d]
    if missing:
        p.append(f"missing fields: {', '.join(missing)}")
    extra = [k for k in d if k not in required + OPTIONAL]
    if extra:
        p.append(f"unknown fields: {', '.join(extra)}")

    sym = d.get("symbol")
    if not isinstance(sym, str) or not sym:
        p.append("symbol must be a non-empty string")
    elif filename and Path(filename).stem != sym:
        p.append(f"symbol {sym!r} does not match file name {Path(filename).name!r}")

    verdict = d.get("verdict")
    if verdict not in VERDICTS:
        p.append(f"verdict must be one of {VERDICTS}, got {verdict!r}")

    veto = d.get("veto")
    if veto is not None:
        if not isinstance(veto, dict) or set(veto) != {"rule", "detail", "status"}:
            p.append("veto must be null or {rule, detail, status}")
        elif veto["status"] not in VETO_STATUS:
            p.append(f"veto.status must be one of {VETO_STATUS}, got {veto['status']!r}")
        elif not (isinstance(veto["rule"], str) and veto["rule"].strip()):
            p.append("veto.rule must name the checklist rule")
        elif veto["status"] == "fired" and verdict != "FAIL":
            p.append(f"a fired veto requires verdict FAIL, got {verdict!r}")
        elif veto["status"] == "contested" and verdict == "PASS":
            p.append("a contested veto cannot PASS (use GREY until the call is made)")

    stars = d.get("stars")
    if not isinstance(stars, dict) or set(stars) != set(STAR_KEYS):
        p.append(f"stars must have exactly {STAR_KEYS}")
    else:
        bad = [k for k, v in stars.items() if not (isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= 5)]
        if bad:
            p.append(f"stars must be whole numbers 1-5: {', '.join(bad)}")

    for val, basis, allowed in (("pe_ttm", "pe_basis", PE_BASIS), ("entry_price", "entry_basis", ENTRY_BASIS)):
        v, b = d.get(val), d.get(basis)
        if v is None:
            if b is not None:
                p.append(f"{basis} must be null when {val} is null")
        elif not _num(v):
            p.append(f"{val} must be a positive number or null, got {v!r}")
        elif b not in allowed:
            p.append(f"{basis} must be one of {allowed}, got {b!r}")
    for k in ("pe_note", "entry_note", "one_line"):
        if k in d and not isinstance(d[k], str):
            p.append(f"{k} must be a string")
    if verdict == "PASS" and d.get("entry_price") is None:
        p.append("a PASS needs an entry_price")
    tv = [d.get(k) for k in TARGETS]
    if all(v is None for v in tv):
        if verdict == "PASS":
            p.append("a PASS needs targets (target_bear, target_base, target_bull)")
    elif not all(_num(v) for v in tv):
        p.append("targets must be all positive numbers or all null")
    elif not tv[0] <= tv[1] <= tv[2]:
        p.append(f"targets must satisfy bear <= base <= bull, got {tv}")

    rep = d.get("report")
    if not isinstance(rep, str) or not rep.startswith("reports/") or not rep.endswith(".md"):
        p.append("report must be a path like reports/{Folder}/{Folder}-checklist-YYYYMMDD.md")
    elif not (repo / rep).is_file():
        p.append(f"report file not found: {rep}")

    di = d.get("data_issues")
    if not isinstance(di, list) or not all(isinstance(x, str) and x.strip() for x in di):
        p.append("data_issues must be a list of non-empty strings ([] when none)")

    if "run" in d:
        r = d["run"]
        if not (isinstance(r, dict) and set(r) == {"batch", "launched_at", "pack"} and isinstance(r["batch"], str)
                and all(r[k] is None or isinstance(r[k], str) for k in ("launched_at", "pack"))):
            p.append("run must be {batch, launched_at, pack} (stamped by `stage2.py close`)")
    if "audit" in d:
        a = d["audit"]
        if not isinstance(a, dict) or set(a) != {"date", "source", "outcome"}:
            p.append("audit must be {date, source, outcome}")
        else:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(a["date"])):
                p.append("audit.date must be YYYY-MM-DD")
            if a["outcome"] not in AUDIT_OUTCOME:
                p.append(f"audit.outcome must be one of {AUDIT_OUTCOME}")

    if v2 and d["schema"] == 3 and d.get("track") not in TRACKS:
        p.append(f"track must be one of {TRACKS} (the batch's screen track), got {d.get('track')!r}")
    if v2 and isinstance(d.get("facts"), dict) and d["facts"].get("financial_type") and d.get("track") != "financial":
        p.append("facts.financial_type is for the financial track only")
    if v2 and "facts" in d:
        fp = _facts_problems(d["facts"], d["schema"])
        if not fp and d["schema"] == 3:
            fp = exit_check(d, history_days)
        p += fp
        if not fp:
            want = compute_verdict(d["facts"], d.get("target_base"), d.get("track"), as_of_year(d))
            fix = "run `python3 tools/checklist_result.py verdict FILE --write`"
            if d.get("verdict") != want["verdict"]:
                p.append(f"verdict does not match the facts (computed: {want['verdict']}); {fix}")
            if _veto_key(d.get("veto")) != _veto_key(want["veto"]):
                p.append(f"veto does not match the facts (computed: {json.dumps(want['veto'], ensure_ascii=False)}); {fix}")
            c = d.get("computed") if isinstance(d.get("computed"), dict) else {}
            if any(c.get(k) != want["computed"][k] for k in ("base_return", "flat_return", "ceiling")):
                p.append(f"computed does not match the facts (computed: {json.dumps(want['computed'], ensure_ascii=False)}); {fix}")
            if not p and isinstance(rep, str) and (repo / rep).is_file():
                _, missing = render_report((repo / rep).read_text(encoding="utf-8"), d)
                if missing:
                    p.append(f"report lacks generated blocks: {', '.join(missing)} (add <!-- render:NAME --><!-- /render -->)")
    return p


def _veto_key(v) -> tuple | None:
    return (v.get("rule"), v.get("status")) if isinstance(v, dict) else v


def stale(d: dict, repo: Path = REPO) -> list[str]:
    """Wording drift in a valid schema-2/3 result: stored reasons or veto detail, or the report's generated blocks,
    differ from a fresh computation and render. Not a reason to reject the result; `recompute --write` fixes it."""
    if d.get("schema") not in SCHEMAS:
        return []
    out = []
    want = compute_verdict(d.get("facts") or {}, d.get("target_base"), d.get("track"), as_of_year(d))
    if (d.get("computed") or {}).get("reasons") != want["computed"]["reasons"] or d.get("veto") != want["veto"]:
        out.append("reasons / veto wording out of date")
    rp = repo / d.get("report", "")
    if rp.is_file():
        text = rp.read_text(encoding="utf-8")
        if render_report(text, dict(d, **want))[0] != text:
            out.append("report's generated blocks out of date")
    return out


EXAMPLE = apply_verdict(dict(   # a standard-track company (lenders and insurers: track financial, receivables null)
    symbol="METROBRAND", schema=3, track="standard", verdict=None, veto=None, computed=None,
    stars=dict(competence=4, business=4, moat=3, management=4, safety=2),
    pe_ttm=55.4, pe_basis="reported", pe_note="TTM EPS ₹15.21 (Screener, to Q2 FY27); 3rd pct of FY22-26 own band",
    entry_price=760, entry_basis="price-only",
    entry_note="price for 12%/yr in the base case (12% EPS growth, 50x exit), est.",
    target_bear=616, target_base=None, target_bull=1583,
    one_line="(illustrative schema-3 example) debt-free, 22%-ROE footwear retailer at 55x TTM; profit growth ~5%/yr.",
    report="reports/Metro-Brands/Metro-Brands-checklist-20261222.md",
    data_issues=["consolidated auditor's report not read"],
    facts=dict(price=842.7, dividend_yield=0.0072, eps_reported=15.21, eps_base_3y=21.37, price_note="",
               encumbrance=dict(pct_promoter=0.0, secures="no_loan", detail="0.0% pledged or encumbered, Sep-26 SHP",
                                rising_quarters=0),
               receivables=dict(ocf_pat_5y=1.34, recv_growth_fy=0.06, rev_growth_fy=0.06, recv_growth_h1=None,
                                rev_growth_h1=None,
                                detail="debtor days 13 (FY25) and 13 (FY26) on sales +6.0% (est. from Screener); "
                                       "FY22-26 OCF ₹2,363 Cr vs PAT ₹1,764 Cr"),
               auditor=dict(finding="clean", detail="FY26 standalone opinion unmodified"),
               other_vetoes=[], downgrade=None,
               exit_pe=50.0, pe_band=dict(median=81.7, source="sheet-4y", years=4), listing=None,
               eps_history=[dict(period=f"FY{y}", eps=e) for y, e in
                            zip(range(21, 27), (6.02, 7.79, 9.50, 11.03, 13.10, 15.09))])))   # illustrative, smoothed


def audit(d: dict, source: str, when: str) -> dict:
    """Record an independent audit on a schema-2 result whose facts the auditor has corrected: the verdict is
    recomputed and the outcome follows from old vs new verdict."""
    old = d.get("verdict")
    out = apply_verdict(d)
    new = out["verdict"]
    outcome = "confirmed" if old == new or old not in ORDER else ("downgraded" if ORDER[new] < ORDER[old] else "upgraded")
    out["audit"] = dict(date=when, source=source, outcome=outcome)
    return out


class Loaded(NamedTuple):
    results: dict[str, dict]                  # valid results by symbol (stale ones included)
    rejects: list[tuple[str, list[str]]]      # (file name, problems): invalid, left out of results
    stale: list[tuple[str, list[str]]]        # (file name, wording drift): valid, fix with `recompute --write`

    def summary(self) -> str | None:
        """One line for callers to print, or None when nothing was rejected or stale."""
        if not (self.rejects or self.stale):
            return None
        rj = "; ".join(f"{Path(n).stem} ({p[0]})" for n, p in self.rejects)
        return (f"{len(self.rejects)} result(s) rejected" + (f": {rj}" if rj else "")
                + (f"; {len(self.stale)} stale (run `python3 tools/checklist_result.py recompute --write`)" if self.stale else ""))


def load_dir(folder: Path, repo: Path = REPO, history: dict[str, int] | None = None) -> Loaded:
    """Load every *.json result in a folder. history: trading days by symbol (default: read from the price store)."""
    files = sorted(Path(folder).glob("*.json"))
    history = trading_days([f.stem for f in files]) if history is None else history
    out = Loaded({}, [], [])
    for f in files:
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            out.rejects.append((f.name, [f"not valid JSON: {e}"]))
            continue
        problems = validate(d, history_days=history.get(f.stem), filename=f.name, repo=repo)
        if problems:
            out.rejects.append((f.name, problems))
            continue
        out.results[d["symbol"]] = d
        if s := stale(d, repo):
            out.stale.append((f.name, s))
    return out


def trading_days(symbols: list[str]) -> dict[str, int]:
    """Days of trading history in the NSE price store, read once for all symbols (missing ones are left out). A renamed
    company's history starts at its earliest symbol in SYMBOL_ALIASES (23 Dec 2026)."""
    try:
        sys.path.insert(0, str(REPO / "tools"))
        import india_prices
        old = [a for s in symbols for a in SYMBOL_ALIASES.get(s, ())]
        prices = india_prices.load_prices(list(symbols) + old)
    except Exception:
        return {}
    out = {}
    for s in symbols:
        px = prices.get(s)
        if px is None or px.empty:
            continue
        olds = [prices.get(a) for a in SYMBOL_ALIASES.get(s, ())]
        first = min([px["date"].iloc[0]] + [o["date"].iloc[0] for o in olds if o is not None and not o.empty])
        out[s] = int((px["date"].iloc[-1] - first).days)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("example", help="print a valid, filled-in result")
    v = sub.add_parser("validate", help="validate result files")
    v.add_argument("files", nargs="+")
    vd = sub.add_parser("verdict", help="compute verdict, veto and computed from a schema-2 result's facts")
    vd.add_argument("file")
    vd.add_argument("--write", action="store_true", help="store them in the file")
    rn = sub.add_parser("render", help="refresh the report's generated blocks from a schema-2 result")
    rn.add_argument("file")
    rc = sub.add_parser("recompute", help="re-apply the rules and re-render every schema-2/3 result (dry run by default)")
    rc.add_argument("--dir", default=str(REPO / "local" / "stage2_results"))
    rc.add_argument("--write", action="store_true", help="store the results and re-render their reports")
    au = sub.add_parser("audit", help="recompute after an audit corrected the facts; record the audit")
    au.add_argument("file")
    au.add_argument("--source", required=True)
    au.add_argument("--date", default=None, help="YYYY-MM-DD (default today)")
    a = ap.parse_args(argv)
    if a.cmd == "example":
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=2))
        return 0
    if a.cmd == "recompute":
        return recompute(Path(a.dir), write=a.write)
    if a.cmd == "render":
        f = Path(a.file)
        d = json.loads(f.read_text(encoding="utf-8"))
        rp = REPO / d.get("report", "")
        if d.get("schema") not in SCHEMAS or not rp.is_file():
            print(f"{f.name}: needs a schema-2 result whose report exists")
            return 1
        new, missing = render_report(rp.read_text(encoding="utf-8"), d)
        rp.write_text(new, encoding="utf-8")
        print(f"rendered {', '.join(b for b in RENDER_BLOCKS if b not in missing) or 'no'} block(s) in {d['report']}"
              + (f"; MISSING markers: {', '.join(missing)}" if missing else ""))
        return 1 if missing else 0
    if a.cmd in ("verdict", "audit"):
        f = Path(a.file)
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("schema") not in SCHEMAS:
            print(f"{f.name}: not a schema-2/3 result (no facts to compute from)")
            return 1
        fp = _facts_problems(d.get("facts"), d["schema"])
        if fp:
            print(f"{f.name}: fix the facts first:\n  - " + "\n  - ".join(fp))
            return 1
        if a.cmd == "audit":
            from datetime import date
            out = audit(d, a.source, a.date or date.today().isoformat())
        else:
            out = apply_verdict(d)
        c = out["computed"]
        pct = lambda x: "n/a" if x is None else f"{x:.1%}"  # noqa: E731
        print(f"{d.get('symbol')}: {out['verdict']}  (base-case {pct(c['base_return'])}/yr, "
              f"flat-multiple {pct(c['flat_return'])}/yr, price ceiling {c['ceiling']})")
        for r in c["reasons"]:
            print(f"  - {r}")
        if out["veto"]:
            print(f"  veto: {out['veto']['status']}: {out['veto']['rule']} ({out['veto']['detail']})")
        if a.cmd == "audit":
            print(f"  audit: {out['audit']['outcome']}")
        if a.cmd == "audit":
            archive(f)
        if a.write or a.cmd == "audit":
            f.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"wrote {f}")
        return 0
    bad = 0
    days = trading_days([Path(n).stem for n in a.files])
    for name in a.files:
        f = Path(name)
        try:
            problems = validate(json.loads(f.read_text(encoding="utf-8")), filename=f.name,
                                history_days=days.get(f.stem))
        except (OSError, json.JSONDecodeError) as e:
            problems = [str(e)]
        if problems:
            bad += 1
            print(f"INVALID {f.name}:")
            for x in problems:
                print(f"  - {x}")
        else:
            drift = stale(json.loads(f.read_text(encoding="utf-8")))
            print(f"ok {f.name}" + (f" (stale: {'; '.join(drift)}: run `render FILE` or `recompute --write`)" if drift else ""))
    return 1 if bad else 0


def archive(f: Path) -> Path | None:
    """Keep the current version of a result file before it is replaced: copy it to {folder}/history/, named by the
    file's modification time. Returns the copy (None when there is no file). Results are never lost to a re-run,
    recompute or audit."""
    f = Path(f)
    if not f.exists():
        return None
    from datetime import datetime
    dest = f.parent / HISTORY / f"{f.stem}-{datetime.fromtimestamp(f.stat().st_mtime):%Y%m%dT%H%M%S}.json"
    dest.parent.mkdir(exist_ok=True)
    if not dest.exists():
        dest.write_bytes(f.read_bytes())
    return dest


def recompute(folder: Path, write: bool = False, repo: Path = REPO) -> int:
    """After a ruling or wording change: re-apply the rules to every schema-2/3 result in a folder and re-render its
    report. Prints verdict changes apart from wording-only changes; writes only with write=True. Schema 1 is skipped;
    results whose facts are malformed are listed and left alone."""
    changed, wording, same, broken = [], [], 0, []
    for f in sorted(Path(folder).glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("schema") not in SCHEMAS:
            continue
        fp = _facts_problems(d.get("facts"), d["schema"])
        if fp:
            broken.append(f"{f.stem}: {fp[0]}")
            continue
        out = apply_verdict(d)
        rp = repo / d.get("report", "")
        text = rp.read_text(encoding="utf-8") if rp.is_file() else None
        new_text = render_report(text, out)[0] if text is not None else None
        if out["verdict"] != d.get("verdict") or out.get("target_base") != d.get("target_base"):
            changed.append(f"{f.stem}: {d.get('verdict')} -> {out['verdict']}"
                           + (f" (target_base {d.get('target_base')} -> {out['target_base']})"
                              if out.get("target_base") != d.get("target_base") else ""))
        elif out != d or new_text != text:
            wording.append(f.stem)
        else:
            same += 1
            continue
        if write:
            archive(f)
            f.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            if new_text is not None:
                rp.write_text(new_text, encoding="utf-8")
    print(f"verdict or target changes ({len(changed)}):" + "".join(f"\n  {x}" for x in changed))
    print(f"wording only ({len(wording)}): {' '.join(wording) or 'none'}")
    print(f"unchanged: {same}" + (f"; malformed facts, left alone ({len(broken)}):" + "".join(f"\n  {x}" for x in broken) if broken else ""))
    print("written" if write else "dry run: add --write to store")
    return 0


if __name__ == "__main__":
    sys.exit(main())
