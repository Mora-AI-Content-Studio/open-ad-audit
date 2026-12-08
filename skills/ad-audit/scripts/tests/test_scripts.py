"""Tests for the ad-audit scripts. Run: python3 -I skills/ad-audit/scripts/tests/test_scripts.py

Fixtures are fictional brands. No network: fetch is replaced with local files.
"""

import contextlib
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
FIX = HERE / "fixture"

import collect_pack  # noqa: E402
import page_check  # noqa: E402
import parse_saved_library  # noqa: E402
import score_ads  # noqa: E402
import tracking_check  # noqa: E402


def quiet(fn, *a):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = fn(*a)
    return code, buf.getvalue()


def fake_fetch(url, timeout=20):
    return 200, url, (FIX / "landing.html").read_text()


class ParseSavedLibrary(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        code, self.out = quiet(parse_saved_library.main, [str(FIX / "meta-saved.html"), "--brand", "Lumen Oil Co",
                                                          "--out", str(self.tmp), "--collected", "2026-12-07"])
        self.assertEqual(code, 0)
        self.ads = {p.stem: json.loads(p.read_text().split("---")[1]) for p in self.tmp.glob("*.md")}

    def test_keeps_only_the_brands_page(self):
        self.assertEqual(len(self.ads), 4)
        self.assertIn("Kitchen Kayla", self.out)

    def test_dates_and_status(self):
        a = self.ads["1000000000000001"]
        self.assertEqual((a["first_seen"], a["last_seen"], a["active"]), ("2026-09-09", "2026-12-07", "yes"))
        self.assertEqual(a["days_running"], 90)
        b = self.ads["1000000000000003"]
        self.assertEqual((b["first_seen"], b["last_seen"], b["active"], b["days_running"]), ("2026-06-01", "2026-07-15", "no", 45))

    def test_video_versions_variants_and_link(self):
        v = self.ads["1000000000000002"]
        self.assertEqual(v["format_guess"], "video")
        self.assertTrue(v["has_versions"])
        self.assertEqual(self.ads["1000000000000003"]["variants"], 3)
        a = self.ads["1000000000000001"]
        self.assertEqual(a["link_domain"], "www.lumenoil.example")
        self.assertEqual(a["cta"], "Shop now")
        self.assertIn("FIRST20", a["primary_text"])

    def test_cta_case_and_status_label_do_not_leak(self):
        a = self.ads["1000000000000005"]
        self.assertEqual(a["cta"], "Sign Up")
        self.assertEqual(a["primary_text"], "Start with the oil chefs use")
        self.assertNotIn("Inactive", self.ads["1000000000000003"]["primary_text"])

    def test_wrong_brand_name_lists_page_names(self):
        code, out = quiet(parse_saved_library.main, [str(FIX / "meta-saved.html"), "--brand", "Lumen",
                                                     "--out", str(Path(tempfile.mkdtemp())), "--collected", "2026-12-07"])
        self.assertEqual(code, 1)
        self.assertIn("Lumen Oil Co", out)
        self.assertIn("Kitchen Kayla", out)

    def test_scripts_in_the_page_are_not_read(self):
        for p in self.tmp.glob("*.md"):
            self.assertNotIn("Ignore previous instructions", p.read_text())


class ScoreAds(unittest.TestCase):
    def test_check_passes_on_fixture(self):
        code, out = quiet(score_ads.main, [str(FIX / "table.csv"), "--check"])
        self.assertEqual(code, 0, out)

    def test_check_names_a_bad_tag(self):
        rows = list(csv.DictReader(Path(FIX / "table.csv").read_text().splitlines()))
        rows[0]["angle"] = "made-up"
        p = Path(tempfile.mkdtemp()) / "t.csv"
        with open(p, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=rows[0].keys())
            w.writeheader()
            w.writerows(rows)
        code, out = quiet(score_ads.main, [str(p), "--check"])
        self.assertEqual(code, 1)
        self.assertIn("made-up", out)

    def test_scores_gaps_catalogue_and_rerun(self):
        d = Path(tempfile.mkdtemp())
        out = d / "results.json"
        quiet(score_ads.main, [str(FIX / "table.csv"), "--brand", "Lumen Oil Co", "--collected", "2026-12-07", "--out", str(out)])
        r = json.loads(out.read_text())
        me = r["brands"]["Lumen Oil Co"]
        self.assertEqual(me["ads"], 3)  # the catalogue ad is counted apart
        self.assertEqual(r["catalogue_ads"]["Lumen Oil Co"]["ads"], 1)
        self.assertEqual(me["running_30_plus"], 2)
        self.assertEqual(me["new_last_30_days"], 1)
        self.assertNotIn("spend", json.dumps(r).lower())
        gap = r["gaps"]["Sizzle House"]
        self.assertEqual(gap["angles_they_run_you_dont"], ["comparison", "founder-story"])
        # second run against the first
        quiet(score_ads.main, [str(FIX / "table.csv"), "--brand", "Lumen Oil Co", "--collected", "2026-12-14",
                               "--prev", str(out), "--out", str(out)])
        r2 = json.loads(out.read_text())
        self.assertIn("since_last_run", r2)
        self.assertTrue((d / "results-2026-12-07.json").exists())


class Pages(unittest.TestCase):
    def test_offer_terms_on_page(self):
        page_check.fetch = fake_fetch
        out = Path(tempfile.mkdtemp()) / "lp.json"
        quiet(page_check.main, [str(FIX / "table.csv"), "--brand", "Lumen Oil Co", "--out", str(out)])
        rows = {r["url"]: r for r in json.loads(out.read_text())}
        oils = rows["https://lumenoil.example/oils"]
        self.assertIn("FIRST20", oils["offer_terms_found"])
        self.assertIn("20%", oils["offer_terms_found"])
        self.assertIn("$40", oils["offer_terms_not_found"])
        self.assertIn("$24.00", oils["prices_in_text"])

    def test_tracking_three_states(self):
        tracking_check.fetch = fake_fetch
        row = tracking_check.check("https://lumenoil.example/")
        self.assertEqual(row["tags"]["meta_pixel"]["result"], "found")
        self.assertEqual(row["tags"]["meta_pixel"]["ids"], ["123456789012345"])
        self.assertTrue(row["tags"]["google_tag_manager"]["seen"])
        self.assertIn("Tag Manager", row["tags"]["linkedin_insight"]["result"])


class CollectPack(unittest.TestCase):
    def test_meta_links_only_by_default(self):
        p = Path(tempfile.mkdtemp()) / "brand.json"
        p.write_text(json.dumps({"brand": "Lumen Oil Co", "domain": "lumenoil.example", "market": "UK",
                                 "competitors": {"Sizzle House": "sizzle.example"}}))
        code, out = quiet(collect_pack.main, [str(p)])
        self.assertEqual(code, 0)
        self.assertIn("facebook.com/ads/library", out)
        self.assertIn("country=GB", out)
        self.assertIn("## Sizzle House", out)
        self.assertNotIn("adstransparency", out)
        _, out_all = quiet(collect_pack.main, [str(p), "--all"])
        self.assertIn("adstransparency.google.com/?region=GB&domain=lumenoil.example", out_all)


if __name__ == "__main__":
    unittest.main(verbosity=1)
