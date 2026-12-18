import json
import re
import tempfile
import unittest
from pathlib import Path

from courtcast.areas import AREAS, courts_in
from courtcast.build import ROOT, load_courts
from courtcast.pages import build, calm_window


def fake_forecast(courts):
    n = 3
    cell = {"b": ["play"] * n, "s": [9.0] * n, "g": [5] * n, "t": [70] * n, "p": [0] * n}
    return {"times": [f"2026-12-18T{h:02}:00" for h in (6, 7, 8)], "is_day": [0, 1, 1], "cells": [cell],
            "courts": [{"id": c["id"], "name": c["name"], "courts": 2, "cell": 0} for c in courts]}


class TestPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.out = Path(tmp.name)
        cls.courts = load_courts()
        cls.files = build(cls.out, fake_forecast(cls.courts))
        cls.html = {p: (cls.out / p).read_text(encoding="utf-8") for p in cls.files if p.endswith(".html")}

    def test_every_area_has_courts_and_climate(self):
        climate = json.loads((ROOT / "data" / "climate.json").read_text(encoding="utf-8"))["areas"]
        for a in AREAS:
            self.assertGreaterEqual(len(courts_in(a, self.courts)), 3, a["slug"])
            self.assertGreaterEqual(climate[a["slug"]]["days"], 360, a["slug"])

    def test_links_work(self):
        ids = {c["id"] for c in self.courts}
        for p, html in self.html.items():
            for href in re.findall(r'<a href="([^"]+)"', html):
                if href.startswith("https://"):
                    continue
                path, _, frag = href.partition("#")
                target = (self.out / p).parent / path
                rel = target.resolve().relative_to(self.out.resolve())
                # A generated page, or a hand-written one in site/ ("../" is the map itself).
                self.assertTrue(path == "../" or str(rel).replace("\\", "/") in self.html
                                or (ROOT / "site" / rel).is_file(), f"{p}: {href}")
                if frag.startswith("court="):
                    self.assertIn(frag[6:], ids, p)

    def test_pages_are_complete(self):
        for p, html in self.html.items():
            self.assertNotIn("{{", html, p)
            self.assertEqual(html.count("<h1>"), 1, p)
            self.assertIn("adsbygoogle.js", html, p)
        titles = {re.search("<title>(.*?)</title>", h).group(1) for h in self.html.values()}
        self.assertEqual(len(titles), len(self.html))

    def test_next_hours_skips_night(self):
        html = self.html["courts/irvine.html"]
        self.assertIn("Fri 7 am", html)
        self.assertNotIn("Fri 6 am", html)

    def test_builds_without_a_forecast(self):
        with tempfile.TemporaryDirectory() as d:
            build(Path(d), None)
            self.assertNotIn("next daylight hours", (Path(d) / "courts/irvine.html").read_text(encoding="utf-8"))

    def test_sitemap_lists_every_page(self):
        sitemap = (self.out / "sitemap.xml").read_text(encoding="utf-8")
        self.assertEqual(sitemap.count("<loc>"), len(self.html) + 4)

    def test_calm_window_is_the_longest_daylight_run(self):
        season = {str(h): {"light": 100, "play": 80 if h in (7, 10, 11, 12) else 10} for h in range(7, 21)}
        self.assertEqual(calm_window(season), (10, 12))


if __name__ == "__main__":
    unittest.main()
