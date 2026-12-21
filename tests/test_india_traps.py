"""Known-trap register (tools/india_traps.py)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))

import india_traps as T  # noqa: E402


class TestTraps(unittest.TestCase):
    def test_company_and_industry_traps(self):
        self.assertTrue(any("captive lender" in t for t in T.traps_for("BAJAJ-AUTO", "Auto Manufacturers")))
        self.assertTrue(any("Lender:" in t for t in T.traps_for("XYZ", "Credit Services")))
        self.assertTrue(any("Demerger" in t for t in T.traps_for("VEDL", "Other Industrial Metals & Mining")))
        self.assertEqual(T.traps_for("XYZ", "Auto Parts"), list(T.GENERAL))

    def test_rating_agencies_are_not_exchanges(self):
        for s in ("CRISIL", "ICRA", "CARERATING"):
            self.assertEqual(T.traps_for(s, "Financial Data & Stock Exchanges"), list(T.GENERAL), s)
            self.assertFalse(T.is_financial("Financial Data & Stock Exchanges"))
        self.assertTrue(any("exchange" in t for t in T.traps_for("BSE", "Financial Data & Stock Exchanges")))

    def test_financial_track(self):
        self.assertTrue(T.is_financial("Banks - Regional"))
        self.assertFalse(T.is_financial(None))

    def test_every_registered_symbol_is_listed(self):
        f = REPO / "local" / "nseliquid.csv"
        if not f.exists():
            self.skipTest("local NSE universe not on this machine")
        listed = set(pd.read_csv(f)["Symbol"].astype(str))
        self.assertEqual(T.symbols() - listed, set())
