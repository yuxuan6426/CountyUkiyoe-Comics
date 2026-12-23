import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_reader as build
from comic_data import load_book, public_references
from panels import locate, pointer, search, lookup
from verify_release import exact, files


class ReaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = load_book()
        cls.chapters = cls.book["chapters"]
        cls.pages = build.render(cls.book)

    def test_book(self):
        self.assertEqual(len(self.chapters), 28)
        self.assertEqual(sum(len(c["panels"]) for c in self.chapters), 304)
        self.assertEqual([sum(c["season"] == i for c in self.chapters)
                          for i in range(1, 5)], [12, 4, 4, 8])
        self.assertNotIn('"prompt"', self.pages["reader-index.json"])
        self.assertEqual(len(build.inventory(self.book)), 304)

    def test_find_specific_line(self):
        result = search(self.chapters, " 夹不起来 ")
        self.assertEqual(result["count"], 1)
        row = result["matches"][0]
        self.assertEqual((row["chapter"], row["panel"]), (15, 4))
        self.assertTrue(row["picture"].endswith("#panel-04"))
        self.assertTrue(row["text"].endswith("#text-04"))
        self.assertNotIn("transcript", row)
        self.assertNotIn("logline", row)

    def test_width_and_case(self):
        a = search(self.chapters, "Ａ０１")
        self.assertGreater(a["count"], 0)
        self.assertEqual(a, search(self.chapters, "a01"))
        self.assertEqual(search(self.chapters, "no-such-comic-899012"), {"count": 0, "matches": []})
        for term in ("  ", "a" * 81):
            with self.assertRaises(ValueError):
                search(self.chapters, term)

    def test_transcripts_and_anchors(self):
        lines = (ROOT / "season.json").read_text(encoding="utf-8").splitlines()
        for chapter in self.chapters:
            html = self.pages[f"chapters/{chapter['slug']}/index.html"]
            for panel in chapter["panels"]:
                ident = f'{panel["number"]:02d}'
                for anchor in ("panel-", "text-"):
                    self.assertEqual(html.count(f'id="{anchor}{ident}"'), 1)
                    self.assertIn(f'href="#{anchor}{ident}"', html)
                row = pointer(chapter, panel)
                line = lines[int(row["source"].split("#L")[1]) - 1]
                self.assertEqual(json.loads("{" + line.strip().rstrip(",") + "}")["transcript"],
                                 panel["transcript"])

    def test_references_are_not_the_cast(self):
        third = locate(self.chapters, 3)
        sources = {r["id"]: r for r in third["references"]}
        self.assertEqual(sources["0006"]["direct"], [205])
        self.assertEqual(sources["0006"]["review"], [47])
        self.assertIn(47, sources["0098"]["direct"])
        self.assertEqual(locate(self.chapters, 15)["references"], [])
        twenty = locate(self.chapters, 20)
        self.assertNotIn("县城讲面子的人", twenty["cast"])
        self.assertIn("0119", [r["id"] for r in twenty["references"]])

    def test_refuse_unknown_or_conflicting_reference_type(self):
        index = json.loads((ROOT / "reference-map.json").read_bytes())
        source = json.loads((ROOT / "season.json").read_bytes())["chapters"][2]
        first = source["references"][0]
        refs = index["profiles"][first["slug"]]
        refs["direct"].append(47)
        with self.assertRaises(ValueError):
            public_references(source, index)
        first["source_indices"] = [64738]
        with self.assertRaises(ValueError):
            public_references(source, index)

    def test_bad_position(self):
        for chapter, panel in [(0, 1), (-1, 1), (29, 1), (15, 0), (15, 11)]:
            with self.assertRaises(ValueError):
                locate(self.chapters, chapter, panel)

    def test_citation_minimum(self):
        row = lookup(argparse.Namespace(action="cite", chapter=13, panel=1))
        self.assertIn("yuxuan6426", row["credit"])
        self.assertIn("by-nc-nd", row["license"])
        self.assertNotIn("transcript", row)
        self.assertNotIn("prompt", row)
        text = lookup(argparse.Namespace(action="show", chapter=15, panel=4))
        self.assertIn("夹不起来", text["transcript"])
        self.assertNotIn("prompt", text)
        self.assertTrue((ROOT / text["file"]).is_file())

    def test_no_unlisted_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            extra = root / "previous.txt"
            extra.write_bytes(b"earlier release")
            with self.assertRaisesRegex(ValueError, "empty directory"):
                build.build(root)
            with self.assertRaisesRegex(ValueError, "inventory"):
                exact(files(root), set())
            self.assertEqual(extra.read_bytes(), b"earlier release")

    def test_optimized_python_checks_inventory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            (root / "old.txt").write_bytes(b"previous")
            result = subprocess.run([sys.executable, "-O", "-B", str(ROOT / "tools/verify_release.py"),
                                     "--output", str(root)], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Check release inventory", result.stderr)

    def test_invalid_cli(self):
        for args in [["show", "13", "-1"], ["role", "55"], ["find", " "]]:
            result = subprocess.run([sys.executable, "-B", str(ROOT / "tools/panels.py"), *args],
                                    capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
