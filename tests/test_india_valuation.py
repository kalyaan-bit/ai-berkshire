"""Company valuation (tools/india_valuation.py) on synthetic prices and fundamentals only.
    python3 -m unittest discover -s tests -p "test_india_valuation.py"
"""
from __future__ import annotations

import sys
import unittest
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import india_valuation as V  # noqa: E402


def prices(start="2021-01-01", end="2026-12-21", close=100.0, split_on=None, ratio=0.5):
    """Business-day prices at a flat raw close; a split on `split_on` multiplies the share count by 1/ratio:
    raw close drops by `ratio` from that day and earlier adjusted closes are scaled by `ratio`."""
    d = pd.bdate_range(start, end)
    raw = pd.Series(close, index=d)
    adj = raw.copy()
    if split_on:
        raw[d >= pd.Timestamp(split_on)] = close * ratio
        adj[:] = close * ratio
    return pd.DataFrame({"date": d, "close": raw.values, "adj_close": adj.values})


@dataclass
class Co:
    annual: pd.DataFrame
    info: dict


def company(ends, ni, shares, info_shares=None):
    a = pd.DataFrame({"net_income": ni, "shares": shares}, index=pd.DatetimeIndex(ends))
    return Co(a, {"sharesOutstanding": info_shares} if info_shares else {})


class TestBand(unittest.TestCase):
    def test_daily_band_prices_the_twelve_months_after_each_period_end(self):
        b = V.pe_band(prices(), {pd.Timestamp("2024-03-31"): 5.0, pd.Timestamp("2025-03-31"): 4.0})
        y24, y25 = b.years
        self.assertEqual((y24.median, y25.median), (20.0, 25.0))
        self.assertEqual(y24.first, pd.Timestamp("2024-04-01"))
        self.assertFalse(y24.partial)
        self.assertEqual(b.percentile(21.0), len([1 for p in b.daily if p < 21]) / len(b.daily))

    def test_latest_year_is_partial_and_losses_are_left_out(self):
        b = V.pe_band(prices(), {pd.Timestamp("2026-03-31"): 5.0, pd.Timestamp("2025-03-31"): -1.0})
        loss, cur = b.years
        self.assertIn("loss", loss.note)
        self.assertTrue(cur.partial)
        self.assertEqual(b.median, 20.0)

    def test_june_year_and_short_period(self):
        # PGHH shape: June years, then a 9-month period to March 2025 (left out), then a March year
        ends = ["2022-06-30", "2023-06-30", "2024-06-30", "2025-03-31", "2026-03-31"]
        b = V.pe_band(prices(), {pd.Timestamp(e): 5.0 for e in ends})
        notes = {y.period_end.strftime("%Y-%m"): y.note for y in b.years}
        self.assertIn("short period", notes["2025-03"])
        self.assertEqual(notes["2023-06"], "")
        self.assertEqual(b.years[1].first, pd.Timestamp("2023-07-03"))   # priced from July, not April

    def test_empty_band(self):
        b = V.pe_band(prices(), {})
        self.assertIsNone(b.median)
        self.assertIsNone(b.percentile(10.0))


class TestShares(unittest.TestCase):
    def test_yahoo_current_count_first(self):
        c = company(["2026-03-31"], [100.0], [10.0], info_shares=20.0)
        self.assertEqual(V.current_shares(c.info, c.annual, prices()), (20.0, "Yahoo current"))

    def test_fallback_is_split_corrected(self):
        # balance sheet Mar 2026 shows 10 shares; a 1:2 split in Jun 2026 doubles them
        c = company(["2026-03-31"], [100.0], [10.0])
        n, src = V.current_shares(c.info, c.annual, prices(split_on="2026-06-15"))
        self.assertEqual(n, 20.0)
        self.assertIn("split/bonus-corrected", src)

    def test_share_growth_undoes_a_bonus(self):
        # Yahoo did not restate: 10 -> 20 shares across a 1:1 bonus is no dilution
        sh = pd.Series([10.0, 20.0], index=pd.DatetimeIndex(["2024-03-31", "2026-03-31"]))
        g, f = V.share_growth(sh, prices(split_on="2025-01-15"))
        self.assertEqual((round(g, 6), f), (0.0, 0.5))

    def test_share_growth_ignores_unexplained_change(self):
        sh = pd.Series([10.0, 12.0], index=pd.DatetimeIndex(["2024-03-31", "2026-03-31"]))
        g, f = V.share_growth(sh, prices())
        self.assertEqual((round(g, 6), f), (0.2, None))


class TestValuation(unittest.TestCase):
    def test_eps_on_todays_share_basis_and_market_cap(self):
        # 10 shares at Mar 2026, a 1:2 split later: EPS halves, the band stays on the adjusted basis
        c = company(["2025-03-31", "2026-03-31"], [100.0, 100.0], [10.0, 10.0])
        v = V.valuation(prices(split_on="2026-06-15"), c)
        self.assertEqual((v.shares, v.latest_eps, v.mcap, v.pe), (20.0, 5.0, 1000.0, 10.0))
        self.assertEqual(v.band.median, 10.0)             # adjusted close 50 / EPS 5

    def test_missing_inputs(self):
        self.assertIsNone(V.valuation(prices(), None).pe)
        self.assertIsNone(V.valuation(None, company(["2026-03-31"], [1.0], [1.0], 1.0)).band.median)


if __name__ == "__main__":
    unittest.main()
