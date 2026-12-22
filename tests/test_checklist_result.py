#!/usr/bin/env python3
"""Checklist result module: tests through its interface (validate, load_dir) with synthetic results."""
import copy
import io
from contextlib import redirect_stdout
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import checklist_result as C  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        (self.repo / "reports" / "X").mkdir(parents=True)
        (self.repo / "reports" / "X" / "X-checklist-20261220.md").write_text("# X\n")
        self.good = copy.deepcopy(C.EXAMPLE_V1)
        self.good.update(symbol="XYZ", report="reports/X/X-checklist-20261220.md")

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, d, filename="XYZ.json"):
        return C.validate(d, history_days=3000, filename=filename, repo=self.repo)


class TestValidate(Base):
    def test_valid_result_has_no_problems(self):
        self.assertEqual(self.check(self.good), [])

    def test_examples_are_valid_in_the_real_repo(self):
        self.assertEqual(C.validate(C.EXAMPLE_V1, history_days=3000, filename="CANFINHOME.json"), [])
        self.assertEqual(C.validate(C.EXAMPLE, history_days=1800, filename="METROBRAND.json"), [])
        self.assertEqual((C.EXAMPLE["track"], C.EXAMPLE["verdict"]), ("standard", "GREY"))

    def test_missing_field_is_reported(self):
        d = dict(self.good)
        del d["entry_basis"]
        self.assertTrue(any("missing fields: entry_basis" in p for p in self.check(d)))

    def test_fired_veto_requires_fail(self):
        d = dict(self.good, verdict="GREY", veto={"rule": "Promoter pledge >25%", "detail": "x", "status": "fired"})
        self.assertTrue(any("fired veto requires verdict FAIL" in p for p in self.check(d)))
        d["verdict"] = "FAIL"
        self.assertEqual(self.check(d), [])

    def test_contested_veto_allows_grey_not_pass(self):
        veto = {"rule": "Promoter pledge/encumbrance >25%", "detail": "NDU", "status": "contested"}
        self.assertEqual(self.check(dict(self.good, verdict="GREY", veto=veto)), [])
        self.assertTrue(any("contested veto cannot PASS" in p for p in self.check(dict(self.good, veto=veto))))

    def test_unknown_entry_basis_rejected(self):
        self.assertTrue(any("entry_basis must be one of" in p for p in self.check(dict(self.good, entry_basis="total"))))

    def test_free_text_entry_price_rejected(self):
        # the pre-schema shape: "₹868 (est.; ...)" in one string
        self.assertTrue(any("entry_price must be a positive number" in p
                            for p in self.check(dict(self.good, entry_price="₹868 (est.)"))))

    def test_null_entry_allowed_for_non_pass_only(self):
        d = dict(self.good, verdict="FAIL", entry_price=None, entry_basis=None)
        self.assertEqual(self.check(d), [])
        self.assertTrue(any("PASS needs an entry_price" in p for p in self.check(dict(d, verdict="PASS"))))

    def test_stars_must_be_whole_1_to_5(self):
        d = dict(self.good, stars=dict(self.good["stars"], moat=3.5))
        self.assertTrue(any("stars must be whole numbers" in p for p in self.check(d)))

    def test_symbol_must_match_file_name(self):
        self.assertTrue(any("does not match file name" in p for p in self.check(self.good, filename="ABC.json")))

    def test_missing_report_file(self):
        d = dict(self.good, report="reports/Nope/Nope-checklist-20261220.md")
        self.assertTrue(any("report file not found" in p for p in self.check(d)))

    def test_data_issues_must_be_list(self):
        self.assertTrue(any("data_issues must be a list" in p for p in self.check(dict(self.good, data_issues="none"))))

    def test_bad_audit_outcome(self):
        d = dict(self.good, audit={"date": "2026-12-20", "source": "filings", "outcome": "maybe"})
        self.assertTrue(any("audit.outcome" in p for p in self.check(d)))

    def test_non_object_never_raises(self):
        self.assertEqual(C.validate([1, 2], history_days=None), ["result is not a JSON object"])


class TestTargets(Base):
    def test_targets_must_be_ordered(self):
        d = dict(self.good, target_bear=1300)
        self.assertTrue(any("bear <= base <= bull" in p for p in self.check(d)))

    def test_targets_all_or_nothing(self):
        d = dict(self.good, target_bull=None)
        self.assertTrue(any("all positive numbers or all null" in p for p in self.check(d)))

    def test_pass_needs_targets_but_fail_may_omit(self):
        none = dict(target_bear=None, target_base=None, target_bull=None)
        self.assertTrue(any("PASS needs targets" in p for p in self.check(dict(self.good, **none))))
        self.assertEqual(self.check(dict(self.good, verdict="FAIL", **none)), [])


class TestLoadDir(Base):
    def test_valid_loaded_invalid_rejected_with_reasons(self):
        folder = self.repo / "results"
        folder.mkdir()
        (folder / "XYZ.json").write_text(json.dumps(self.good))
        (folder / "BAD.json").write_text(json.dumps(dict(self.good, symbol="BAD", verdict="MAYBE")))
        (folder / "BROKEN.json").write_text("{not json")
        results, rejects, _ = C.load_dir(folder, repo=self.repo, history={})
        self.assertEqual(list(results), ["XYZ"])
        reasons = dict(rejects)
        self.assertEqual(set(reasons), {"BAD.json", "BROKEN.json"})
        self.assertTrue(any("verdict must be one of" in p for p in reasons["BAD.json"]))
        self.assertTrue(reasons["BROKEN.json"][0].startswith("not valid JSON"))


def facts(**kw):
    f = copy.deepcopy(C.EXAMPLE_FACTS)
    f.update(kw)
    return f


def V(target_base=1219, **kw):
    return C.compute_verdict(facts(**kw), target_base)


class TestVerdict(unittest.TestCase):
    """compute_verdict(facts, target_base): price = 740, yield 2%, EPS 86 -> 117 unless overridden."""

    def test_clean_pass(self):
        r = V()
        self.assertEqual((r["verdict"], r["veto"]), ("PASS", None))
        self.assertEqual((r["computed"]["base_return"], r["computed"]["flat_return"]), (0.201, 0.128))

    def test_price_ceiling_bands(self):
        # (target/price)^(1/3) - 1 + yield, price 100, yield 0
        for target, want in ((125.0, "FAIL"), (126.0, "GREY"), (140.4, "PASS"), (140.0, "GREY")):
            self.assertEqual(V(target, price=100.0, dividend_yield=0.0, eps_base_3y=130.0)["verdict"], want, target)

    def test_exactly_8_is_grey_and_12_rounded_is_pass(self):
        r = V(100 * 1.08 ** 3, price=100.0, dividend_yield=0.0)
        self.assertEqual((r["computed"]["base_return"], r["verdict"]), (0.08, "GREY"))
        r = V(100 * 1.1196 ** 3, price=100.0, dividend_yield=0.0, eps_base_3y=130.0)    # 11.96% prints as 12.0%
        self.assertEqual((r["computed"]["base_return"], r["computed"]["ceiling"]), (0.12, "PASS"))

    def test_flat_multiple_caps_pass_only(self):
        r = V(eps_base_3y=100.0)            # flat ~7.1%
        self.assertEqual(r["verdict"], "GREY")
        self.assertTrue(any("flat-multiple" in x for x in r["computed"]["reasons"]))
        # never turns a FAIL into anything else, never lifts a GREY
        self.assertEqual(V(800, eps_base_3y=200.0)["verdict"], "FAIL")

    def test_special_dividends_are_the_agents_job_but_yield_counts(self):
        self.assertEqual(V(1219, dividend_yield=0.0)["computed"]["base_return"], 0.181)

    def test_missing_price_facts_give_grey_never_fail_or_pass(self):
        r = V(price=None, price_note="recently listed")
        self.assertEqual(r["verdict"], "GREY")
        self.assertIn("recently listed", r["computed"]["reasons"][0])
        self.assertEqual(V(None)["verdict"], "GREY")
        self.assertEqual(V(eps_reported=-5.0)["verdict"], "GREY")     # loss-making: flat test n/a caps PASS

    def test_encumbrance_rulings(self):
        def enc(pct, secures):
            return V(encumbrance={"pct_promoter": pct, "secures": secures, "detail": "x"})
        self.assertEqual(enc(40.31, "promoter_borrowing")["verdict"], "FAIL")     # Affle, Sagility
        self.assertEqual(enc(40.31, "company_funding")["verdict"], "GREY")        # Aadhar NHB NDU
        self.assertEqual(enc(54.0, "no_loan")["veto"]["status"], "contested")     # lock-in / retention
        self.assertEqual(enc(25.0, "promoter_borrowing")["veto"], None)           # line is >25%

    def test_receivables_ruling(self):
        def rec(ocf, grows=True):
            return V(receivables={"outgrow_revenue": grows, "ocf_pat_5y": ocf, "detail": "x"})
        self.assertEqual(rec(1.10)["verdict"], "GREY")    # Elecon
        self.assertEqual(rec(0.81)["verdict"], "FAIL")    # AIAENG, Caplin
        self.assertEqual(rec(None)["verdict"], "GREY")    # unknown never fires
        self.assertEqual(rec(0.5, grows=False)["veto"], None)

    def test_auditor_ruling(self):
        def aud(finding):
            return V(auditor={"finding": finding, "detail": "x"})["verdict"]
        self.assertEqual([aud(x) for x in ("clean", "quarterly_only", "annual_qualified", "resignation")],
                         ["PASS", "GREY", "FAIL", "FAIL"])

    def test_other_vetoes_and_fired_beats_contested(self):
        other = [{"rule": "Related-party loans", "detail": "x", "status": "contested"}]
        self.assertEqual(V(other_vetoes=other)["verdict"], "GREY")
        r = V(other_vetoes=other, auditor={"finding": "annual_qualified", "detail": "x"})
        self.assertEqual((r["verdict"], r["veto"]["status"]), ("FAIL", "fired"))

    def test_downgrade_lowers_never_raises(self):
        self.assertEqual(V(downgrade={"to": "GREY", "reason": "weak moat"})["verdict"], "GREY")
        self.assertEqual(V(800, downgrade={"to": "GREY", "reason": "x"})["verdict"], "FAIL")

    def test_unverified_encumbrance_or_auditor_caps_pass(self):
        r = V(encumbrance=None)
        self.assertEqual(r["verdict"], "GREY")
        self.assertIn("not verified: encumbrance", r["computed"]["reasons"][-1])
        self.assertEqual(V(auditor=None)["verdict"], "GREY")
        self.assertEqual(V(800, auditor=None)["verdict"], "FAIL")      # never lifts a FAIL

    def test_flat_multiple_takes_lower_of_reported_and_underlying(self):
        # 3MINDIA shape: one-offs depress reported EPS (483.66); underlying ~657 makes the flat test fail
        r = V(42397, price=27905.0, dividend_yield=0.0057, eps_reported=483.66, eps_base_3y=847.93,
              eps_underlying=657.0)
        self.assertEqual((r["verdict"], r["computed"]["flat_return"]), ("GREY", 0.094))
        # one-offs inflating reported EPS (Kajaria shape): the reported figure is already the lower return
        r = V(eps_reported=86.0, eps_underlying=80.0)
        self.assertEqual(r["computed"]["flat_return"], 0.128)

    def test_comparatives_only_qualification_is_contested(self):
        r = V(auditor={"finding": "comparatives_only", "detail": "FY24 repeats FY23 point"})
        self.assertEqual((r["verdict"], r["veto"]["status"]), ("GREY", "contested"))

    def test_stars_have_no_effect(self):
        d = copy.deepcopy(LENDER)
        d["stars"] = dict.fromkeys(C.STAR_KEYS, 1)
        self.assertEqual(C.apply_verdict(d)["verdict"], "PASS")


# A financial-track company with no lender checks (23 Dec 2026: the financial track needs a business type).
FIN = dict(C.EXAMPLE_FACTS, financial_type="holdco")

# The schema-3 lender used by the numeric tests: price 740, yield 2%, EPS 86 -> 117, exit 11x, band 13.4x -> 1287.
LENDER = C.apply_verdict(dict(
    {k: v for k, v in C.EXAMPLE_V1.items() if k not in ("verdict", "veto", "audit")},
    schema=3, track="financial", verdict=None, veto=None, computed=None,
    facts=dict(FIN, exit_pe=11.0, pe_band=dict(median=13.4, source="screener-10y", years=10), listing=None,
               eps_history=[dict(period=f"FY{y}", eps=e) for y, e in zip(range(21, 27), (45, 52, 60, 68, 76, 84))])))

MARKERS = "".join(f"<!-- render:{b} --><!-- /render -->\n" for b in C.RENDER_BLOCKS)


class TestSchema2(Base):
    def setUp(self):
        super().setUp()
        self.v2 = copy.deepcopy(LENDER)
        self.v2.update(symbol="XYZ", report="reports/X/X-v2-checklist-20261222.md")
        self.write_report(self.v2)

    def write_report(self, d, body="# X\n\n## Verdict\n" + MARKERS + "\n## Gate 1\nprose\n"):
        text, missing = C.render_report(body, d)
        (self.repo / d["report"]).write_text(text)

    def test_example_shape_is_valid(self):
        self.assertEqual(self.check(self.v2), [])

    def test_hand_set_verdict_rejected(self):
        d = dict(self.v2, verdict="GREY")
        self.assertTrue(any("verdict does not match the facts" in p for p in self.check(d)))

    def test_stale_computed_rejected_after_facts_change(self):
        d = copy.deepcopy(self.v2)
        d["facts"]["price"] = 1100.0
        self.assertTrue(any("does not match the facts" in p for p in self.check(d)))
        d = C.apply_verdict(d)
        self.assertEqual(self.check(d), [])                                     # valid: only the report's wording lags
        self.assertIn("report's generated blocks out of date", C.stale(d, self.repo))
        self.write_report(d)
        self.assertEqual(C.stale(d, self.repo), [])

    def test_reason_wording_is_stale_not_invalid(self):
        d = copy.deepcopy(self.v2)
        d["computed"]["reasons"] = ["old wording"]
        d["veto"] = d["veto"]
        self.assertEqual(self.check(d), [])
        self.assertIn("reasons / veto wording out of date", C.stale(d, self.repo))

    def test_report_without_markers_rejected(self):
        (self.repo / self.v2["report"]).write_text("# X\nall prose\n")
        self.assertTrue(any("lacks generated blocks: verdict, price, redflags, stars" in p for p in self.check(self.v2)))

    def test_render_is_idempotent_and_keeps_prose(self):
        text = (self.repo / self.v2["report"]).read_text()
        again, missing = C.render_report(text, self.v2)
        self.assertEqual((again, missing), (text, []))
        self.assertIn("## Gate 1\nprose", text)
        self.assertIn("**Verdict: ✅ Pass**", text)
        self.assertIn("not verified", C.render_block("redflags", dict(self.v2, facts=dict(self.v2["facts"], auditor=None))))

    def test_facts_shape_checked(self):
        d = copy.deepcopy(self.v2)
        d["facts"]["dividend_yield"] = 2.0
        d["facts"]["encumbrance"] = {"pct_promoter": 40, "secures": "sponsor", "detail": ""}
        probs = self.check(d)
        self.assertTrue(any("dividend_yield must be a fraction" in p for p in probs))
        self.assertTrue(any("facts.encumbrance" in p for p in probs))

    def test_null_price_fact_needs_a_note(self):
        d = copy.deepcopy(self.v2)
        d["facts"]["eps_base_3y"] = None
        self.assertTrue(any("price_note must say why" in p for p in self.check(C.apply_verdict(d))))
        d["facts"]["price_note"] = "trough earnings"
        d = C.apply_verdict(d)
        self.write_report(d)
        self.assertEqual(self.check(d), [])

    def test_missing_facts_and_bad_schema(self):
        d = dict(self.v2)
        del d["facts"]
        self.assertTrue(any("missing fields: facts" in p for p in self.check(d)))
        self.assertTrue(self.check(dict(self.v2, schema=4))[0].startswith("schema must be 2 or 3"))

    def test_legacy_result_may_not_carry_facts_without_schema(self):
        self.assertTrue(any("unknown fields" in p for p in self.check(dict(self.good, facts={}))))

    def test_audit_outcome_derived_from_verdict_change(self):
        d = copy.deepcopy(self.v2)
        self.assertEqual(C.audit(d, "filings", "2026-12-22")["audit"]["outcome"], "confirmed")
        d["facts"]["encumbrance"] = {"pct_promoter": 30.0, "secures": "promoter_borrowing", "detail": "x"}
        a = C.audit(d, "filings", "2026-12-22")
        self.assertEqual((a["verdict"], a["audit"]["outcome"]), ("FAIL", "downgraded"))
        self.write_report(a)
        self.assertEqual(self.check(a), [])

    def test_cli_verdict_write(self):
        f = self.repo / "XYZ.json"
        f.write_text(json.dumps(dict(self.v2, verdict=None, veto=None, computed=None)))
        self.assertEqual(C.main(["verdict", str(f), "--write"]), 0)
        self.assertEqual(C.validate(json.loads(f.read_text()), history_days=3000, filename=f.name, repo=self.repo), [])



class TestSchema3(Base):
    """Schema 3: target_base = exit_pe x eps_base_3y, exit PE capped by the band (or listing facts), code vetoes."""

    def setUp(self):
        super().setUp()
        self.d = copy.deepcopy(LENDER)                      # exit 11x, band median 13.4x, EPS 117 -> 1287
        self.d.update(symbol="XYZ", report="reports/X/X-v3-checklist-20261222.md")
        TestSchema2.write_report(self, self.d)

    def p(self, d, days=3000):
        return C.validate(d, filename="XYZ.json", repo=self.repo, history_days=days)

    def redo(self, **facts):
        d = copy.deepcopy(self.d)
        d["facts"].update(facts)
        d = C.apply_verdict(d)
        TestSchema2.write_report(self, d)
        return d

    def test_example_is_schema_3_and_valid(self):
        self.assertEqual((self.d["schema"], self.d["target_base"]), (3, 1287.0))
        self.assertEqual(self.p(self.d), [])

    def test_target_must_follow_exit_pe(self):
        d = dict(self.d, target_base=1500.0)
        self.assertTrue(any("is not exit_pe x eps_base_3y" in x for x in self.p(d)))

    def test_exit_above_band_median_rejected(self):
        d = self.redo(exit_pe=14.0)
        self.assertTrue(any("above the cap 13.4x" in x for x in self.p(d)))
        self.assertEqual(self.p(self.redo(exit_pe=13.4)), [])

    def test_band_required_for_seasoned_listing(self):
        d = self.redo(pe_band=None)
        self.assertTrue(any("pe_band" in x and "required" in x for x in self.p(d)))

    def test_recent_listing_uses_ipo_and_peer_cap(self):
        li = dict(ipo_pe=10.0, peer_median_pe=12.0, peers=[dict(name="Peer A", pe=12.0)])
        d = self.redo(listing=None)
        self.assertTrue(any("facts.listing" in x for x in self.p(d, days=400)))   # band alone not enough
        d = self.redo(listing=li)
        self.assertTrue(any("above the cap 10.0x" in x for x in self.p(d, days=400)))
        self.assertEqual(self.p(self.redo(listing=li, exit_pe=10.0), days=400), [])

    def test_cash_conversion_veto_fires_in_code(self):
        f = dict(C.EXAMPLE_FACTS, receivables=dict(outgrow_revenue=False, ocf_pat_5y=0.45, detail="x"))
        r = C.compute_verdict(f, 1287.0)
        self.assertEqual((r["verdict"], r["veto"]["rule"], r["veto"]["status"]), ("FAIL", C.RULE_CASH, "fired"))
        f["receivables"]["ocf_pat_5y"] = 0.5
        self.assertNotEqual(C.compute_verdict(f, 1287.0)["verdict"], "FAIL")

    def test_rising_pledge_is_contested_below_the_line(self):
        enc = dict(pct_promoter=8.0, secures="promoter_borrowing", detail="x", rising_quarters=2)
        r = C.compute_verdict(dict(C.EXAMPLE_FACTS, encumbrance=enc), 1287.0)
        self.assertEqual((r["verdict"], r["veto"]["rule"], r["veto"]["status"]), ("GREY", C.RULE_PLEDGE_RISING, "contested"))
        enc.update(rising_quarters=1)
        self.assertEqual(C.compute_verdict(dict(C.EXAMPLE_FACTS, encumbrance=enc), 1287.0)["veto"], None)
        enc.update(rising_quarters=3, pct_promoter=30.0)                  # above 25%: the size rule fires instead
        self.assertEqual(C.compute_verdict(dict(C.EXAMPLE_FACTS, encumbrance=enc), 1287.0)["veto"]["status"], "fired")

    def test_schema_2_results_need_no_exit_facts(self):
        d = copy.deepcopy(self.d)
        d["schema"] = 2
        for k in ("exit_pe", "pe_band", "listing"):
            d["facts"].pop(k)
        self.assertTrue(any("unknown keys" in x for x in self.p(self.d | {"schema": 2})))
        self.assertFalse(any("exit" in x for x in self.p(d)))


class TestDisplay(unittest.TestCase):
    """One way to show a result (index summary, site, report blocks)."""

    def test_helpers(self):
        d = dict(C.EXAMPLE_V1, veto=dict(rule="Auditor opinion", status="contested", detail="x"))
        self.assertEqual(C.verdict_label(d), "✅ Pass 🔍 (legacy)")              # schema 1: agent-judged
        self.assertEqual(C.verdict_label(dict(d, schema=2)), "✅ Pass 🔍")
        self.assertEqual(C.pe_text(d), "9.1x normalised")
        self.assertEqual(C.entry_text(d), "₹868 · price-only")
        self.assertEqual((C.veto_text(d), C.veto_text(d, detail=True)), ("contested: Auditor opinion", "contested: Auditor opinion (x)"))
        self.assertEqual(C.targets_text(d), "₹648 / **₹1,219** / ₹1,726")
        self.assertEqual(C.moves_text(d, 1000.0), "+22% · -35%")
        self.assertEqual(C.stars_text(d), "4 4 3 3 4")

    def test_missing_values(self):
        d = dict(C.EXAMPLE_V1, pe_ttm=None, entry_price=None, target_bear=None, target_base=None, target_bull=None)
        d.pop("audit")
        self.assertEqual([C.verdict_label(d), C.pe_text(d), C.entry_text(d), C.targets_text(d), C.moves_text(d, 10.0)],
                         ["✅ Pass (legacy)", "n/a", "n/a", "n/a", "n/a"])



class TestTrack(Base):
    """Schema 3 names its screen track; on the standard track an unverified OCF/PAT caps a PASS (22 Dec 2026)."""

    def pass_facts(self, **kw):
        return dict(C.EXAMPLE_FACTS, receivables=dict(outgrow_revenue=False, ocf_pat_5y=1.2, detail="x"), **kw)

    def test_standard_track_needs_cash_conversion_for_pass(self):
        self.assertEqual(C.compute_verdict(self.pass_facts(), 1287.0, "standard")["verdict"], "PASS")
        for r in (None, dict(outgrow_revenue=False, ocf_pat_5y=None, detail="x")):
            got = C.compute_verdict(dict(C.EXAMPLE_FACTS, receivables=r), 1287.0, "standard")
            self.assertEqual(got["verdict"], "GREY")
            self.assertTrue(any("cash conversion" in x for x in got["computed"]["reasons"]))

    def test_financial_track_ignores_ocf_pat(self):
        low = dict(FIN, receivables=dict(outgrow_revenue=False, ocf_pat_5y=0.2, detail="loan growth"))
        self.assertEqual(C.compute_verdict(low, 1287.0, "financial")["verdict"], "PASS")
        self.assertEqual(C.compute_verdict(dict(FIN), 1287.0, "financial")["verdict"], "PASS")
        self.assertEqual(C.compute_verdict(low, 1287.0, "standard")["verdict"], "FAIL")

    def test_schema3_requires_track(self):
        d = copy.deepcopy(LENDER)
        del d["track"]
        self.assertTrue(any("track" in p for p in C.validate(d, history_days=3000, filename="CANFINHOME.json")))

    def test_schema2_unchanged_without_track(self):
        self.assertEqual(C.compute_verdict(dict(C.EXAMPLE_FACTS), 1287.0)["verdict"], "PASS")


class TestLoadAndRecompute(Base):
    def setUp(self):
        super().setUp()
        self.dir = self.repo / "results"
        self.dir.mkdir()
        d = copy.deepcopy(LENDER)
        d.update(symbol="XYZ", report="reports/X/X-v3-checklist-20261222.md")
        TestSchema2.write_report(self, d)
        self.d = d

    def put(self, d):
        (self.dir / "XYZ.json").write_text(json.dumps(d))

    def test_load_dir_reports_stale_and_rejects(self):
        d = copy.deepcopy(self.d)
        d["computed"]["reasons"] = ["old"]
        self.put(d)
        (self.dir / "BAD.json").write_text("{")
        got = C.load_dir(self.dir, repo=self.repo, history={})
        self.assertEqual((list(got.results), len(got.rejects), len(got.stale)), (["XYZ"], 1, 1))
        self.assertIn("1 result(s) rejected", got.summary())

    def test_recompute_dry_run_then_write(self):
        d = copy.deepcopy(self.d)
        d["facts"]["price"] = 1500.0                      # base return now below 8%: verdict must change to FAIL
        self.put(d)
        with redirect_stdout(io.StringIO()) as out:
            C.recompute(self.dir, write=False, repo=self.repo)
        self.assertIn("XYZ: PASS -> FAIL", out.getvalue())
        self.assertEqual(json.loads((self.dir / "XYZ.json").read_text())["verdict"], "PASS")
        with redirect_stdout(io.StringIO()):
            C.recompute(self.dir, write=True, repo=self.repo)
        new = json.loads((self.dir / "XYZ.json").read_text())
        self.assertEqual(new["verdict"], "FAIL")
        self.assertEqual(C.validate(new, history_days=3000, filename="XYZ.json", repo=self.repo), [])
        self.assertEqual(C.stale(new, self.repo), [])



class TestHistory(Base):
    def test_archive_keeps_the_old_version(self):
        f = self.repo / "XYZ.json"
        self.assertIsNone(C.archive(f))
        f.write_text('{"v": 1}')
        kept = C.archive(f)
        self.assertEqual((kept.parent.name, kept.read_text()), ("history", '{"v": 1}'))
        self.assertTrue(kept.name.startswith("XYZ-"))

    def test_run_stamp_shape(self):
        ok = dict(self.good, run=dict(batch="b4", launched_at="2026-12-22T10:00:00", pack="4bbd430149f2"))
        self.assertEqual(self.check(ok), [])
        self.assertTrue(any("run must be" in p for p in self.check(dict(self.good, run=dict(batch="b4")))))

    def test_recompute_write_archives_first(self):
        d = copy.deepcopy(LENDER)
        d.update(symbol="XYZ", report="reports/X/X-v3-checklist-20261222.md")
        TestSchema2.write_report(self, d)
        folder = self.repo / "res"
        folder.mkdir()
        d["facts"]["price"] = 1500.0
        (folder / "XYZ.json").write_text(json.dumps(d))
        with redirect_stdout(io.StringIO()):
            C.recompute(folder, write=True, repo=self.repo)
        old = list((folder / "history").glob("XYZ-*.json"))
        self.assertEqual(len(old), 1)
        self.assertEqual(json.loads(old[0].read_text())["verdict"], "PASS")


class TestReceivablesAndGrowth(Base):
    """Schema 3 (22 Dec 2026): the code calls 'receivables outgrowing revenue' from growth rates and caps EPS growth."""

    def rec(self, fy, rev, h1=None, rh1=None, ocf=0.83):
        return dict(ocf_pat_5y=ocf, recv_growth_fy=fy, rev_growth_fy=rev, recv_growth_h1=h1, rev_growth_h1=rh1, detail="x")

    def test_trend_calls(self):
        self.assertIsNone(C.receivables_trend(self.rec(0.10, 0.12)))                 # full year does not outgrow
        self.assertIsNone(C.receivables_trend(self.rec(0.16, 0.126)))                # 3.4 points: under the floor
        self.assertIsNone(C.receivables_trend(self.rec(0.0948, 0.093)))              # GRINDWELL, 0.18 points
        self.assertEqual(C.receivables_trend(self.rec(0.176, 0.126)), "outgrows")    # exactly 5 points; no half-year
        self.assertEqual(C.receivables_trend(self.rec(0.20, 0.126, 0.25, 0.24)), "outgrows")   # half-year: any outgrowth
        self.assertEqual(C.receivables_trend(self.rec(0.20, 0.126, 0.061, 0.197)), "conflict")
        self.assertEqual(C.receivables_trend(dict(outgrow_revenue=True, ocf_pat_5y=1.0, detail="x")), "outgrows")

    def test_conflict_is_contested_and_confirmed_trend_fires_below_one(self):
        base = dict(C.EXAMPLE_FACTS)
        got = C.compute_verdict(dict(base, receivables=self.rec(0.20, 0.126, 0.061, 0.197)), 1287.0, "standard")
        self.assertEqual((got["verdict"], got["veto"]["status"]), ("GREY", "contested"))
        got = C.compute_verdict(dict(base, receivables=self.rec(0.29, 0.177, ocf=0.94)), 1287.0, "standard")
        self.assertEqual((got["verdict"], got["veto"]["status"]), ("FAIL", "fired"))
        got = C.compute_verdict(dict(base, receivables=self.rec(0.29, 0.177, ocf=1.2)), 1287.0, "standard")
        self.assertEqual(got["veto"]["status"], "contested")

    def test_eps_cagr_and_cap(self):
        h = [dict(period=f"FY{y}", eps=e) for y, e in zip(range(21, 27), (18.75, 17.94, 21.42, 22.93, 28.29, 35.30))]
        self.assertEqual(C.eps_cagr_5y(h), 0.135)                                       # AUBANK
        self.assertEqual(C.growth_cap(dict(eps_history=h))[0], 0.135)
        fast = [dict(period=str(i), eps=e) for i, e in enumerate((1, 2, 3, 4, 5, 9))]
        self.assertEqual(C.growth_cap(dict(eps_history=fast))[0], C.GROWTH_CAP_MAX)
        self.assertIsNone(C.eps_cagr_5y(h[1:]))                                          # five years only
        loss = [dict(period=str(i), eps=e) for i, e in enumerate((-2, 1, 2, 3, 4, 5))]
        self.assertIsNone(C.growth_cap(dict(eps_history=loss))[0])

    def test_validate_rejects_growth_above_cap(self):
        d = copy.deepcopy(LENDER)
        d.update(symbol="XYZ", report="reports/X/X-v3-checklist-20261222.md")
        d["facts"]["eps_history"] = [dict(period=str(i), eps=e) for i, e in enumerate((60, 62, 64, 66, 68, 70))]  # 3.1%
        d = C.apply_verdict(d)
        TestSchema2.write_report(self, d)
        self.assertTrue(any("above the cap 3.1%" in p for p in self.check(d)))

    def test_unanchored_growth_caps_a_pass(self):
        f = dict(FIN, eps_history=None)
        got = C.compute_verdict(f, 1287.0, "financial")
        self.assertEqual(got["verdict"], "GREY")
        self.assertTrue(any("growth not anchored" in r for r in got["computed"]["reasons"]))
        self.assertEqual(C.compute_verdict(dict(FIN), 1287.0, "financial")["verdict"], "PASS")  # schema 2


class TestEnforcementAndBaseEffect(Base):
    """22 Dec 2026: an enforcement case fires only if recent or charge-sheeted; a 3-year span that does not outgrow
    turns a full-year receivables finding into a contested low-base finding."""

    def case(self, year, sheet=False):
        return dict(agency="CBI", against="X", conduct_to=year, charge_sheet=sheet, detail="d")

    def test_old_case_is_contested_recent_or_charged_fires(self):
        f = dict(FIN)
        self.assertEqual(C.compute_verdict(dict(f, enforcement=[self.case(2013)]), 1287.0, "financial", 2026)["veto"]["status"], "contested")
        self.assertEqual(C.compute_verdict(dict(f, enforcement=[self.case(2021)]), 1287.0, "financial", 2026)["veto"]["status"], "fired")
        self.assertEqual(C.compute_verdict(dict(f, enforcement=[self.case(2013, True)]), 1287.0, "financial", 2026)["veto"]["status"], "fired")

    def test_as_of_year_from_report_name(self):
        self.assertEqual(C.as_of_year(dict(report="reports/X/X-checklist-20261222.md")), 2026)
        self.assertIsNone(C.as_of_year(dict(report="reports/X/X.md")))

    def test_three_year_base_effect(self):
        r = dict(ocf_pat_5y=0.92, recv_growth_fy=0.174, rev_growth_fy=0.037, recv_growth_h1=0.03, rev_growth_h1=-0.11,
                 detail="x")
        self.assertEqual(C.receivables_trend(r), "outgrows")
        self.assertEqual(C.receivables_trend(dict(r, recv_growth_3y=0.152, rev_growth_3y=0.104)), "base")    # BAYERCROP
        self.assertEqual(C.receivables_trend(dict(r, recv_growth_3y=0.59, rev_growth_3y=0.411)), "outgrows")  # SCHAEFFLER
        got = C.compute_verdict(dict(C.EXAMPLE_FACTS, receivables=dict(r, recv_growth_3y=0.152, rev_growth_3y=0.104)),
                                1287.0, "standard")
        self.assertEqual(got["veto"]["status"], "contested")


class TestFinancialTrack(Base):
    """F1-F6 (22 Dec 2026): lender and insurer facts on the financial track."""

    L = dict(cet1=14.0, cet1_min=8.0, gnpa=1.4, gnpa_1y_ago=1.6, nnpa=0.5, pcr=70.0, writeoff_sale_ttm=0.3, roa_5y=1.5,
             detail="x")

    def v(self, **kw):
        return C.compute_verdict(dict(C.EXAMPLE_FACTS, lender=dict(self.L, **kw)), 1287.0, "financial")

    def test_clean_lender_passes(self):
        self.assertEqual(self.v()["verdict"], "PASS")

    def test_each_lender_check(self):
        self.assertEqual(self.v(cet1=9.0)["veto"]["rule"], C.RULE_CAPITAL)                          # F1
        self.assertEqual((self.v(nnpa=2.5)["verdict"], self.v(nnpa=4.5)["verdict"]), ("GREY", "FAIL"))  # F2
        self.assertEqual(self.v(pcr=50.0, gnpa=2.5, gnpa_1y_ago=2.6)["veto"]["rule"], C.RULE_COVERAGE)  # F3
        self.assertEqual(self.v(gnpa=1.43, gnpa_1y_ago=2.67, writeoff_sale_ttm=0.9)["veto"]["rule"], C.RULE_CLEANUP)  # F4
        self.assertIsNone(self.v(gnpa=1.43, gnpa_1y_ago=2.67, writeoff_sale_ttm=0.3)["veto"])      # fall from recoveries
        self.assertEqual(self.v(roa_5y=0.8)["verdict"], "GREY")                                     # F5
        self.assertEqual(self.v(roa_5y=None)["verdict"], "GREY")

    def test_insurer_and_standard_track(self):
        f = dict(C.EXAMPLE_FACTS, insurer=dict(combined_ratios=[101, 103, 99, 104, 98], detail="x"))
        self.assertEqual(C.compute_verdict(f, 1287.0, "financial")["verdict"], "GREY")             # F6
        f = dict(C.EXAMPLE_FACTS, insurer=dict(combined_ratios=[97, 103, 99, 98, 98], detail="x"))
        self.assertEqual(C.compute_verdict(f, 1287.0, "financial")["verdict"], "PASS")
        self.assertIsNone(C.compute_verdict(dict(C.EXAMPLE_FACTS, lender=dict(self.L, nnpa=5)), 1287.0, "standard")["veto"])


class TestRulings23Dec(Base):
    """23 Dec 2026, after batch 4 wave 2: half-year receivables, financial business types, renamed symbols and peer
    outliers, the 3-yr growth cap, benign auditor resignations and lenders with high normal write-offs."""

    def rec(self, fy, rev, h1, rh1, y3=None, ry3=None, ocf=1.13):
        return dict(ocf_pat_5y=ocf, recv_growth_fy=fy, rev_growth_fy=rev, recv_growth_h1=h1, rev_growth_h1=rh1,
                    recv_growth_3y=y3, rev_growth_3y=ry3, detail="x")

    def test_half_year_receivables_only_contest(self):
        manyavar = self.rec(0.053, 0.035, 0.123, 0.048, 0.377, 0.059)
        self.assertEqual(C.receivables_trend(manyavar), "halfyear")
        got = C.compute_verdict(dict(C.EXAMPLE_FACTS, receivables=manyavar), 1287.0, "standard")
        self.assertEqual((got["verdict"], got["veto"]["status"]), ("GREY", "contested"))
        atlanta = self.rec(0.206, 0.489, 0.766, 0.354, ocf=0.83)                 # weak cash confirms
        self.assertEqual(C.receivables_trend(atlanta), "halfyear")
        self.assertIsNone(C.receivables_trend(self.rec(0.206, 0.489, 0.766, 0.354, ocf=1.2)))   # nothing confirms
        self.assertIsNone(C.receivables_trend(self.rec(0.05, 0.035, 0.08, 0.05, 0.4, 0.06)))     # half-year gap 3pp
        self.assertEqual(C.receivables_trend(self.rec(0.30, 0.10, 0.30, 0.10, ocf=0.8)), "outgrows")  # unchanged

    def test_financial_types(self):
        self.assertEqual(C.compute_verdict(dict(C.EXAMPLE_FACTS), 1287.0, "financial")["verdict"], "GREY")   # no type
        self.assertEqual(C.compute_verdict(dict(FIN), 1287.0, "financial")["verdict"], "PASS")                # holdco
        fee = dict(C.EXAMPLE_FACTS, financial_type="fee")
        self.assertEqual(C.compute_verdict(fee, 1287.0, "financial")["verdict"], "GREY")    # cash not verified
        weak = dict(fee, receivables=self.rec(0.05, 0.05, 0.05, 0.05, ocf=0.4))
        self.assertEqual(C.compute_verdict(weak, 1287.0, "financial")["veto"]["rule"], C.RULE_CASH)
        ok = dict(fee, receivables=self.rec(0.05, 0.05, 0.05, 0.05, ocf=0.98))
        self.assertEqual(C.compute_verdict(ok, 1287.0, "financial")["verdict"], "PASS")
        bad_lender = dict(cet1=None, cet1_min=None, gnpa=None, gnpa_1y_ago=None, nnpa=5.0, pcr=None,
                          writeoff_sale_ttm=None, roa_5y=1.1, detail="holdco")
        hold = dict(FIN, lender=bad_lender)                    # a holdco's lender block is not checked
        self.assertEqual(C.compute_verdict(hold, 1287.0, "financial")["verdict"], "PASS")
        lender = dict(C.EXAMPLE_FACTS, financial_type="lender")
        self.assertIn("lender facts not verified (facts.lender)",
                      " ".join(C.compute_verdict(lender, 1287.0, "financial")["computed"]["reasons"]))
        d = copy.deepcopy(LENDER)
        d["track"] = "standard"
        self.assertTrue(any("financial track only" in x for x in C.validate(d, history_days=4000)))
        d["track"], d["facts"]["financial_type"] = "financial", "bank"
        self.assertTrue(any("financial_type must be one of" in x for x in C.validate(d, history_days=4000)))

    def test_peer_median_drops_outliers(self):
        li = dict(ipo_pe=39.88, peer_median_pe=473.3,
                  peers=[dict(name=n, pe=pe) for n, pe in (("A", 47.3), ("B", 1302.3), ("C", 2565.2), ("D", 473.3),
                                                           ("E", 40.0), ("F", None))])
        self.assertEqual(C.peer_median(li), 43.65)
        self.assertIsNone(C.peer_median(dict(li, peers=[dict(name="A", pe=47.3), dict(name="B", pe=900.0)])))
        self.assertEqual(C.peer_median(dict(li, peers=[])), 473.3)            # an older result: the recorded median
        cap, _ = C.exit_cap(dict(listing=dict(li, peers=[dict(name="A", pe=-5)])), 100)
        self.assertEqual(cap, 39.88)                                          # no usable peer: the IPO PE alone

    def test_symbol_aliases(self):
        self.assertEqual(C.SYMBOL_ALIASES["TSFINV"], ("SUNDARMHLD",))

    def test_three_year_growth_cap_and_scope_break(self):
        h = [dict(period=f"FY{y}", eps=e) for y, e in zip(range(21, 27), (42.91, 161.08, 156.16, 126.86, 106.38, 104.26))]
        self.assertIsNotNone(C.trend_gap(dict(eps_history=h, eps_reported=130.0, eps_base_3y=195.0)))  # BLUEDART
        pas = dict(C.EXAMPLE_FACTS, financial_type="holdco", eps_history=h, eps_base_3y=117.0)
        got = C.compute_verdict(pas, 1287.0, "financial")
        self.assertEqual(got["verdict"], "GREY")
        self.assertTrue(any("above the 3-yr EPS CAGR" in r for r in got["computed"]["reasons"]))
        smooth = [dict(period=f"FY{y}", eps=e) for y, e in zip(range(21, 27), (10, 11, 12, 13, 14, 15))]
        self.assertEqual(C.growth_cap(dict(eps_history=smooth))[0], C.eps_cagr(smooth, 5))
        self.assertIsNone(C.trend_gap(dict(eps_history=smooth, eps_reported=15.0, eps_base_3y=17.0)))   # 4.3% < 7.7%
        self.assertIn("above the 3-yr EPS CAGR",
                      C.trend_gap(dict(eps_history=smooth, eps_reported=15.0, eps_base_3y=20.0)))          # 10.1% > 7.7%
        self.assertLess(C.growth_cap(dict(eps_history=smooth, eps_underlying=13.0))[0],
                        C.growth_cap(dict(eps_history=smooth))[0])                # lower underlying tightens
        self.assertEqual(C.growth_cap(dict(eps_history=smooth, eps_underlying=20.0))[0],
                         C.growth_cap(dict(eps_history=smooth))[0])               # higher underlying ignored
        self.assertIsNone(C.growth_cap(dict(eps_history=smooth, eps_scope_break="FY24"))[0])
        self.assertIsNotNone(C.growth_cap(dict(eps_history=smooth, eps_scope_break="FY21"))[0])  # outside the window

    def test_benign_resignation_contested_only_with_all_three(self):
        a = dict(finding="resignation", detail="joint auditor, workload")
        clear = dict(a, concerns_stated=False, audit_continues=True, next_annual_clean=True)
        self.assertEqual(C.compute_verdict(dict(C.EXAMPLE_FACTS, auditor=clear), 1287.0)["veto"]["status"], "contested")
        for k in C.RESIGNATION_CLEAR:
            part = {x: y for x, y in clear.items() if x != k}
            self.assertEqual(C.compute_verdict(dict(C.EXAMPLE_FACTS, auditor=part), 1287.0)["veto"]["status"], "fired")
        self.assertEqual(C.compute_verdict(dict(C.EXAMPLE_FACTS, auditor=dict(clear, concerns_stated=True)),
                                           1287.0)["veto"]["status"], "fired")
        bad = dict(C.EXAMPLE_FACTS, auditor=dict(clear, audit_continues="yes"))
        self.assertTrue(any("facts.auditor" in x for x in C._facts_problems(bad)))

    def test_cleanup_counts_only_excess_write_offs(self):
        L = dict(TestFinancialTrack.L, gnpa_1y_ago=2.9, gnpa=1.8, writeoff_sale_ttm=7.2)
        f = lambda **kw: dict(C.EXAMPLE_FACTS, lender=dict(L, **kw))  # noqa: E731
        self.assertEqual(C.compute_verdict(f(), 1287.0, "financial")["veto"]["rule"], C.RULE_CLEANUP)
        self.assertIsNone(C.compute_verdict(f(writeoff_sale_5y_avg=7.0), 1287.0, "financial")["veto"])  # card lender
        self.assertEqual(C.compute_verdict(f(writeoff_sale_5y_avg=5.0), 1287.0, "financial")["veto"]["rule"],
                         C.RULE_CLEANUP)
        self.assertEqual(C._facts_problems(dict(f(writeoff_sale_5y_avg=7.0), **{})), [])


if __name__ == "__main__":
    unittest.main()
