#!/usr/bin/env python3
"""Checks the website: links, figures typed into its text, and its calculator. Run directly: python3 tools/test_site.py"""
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "economics"))
sys.path.insert(0, str(ROOT / "tools"))
import ecosystem  # noqa: E402
import funder  # noqa: E402
import neic  # noqa: E402
import tarboro  # noqa: E402

PAGES = {p.name: p.read_text(encoding="utf-8") for p in SITE.glob("*.html")}


class SiteTest(unittest.TestCase):
    def test_links_to_the_repository_and_its_own_files_exist(self):
        for name, page in PAGES.items():
            for url in re.findall(r'(?:href|src)="([^"]+)"', page):
                path, _, part = url.partition("#")
                if "/blob/main/" in path:
                    self.assertTrue((ROOT / path.split("/blob/main/")[1]).exists(), f"{name}: {url}")
                elif "?template=" in path:
                    self.assertTrue((ROOT / ".github" / "ISSUE_TEMPLATE" / path.split("?template=")[1]).exists(), url)
                elif not re.match(r"[a-z]+:", path):
                    target = "index.html" if path == "./" else path or name
                    self.assertTrue((SITE / target).exists(), f"{name}: {url}")
                    if part:
                        self.assertIn(f'id="{part}"', PAGES[target], f"{name}: {url}")

    def test_figures_in_the_text_match_the_data(self):
        d = neic.load()
        f = neic.facts(d)
        for page in (PAGES["index.html"], PAGES["street.html"], PAGES["pitch.html"]):
            self.assertIn(f"${round(d['cash_2025'], -3):,}", page)
            self.assertIn(f"${f['cost']:,}", page)
        self.assertIn(f"${round(f['share_value'], -1):,.0f}", PAGES["street.html"])
        self.assertIn(f"{len(d['income']) - len(f['losses'])} of {len(d['income'])}", PAGES["pitch.html"])
        text = funder.results_markdown(funder.load())
        self.assertTrue(re.search(r"Used once.*\| 14 \|", text) and re.search(r"lent again \| 32 \|", text) and re.search(r"higher \| 24 \|", text))

    def test_the_valley_matches_its_data(self):
        town = ecosystem.load()
        art = (SITE / "town.js").read_text(encoding="utf-8")
        for n in town["nodes"]:
            self.assertEqual(len(re.findall(rf"\b{n['id']}: \[", art)), 2, f"{n['id']} needs a place in both layouts")
            self.assertRegex(art, rf"\n  {n['id']}: \(\) =>")
        real = sum(l["state"] == "real" for l in town["links"])
        self.assertIn(f"{real} of the {len(town['links'])} links", PAGES["index.html"])
        self.assertEqual([l["to"] for l in town["links"] if l["state"] == "idea"], ["savings"], "the homepage says which link is missing")

    @unittest.skipUnless(shutil.which("node"), "needs Node.js")
    def test_calculator_agrees_with_the_building_model(self):
        i = tarboro.load()
        for _, soft, saved in tarboro.PLANS:
            r = tarboro.result(i, soft, saved)
            args = {"price": i["price"], "left": r["left"], "neighbors": 1 - i["loan_part"], "soft": i["soft_part"] if soft else 0, "rate": i["loan_rate"], "years": i["loan_years"]}
            out = subprocess.run(["node", "-e", f"console.log(require('./site/calc.js').building({json.dumps(args)}).yearly)"], cwd=ROOT, capture_output=True, text=True, check=True)
            self.assertAlmostEqual(float(out.stdout), r["yearly"], places=3)


if __name__ == "__main__":
    unittest.main()
