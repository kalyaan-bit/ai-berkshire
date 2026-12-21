#!/usr/bin/env python3
"""Known traps: the one register of India special cases (industries and companies) that the numbers screen and the
Stage-2 prompts treat differently. Add a trap here once, with the date of the ruling; nothing else lists them.

    import india_traps as T
    T.is_financial("Credit Services")          # screen track
    T.CAPTIVE_LENDERS, T.MERGERS               # screen adjustments
    T.traps_for("BAJAJ-AUTO", "Auto Manufacturers")   # "Known traps" lines for a Stage-2 prompt
"""
from __future__ import annotations

from dataclasses import dataclass, field

# Screen track "financial": only ROE, net margin and dilution rules apply. Holding companies, brokers, wealth managers
# and AMCs: client money, margin funding and investment books swing operating cash flow (added 20 Dec 2026).
FINANCIAL_INDUSTRIES = ("Banks", "Credit Services", "Mortgage Finance", "Insurance",
                        "Financial Conglomerates", "Capital Markets", "Asset Management")

# Industrial companies that consolidate a large captive lender: consolidated FCF and OCF/NI are dominated by loan
# growth, so the screen turns those failures into "manual review: check standalone cash flow".
CAPTIVE_LENDERS = {"BAJAJ-AUTO": "Bajaj Auto Credit", "M&M": "Mahindra Finance", "TVSMOTOR": "TVS Credit"}

# Mergers inside the screen window: R7 allows that dilution (verify before relying on the exemption).
MERGERS = {"HDFCBANK": "HDFC Ltd merger, Jul 2023", "COHANCE": "Suven-Cohance merger, 2025"}


@dataclass(frozen=True)
class Trap:
    name: str
    text: str
    symbols: frozenset = field(default_factory=frozenset)
    industries: tuple = ()          # Yahoo industry prefixes
    added: str = ""


TRAPS = (
    Trap("captive lender", "Consolidates a captive lender: judge cash conversion on STANDALONE cash flow; "
         "consolidated OCF is loan growth.", frozenset(CAPTIVE_LENDERS)),
    Trap("holding company", "Holding company: value on sum-of-the-parts with a holdco discount; financial track.",
         frozenset({"BAJAJFINSV", "CHOLAHLDNG", "TATAINVEST"}), ("Financial Conglomerates",)),
    Trap("broker / AMC / exchange", "Broker / AMC / exchange: client money and margin funding swing operating cash "
         "flow; use earnings quality, AUM / volumes and payout instead of OCF/NI.",
         frozenset({"IIFL", "BSE", "MCX", "CDSL"}), ("Capital Markets", "Asset Management"),
         added="exchanges by symbol, rating agencies excluded: 22 Dec 2026"),
    Trap("bank / lender", "Lender: apply the bank metrics in skills/financial-data.md (GNPA/NNPA, credit cost, CRAR, "
         "ROA, P/B); FCF and gross margin are meaningless.", industries=("Banks", "Credit Services", "Mortgage Finance")),
    Trap("insurer", "Insurer: value on embedded value (P/EV) and VNB margin, not PE alone; use the P/EV route for the "
         "entry price.", industries=("Insurance",)),
    Trap("commodity / PSU", "Cyclical / possibly state-owned: use mid-cycle earnings, not the latest year; note "
         "government ownership and capital-allocation risk.", frozenset({"GESHIP", "WELCORP"}),
         ("Steel", "Aluminum", "Thermal Coal", "Coking Coal", "Oil & Gas", "Utilities", "Marine Shipping",
          "Other Industrial Metals", "Copper", "Gold", "Silver")),
    Trap("merger dilution", "Share count rose through a merger: dilution from that merger is allowed by R7, but check "
         "the deal terms.", frozenset(MERGERS)),
    Trap("demerger one-offs", "Demerger in 2025-26: reported profits include one-offs and the stage-1 PE is "
         "meaningless. Rebuild from clean, continuing-business numbers or mark the gate Grey.",
         frozenset({"TMPV", "VEDL"}), added="21 Dec 2026"),
)

GENERAL = (
    "Bonus / split history: check it before trusting a PE band or multi-year CAGR; the numbers sheet is adjusted, but Screener's per-share history may not be.",
    "Promoter encumbrance: record pledges AND non-disposal undertakings in facts.encumbrance with what they secure "
    "(promoter_borrowing | company_funding | no_loan); the verdict command applies the >25% rulings (21 Dec 2026).",
)


def is_financial(industry: str | None) -> bool:
    """Screen track 'financial' for a Yahoo industry."""
    return any(k in (industry or "") for k in FINANCIAL_INDUSTRIES)


def traps_for(symbol: str, industry: str | None) -> list[str]:
    """'Known traps' lines for one company's Stage-2 prompt: its company and industry traps, then the general ones."""
    ind = industry or ""
    hits = [t.text for t in TRAPS if symbol in t.symbols or any(ind.startswith(i) for i in t.industries)]
    return hits + list(GENERAL)


def symbols() -> set[str]:
    """Every company the register names (for the universe check)."""
    return set(CAPTIVE_LENDERS) | set(MERGERS) | {s for t in TRAPS for s in t.symbols}
