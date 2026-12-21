#!/usr/bin/env python3
"""Company valuation: one company's share count, EPS, market cap and PE band, from its price history
(india_prices) and company fundamentals (india_fundamentals). No file or network access: callers pass the data in.

    import india_prices, india_fundamentals, india_valuation as V
    px = india_prices.load_prices(["TITAN"])["TITAN"]
    v = V.valuation(px, india_fundamentals.company("TITAN"))
    v.shares, v.shares_source, v.eps, v.latest_eps, v.mcap, v.band.median, v.band.percentile(v.pe)

The PE band (user decision 22 Dec 2026) is the daily trailing band: every adjusted close in the 12 months after a
period end, divided by that period's EPS. Its median is "the company's own PE-band median" wherever a rule names it
(price gate, numbers sheet, `india_data.py pe-band`). EPS must be on today's share basis, which is what dividing a
period's net income by today's share count gives, because adjusted prices are on today's basis too.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

SHORT_PERIOD_DAYS = 300          # a period ending under ~10 months after the previous one is a short (changed) year
STANDARD_RATIOS = (1, 1 / 2, 1 / 3, 1 / 4, 1 / 5, 1 / 6, 1 / 8, 1 / 10, 1 / 20, 2 / 3, 2 / 5, 3 / 5)


# ---------------------------------------------------------------- share count

def adjustment_ratio(px: pd.DataFrame, when) -> float:
    """Adjusted / raw close on the last session on or before `when`: the product of every later split, bonus or
    demerger factor (1.0 when no later action, or when `when` precedes the history)."""
    h = px[px["date"] <= pd.Timestamp(when)]
    if h.empty:
        return 1.0
    return float(h["adj_close"].iloc[-1] / h["close"].iloc[-1])


def split_bonus_factor(px: pd.DataFrame, start, end) -> float | None:
    """Split/bonus factor between two dates, as old shares per new share (0.5 = the count doubled), or None when the
    store's factor is not a standard split/bonus ratio (e.g. a demerger) or is 1."""
    f = adjustment_ratio(px, start) / adjustment_ratio(px, end)
    if abs(f - 1) < 0.01:
        return None
    return round(f, 4) if any(abs(f / x - 1) < 0.01 for x in STANDARD_RATIOS) else None


def share_growth(shares: pd.Series, px: pd.DataFrame | None) -> tuple[float, float | None]:
    """Growth of the share count from the first to the last balance sheet, with later splits/bonuses undone when the
    store explains the change (Yahoo sometimes restates old counts for a later bonus, sometimes not).
    Returns (growth, factor applied or None)."""
    sh = shares.dropna()
    g = sh.iloc[-1] / sh.iloc[0]
    if px is not None:
        f = split_bonus_factor(px, sh.index[0], sh.index[-1])
        if f is not None and abs(np.log(g * f)) < abs(np.log(g)):
            return g * f - 1, f
    return g - 1, None


def current_shares(info: dict, annual: pd.DataFrame, px: pd.DataFrame | None) -> tuple[float | None, str]:
    """Today's share count and where it came from: Yahoo's current count, else the latest balance-sheet count
    corrected for any split/bonus since that date."""
    if info.get("sharesOutstanding"):
        return float(info["sharesOutstanding"]), "Yahoo current"
    sh = annual["shares"].dropna() if "shares" in annual else pd.Series(dtype=float)
    if sh.empty:
        return None, "none"
    n, d = float(sh.iloc[-1]), sh.index[-1]
    if px is not None and not px.empty:
        f = split_bonus_factor(px, d, px["date"].iloc[-1])
        if f is not None:
            return n / f, f"balance sheet {d:%b %Y}, split/bonus-corrected x{1 / f:g}"
    return n, f"balance sheet {d:%b %Y}"


# ---------------------------------------------------------------- PE band

@dataclass
class BandYear:
    period_end: pd.Timestamp
    eps: float
    first: pd.Timestamp | None = None     # first and last session priced
    last: pd.Timestamp | None = None
    lo: float | None = None
    median: float | None = None
    hi: float | None = None
    partial: bool = False                 # fewer than ~12 months of prices
    note: str = ""                        # why the year is not in the band, if it is not


@dataclass
class Band:
    years: list[BandYear]
    daily: pd.Series = field(default_factory=lambda: pd.Series(dtype=float))

    @property
    def median(self) -> float | None:
        return None if self.daily.empty else float(self.daily.median())

    def quantiles(self) -> dict[float, float]:
        if self.daily.empty:
            return {}
        q = self.daily.quantile([0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0])
        return {float(k): float(v) for k, v in q.items()}

    def percentile(self, pe: float | None) -> float | None:
        if pe is None or self.daily.empty:
            return None
        return float((self.daily < pe).mean())


def short_periods(period_ends: list[pd.Timestamp]) -> set[pd.Timestamp]:
    """Period ends that come under SHORT_PERIOD_DAYS after the previous one (a changed fiscal year)."""
    p = sorted(pd.Timestamp(x) for x in period_ends)
    return {b for a, b in zip(p, p[1:]) if (b - a).days < SHORT_PERIOD_DAYS}


def pe_band(px: pd.DataFrame, eps: dict) -> Band:
    """Daily trailing PE band: for each period end -> EPS (today's share basis), adjusted closes in the 12 months
    after the period end divided by that EPS. Loss years and short periods are listed but left out of the band."""
    short = short_periods(list(eps))
    years, parts = [], []
    for d, e in sorted((pd.Timestamp(k), v) for k, v in eps.items()):
        y = BandYear(d, float(e) if e is not None else float("nan"))
        if d in short:
            y.note = "short period (fiscal-year change): left out"
        elif e is None or not e > 0:
            y.note = "loss or no EPS: left out"
        else:
            w = px[(px["date"] > d) & (px["date"] <= d + pd.DateOffset(years=1))]
            if w.empty:
                y.note = "no prices after this period end"
            else:
                pe = w["adj_close"] / e
                parts.append(pe)
                y.first, y.last = w["date"].iloc[0], w["date"].iloc[-1]
                y.lo, y.median, y.hi = float(pe.min()), float(pe.median()), float(pe.max())
                y.partial = (y.first - d).days > 10 or (d + pd.DateOffset(years=1) - y.last).days > 10
        years.append(y)
    return Band(years, pd.concat(parts, ignore_index=True) if parts else pd.Series(dtype=float))


# ---------------------------------------------------------------- one company

@dataclass
class Valuation:
    close: float | None
    shares: float | None
    shares_source: str
    eps: dict                      # period end -> EPS on today's share basis (net income / today's shares)
    band: Band

    @property
    def latest_eps(self) -> float | None:
        return self.eps[max(self.eps)] if self.eps else None

    @property
    def mcap(self) -> float | None:
        return self.close * self.shares if self.close and self.shares else None

    @property
    def pe(self) -> float | None:
        e = self.latest_eps
        return self.close / e if self.close and e and e > 0 else None


def valuation(px: pd.DataFrame | None, company) -> Valuation:
    """Share count, EPS by period end, market cap and PE band for one company (either input may be None)."""
    close = float(px["close"].iloc[-1]) if px is not None and not px.empty else None
    if company is None:
        return Valuation(close, None, "none", {}, Band([]))
    a = company.annual.dropna(subset=["net_income"])
    shares, source = current_shares(company.info, company.annual, px)
    eps = {d: float(ni / shares) for d, ni in a["net_income"].items()} if shares else {}
    band = pe_band(px, eps) if px is not None and not px.empty and eps else Band([])
    return Valuation(close, shares, source, eps, band)
