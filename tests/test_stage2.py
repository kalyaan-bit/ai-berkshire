"""Stage-2 batches (tools/stage2.py): selection, folder names, status and agent prompts.
    python3 -m unittest discover -s tests -p "test_stage2.py"
Synthetic screens and results in temp folders only."""
from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from datetime import date, datetime
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import checklist_result  # noqa: E402
import stage2 as S  # noqa: E402


def screen(*rows):
    cols = ["symbol", "company", "verdict", "track", "yf_industry", "roe_avg", "ocf_to_ni", "eps_cagr", "pe_last_fy",
            "mcap_cr", "review", "fails"]
    return pd.DataFrame([dict(zip(cols, r)) for r in rows])


SCREEN = screen(("AAA", "Aaa Industries Ltd.", "PASS", "standard", "Specialty Chemicals", .2, 1.1, .15, 30, 5000, "", ""),
                ("BBB", "Bbb Bank Ltd.", "REVIEW", "financial", "Banks - Regional", .15, 1.5, .12, 15, 90000, "ROE n/a", ""),
                ("CCC", "Ccc Steel Co. Ltd.", "FAIL", "standard", "Steel", .05, .4, .01, 8, 2000, "", "R1 ROE 5%"),
                ("DDD", "Ddd & Sons Limited", "PASS", "standard", "Auto Parts", .25, 1.2, .2, 40, 800, "", ""))


def result(sym, folder, ymd):
    r = copy.deepcopy(checklist_result.EXAMPLE_V1)
    r["symbol"], r["report"] = sym, f"reports/{folder}/{folder}-checklist-{ymd}.md"
    return r


class TestFolderName(unittest.TestCase):
    def test_names(self):
        for name, folder in [("Apollo Hospitals Enterprise Ltd.", "Apollo-Hospitals-Enterprise"),
                             ("Dr. Reddy's Laboratories Ltd.", "Dr-Reddys-Laboratories"),
                             ("HDFC Asset Management Company Ltd.", "HDFC-Asset-Management"),
                             ("National Aluminium Co. Ltd.", "National-Aluminium"),
                             ("Ddd & Sons Limited", "Ddd-and-Sons"),
                             ("Larsen & Toubro Ltd.", "Larsen-and-Toubro")]:
            self.assertEqual(S.folder_name(name), folder)


class TestSelect(unittest.TestCase):
    today = date(2026, 12, 20)

    def test_index_members_with_wanted_verdicts_largest_first(self):
        got = S.select(SCREEN, {"AAA", "BBB", "CCC"}, today=self.today)
        self.assertEqual([c["symbol"] for c in got], ["BBB", "AAA"])
        self.assertEqual(got[1]["folder"], "Aaa-Industries")
        self.assertEqual(got[0]["track"], "financial")

    def test_add_takes_names_outside_the_rule(self):
        got = S.select(SCREEN, {"AAA"}, add=["CCC"], today=self.today)
        self.assertEqual({c["symbol"] for c in got}, {"AAA", "CCC"})

    def test_fresh_result_excluded_stale_result_rerun_in_its_old_folder(self):
        res = {"AAA": result("AAA", "Aaa", "20261201"), "DDD": result("DDD", "Old-Ddd", "20260101")}
        got = {c["symbol"]: c for c in S.select(SCREEN, {"AAA", "DDD"}, results=res, today=self.today)}
        self.assertNotIn("AAA", got)
        self.assertEqual(got["DDD"]["folder"], "Old-Ddd")


class Repo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        self.results = self.repo / "local" / "stage2_results"
        self.results.mkdir(parents=True)
        comps = S.select(SCREEN, {"AAA", "BBB", "DDD"}, today=date(2026, 12, 20))
        self.batch = dict(name="t", date="2026-12-22", rule={}, companies=comps)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, sym, folder, ymd, **over):
        r = result(sym, folder, ymd) | over
        (self.repo / r["report"]).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / r["report"]).write_text("# report\n")
        (self.results / f"{sym}.json").write_text(json.dumps(r))


class TestStatus(Repo):
    def test_done_invalid_older_and_missing(self):
        self.write("AAA", "Aaa-Industries", "20261222")
        self.write("BBB", "Bbb-Bank", "20261223", verdict="PASS", entry_price=None)
        self.write("DDD", "Ddd-and-Sons", "20261101")
        st = {r["symbol"]: r for r in S.status(self.batch, self.results, repo=self.repo, history={})}
        self.assertEqual(st["AAA"]["state"], "done")
        self.assertEqual(st["BBB"]["state"], "invalid")
        self.assertTrue(any("entry_price" in p for p in st["BBB"]["problems"]))
        self.assertEqual(st["DDD"]["state"], "not started")
        self.assertIn("older result", st["DDD"]["problems"][0])

    def test_schema3_track_must_match_the_batch(self):
        r = checklist_result.apply_verdict(dict(
            {k: v for k, v in checklist_result.EXAMPLE_V1.items() if k not in ("verdict", "veto", "audit")},
            symbol="AAA", report="reports/Aaa-Industries/Aaa-Industries-checklist-20261222.md", schema=3,
            track="financial", verdict=None, veto=None, computed=None,
            facts=dict(checklist_result.EXAMPLE_FACTS, exit_pe=11.0, listing=None, eps_history=None,
                       pe_band=dict(median=13.4, source="screener-10y", years=10))))
        rp = self.repo / r["report"]
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(checklist_result.render_report(
            "".join(f"<!-- render:{x} --><!-- /render -->\n" for x in checklist_result.RENDER_BLOCKS), r)[0])
        (self.results / "AAA.json").write_text(json.dumps(r))
        st = {x["symbol"]: x for x in S.status(self.batch, self.results, repo=self.repo, history={"AAA": 3000})}
        self.assertEqual(st["AAA"]["state"], "invalid")
        self.assertIn("differs from the batch's 'standard'", st["AAA"]["problems"][0])

    def test_nothing_written_yet(self):
        self.assertTrue(all(r["state"] == "not started" for r in S.status(self.batch, self.results, repo=self.repo, history={})))


class TestPrompt(Repo):
    def test_prompt_has_path_date_numbers_and_matching_traps(self):
        p = S.prompt(self.batch, "BBB", asof="18 Dec 2026")
        self.assertIn("reports/Bbb-Bank/Bbb-Bank-checklist-20261222.md", p)
        self.assertIn("Today is 22 Dec 2026; latest NSE close in the local store: 18 Dec 2026", p)
        self.assertIn("local/stage2_results/BBB.json", p)
        self.assertIn("review: ROE n/a", p)
        self.assertIn("Lender:", p)                       # matched on Yahoo industry
        self.assertIn("Promoter encumbrance", p)          # general trap
        self.assertNotIn("Cyclical", p)

    def test_symbol_trap_and_unknown_symbol(self):
        b = copy.deepcopy(self.batch)
        b["companies"][0]["symbol"] = "M&M"
        self.assertIn("STANDALONE cash flow", S.prompt(b, "M&M"))
        with self.assertRaises(KeyError):
            S.prompt(self.batch, "ZZZ")


class TestPack(unittest.TestCase):
    MD = "# T\n\n## A\na1\n### A.1\nx\n```\n## not a heading\n```\n## B\nb\n"

    def test_section_runs_to_next_same_level_heading_and_skips_fences(self):
        self.assertEqual(S.section(self.MD, "## A"), "## A\na1\n### A.1\nx\n```\n## not a heading\n```")
        self.assertEqual(S.section(self.MD, "### A.1"), "### A.1\nx\n```\n## not a heading\n```")
        self.assertEqual(S.section(self.MD, "## B"), "## B\nb")

    def test_missing_heading_is_an_error(self):
        with self.assertRaises(KeyError):
            S.section(self.MD, "## Gone")

    def test_without_drops_blocks_and_rejects_unknown_prefixes(self):
        text = "keep\n\n**Tool** list:\n\n```bash\ncmd\n```\n\n1. one\n2. two\nmore of two\n3. three\n"
        got = S.without(text, ("**Tool**", "```bash", "2. "))
        self.assertEqual(got, "keep\n\n1. one\n3. three")
        with self.assertRaises(KeyError):
            S.without(text, ("**Gone**",))


    def test_real_pack_builds_from_every_source(self):
        text = S.build_pack()
        for fname, heading, _ in S.PACK_SOURCES:
            self.assertIn(f"<!-- from {fname}: {heading} -->", text)
        self.assertIn("## Report skeleton", text)
        self.assertNotIn(S.FACTS_MARKER, text)                        # the field docs replaced the marker
        for field in checklist_result.FACT_KEYS_V3 + ("track",):     # every recorded field is documented
            self.assertIn(f"`{field}`", text)
        for value in checklist_result.SECURES + checklist_result.AUDITOR_FINDINGS + checklist_result.TRACKS:
            self.assertIn(f"`{value}`", text)
        for gone in ("python3 tools/india_data.py quote TITAN", "macrotrends", "多公司时在最后附总览对比表"):
            self.assertNotIn(gone, text)
        self.assertIn("record the facts, the code decides", text)
        self.assertNotIn("### 第二步：并行数据收集", text)            # the skill's launch-parallel-agents step stays out
        self.assertNotIn("### 第七步：最终结论与写入文件", text)            # and its ~/ file path


class TestGate(unittest.TestCase):
    ARGS = dict(track="standard", price=100.0, eps=2.0, band_median=30.0, growth=0.10, yld=0.0,
                history_days=3000)

    def g(self, **kw):
        return S.gate(**dict(self.ARGS, **kw))

    def test_generous_return(self):
        # 2 x 1.1^3 x 30 = 79.86 vs 100 => -7.2%/yr
        self.assertEqual(S.gate_return(100.0, 2.0, 30.0, 0.10, 0.0), -0.072)
        self.assertEqual(S.gate_return(100.0, 2.0, 30.0, 0.90, 0.0), S.gate_return(100.0, 2.0, 30.0, 0.30, 0.0))

    def test_gated_below_5_percent_only(self):
        self.assertEqual(self.g()["state"], "gated")
        self.assertEqual(self.g(price=60.0)["state"], "launch")      # (79.86/60)^(1/3)-1 = 10%

    def test_always_launch_cases(self):
        for kw in (dict(track="financial"), dict(history_days=500), dict(growth=-0.05), dict(growth=None),
                   dict(eps=-1.0), dict(band_median=None), dict(price=None)):
            self.assertEqual(self.g(**kw)["state"], "launch", kw)

    def test_status_reports_gated_companies(self):
        b = dict(name="t", date="2026-12-22", companies=[dict(symbol="AAA", folder="Aaa", gate=dict(
            state="gated", reason="generous return 1%", ret=0.01, price=100.0, date="2026-12-22")), dict(symbol="BBB", folder="Bbb")])
        with tempfile.TemporaryDirectory() as d:
            rows = {r["symbol"]: r["state"] for r in S.status(b, results_dir=Path(d), repo=Path(d), history={})}
        self.assertEqual(rows, {"AAA": "gated", "BBB": "not started"})


class TestDossier(unittest.TestCase):
    class NoPrices:
        def get(self, symbol):
            return None

    def test_no_price_rows_says_use_screener(self):
        self.assertIn("take price and market cap from Screener", S.dossier("NOPE", self.NoPrices()))

    def test_prompt_appends_sheet_only_when_given(self):
        b = dict(name="t", date="2026-12-22", companies=[dict(symbol="AAA", company="Aaa Ltd", folder="Aaa", track="standard",
                 industry="Auto Parts", stage1="PASS", review="", fails="", roe=.2, ocf_ni=1.1, profit_cagr=.15,
                 pe_last_fy=30.0, mcap_cr=5000.0)])
        self.assertTrue(S.prompt(b, "AAA", sheet="Numbers sheet X").endswith("Numbers sheet X"))
        self.assertNotIn("Numbers sheet", S.prompt(b, "AAA"))

    def test_real_sheet_for_a_cached_company(self):
        import india_prices
        try:
            prices = india_prices.load_prices(["TITAN"])
        except Exception as e:  # price store not on this machine
            self.skipTest(str(e))
        text = S.dossier("TITAN", prices)
        for want in ("Close ", "Yahoo annual", "Market cap = ", "Daily trailing PE band"):
            self.assertIn(want, text)



class TestWave(unittest.TestCase):
    """next_wave / recheck / close: the batch runner (22 Dec 2026)."""

    def batch(self, **launched):
        cs = [dict(symbol=s, folder=s.title()) for s in ("AAA", "BBB", "CCC", "DDD")]
        cs.append(dict(symbol="GGG", folder="Ggg", gate=dict(state="gated", price=100.0, date="2026-12-22", reason="r")))
        for c in cs:
            if c["symbol"] in launched:
                c["launched_at"] = launched[c["symbol"]]
        return dict(name="t", date="2026-12-22", companies=cs)

    ROWS = [dict(symbol="AAA", state="done"), dict(symbol="BBB", state="not started"),
            dict(symbol="CCC", state="invalid"), dict(symbol="DDD", state="not started"), dict(symbol="GGG", state="gated")]
    NOW = datetime(2026, 12, 22, 12, 0)

    def test_invalid_first_then_not_started_then_rechecked(self):
        self.assertEqual(S.next_wave(self.batch(), self.ROWS, now=self.NOW, rechecked=("GGG",)), ["CCC", "BBB", "DDD", "GGG"])
        self.assertEqual(S.next_wave(self.batch(), self.ROWS, n=2, now=self.NOW), ["CCC", "BBB"])

    def test_lease_skips_recent_launches_only(self):
        b = self.batch(BBB="2026-12-22T11:00:00", DDD="2026-12-22T09:00:00")
        self.assertEqual(S.next_wave(b, self.ROWS, now=self.NOW), ["CCC", "DDD"])   # BBB launched 1h ago

    def test_recheck_after_a_15_percent_fall(self):
        class Px(dict):
            pass
        frame = lambda c: pd.DataFrame({"date": [pd.Timestamp("2026-12-21")], "close": [c]})  # noqa: E731
        self.assertEqual([g["symbol"] for g in S.recheck(self.batch(), Px(GGG=frame(85.0)))], ["GGG"])
        self.assertEqual(S.recheck(self.batch(), Px(GGG=frame(86.0))), [])
        self.assertEqual(S.recheck(self.batch(), Px(GGG=frame(80.0)), results={"GGG": {}}), [])

    def test_launch_line_and_close_summary(self):
        self.assertEqual(S.launch_line(self.batch(), "BBB"), "Stage-2 checklist: batch t, symbol BBB")
        res = {"AAA": dict(verdict="PASS", veto=None, computed=dict(base_return=0.153), report="reports/Aaa/Aaa-checklist-20261222.md")}
        lines, unaudited, folders = S.close(self.batch(), self.ROWS, res)
        self.assertIn("| AAA | ✅ Pass (legacy) | 15.3% | none |", lines)
        self.assertEqual((unaudited, folders), (["AAA"], ["reports/Aaa"]))



class TestRunHistory(Repo):
    def test_pack_version_is_a_content_hash(self):
        text = S.build_pack()
        self.assertTrue(text.startswith(f"<!-- pack version {S.pack_version(text)} -->"))
        self.assertEqual(S.pack_version(text), S.pack_version(text.split("\n", 1)[1]))

    def test_wave_archives_old_results_and_close_stamps_the_run(self):
        self.write("AAA", "Aaa-Industries", "20261222")
        S.start_wave(self.batch, ["AAA", "BBB"], "abc123", results_dir=self.results, now=datetime(2026, 12, 22, 9, 0))
        aaa = next(c for c in self.batch["companies"] if c["symbol"] == "AAA")
        self.assertEqual((aaa["launched_at"], aaa["pack"]), ("2026-12-22T09:00:00", "abc123"))
        self.assertEqual(len(list((self.results / "history").glob("AAA-*.json"))), 1)
        rows = S.status(self.batch, self.results, repo=self.repo, history={})
        self.assertEqual(S.stamp_runs(self.batch, rows, self.results), ["AAA"])
        d = json.loads((self.results / "AAA.json").read_text())
        self.assertEqual(d["run"], dict(batch="t", launched_at="2026-12-22T09:00:00", pack="abc123"))
        self.assertEqual(checklist_result.validate(d, history_days=None, filename="AAA.json", repo=self.repo), [])
        self.assertEqual(S.stamp_runs(self.batch, rows, self.results), [])        # once only


if __name__ == "__main__":
    unittest.main()
