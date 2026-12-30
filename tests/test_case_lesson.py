from pathlib import Path
import json
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from case_lesson import episode, stage_case, write_index
from prepare_site import PUBLIC_DOCUMENTS


class CaseLessonTests(unittest.TestCase):
    def test_all_lessons_match_and_publish(self):
        exams = json.loads((ROOT / "config/exams.json").read_text())["exams"]
        lookup = {exam["code"]: exam for exam in exams}
        with TemporaryDirectory() as tmp:
            docs = Path(tmp)
            codes = write_index(ROOT, docs, exams, PUBLIC_DOCUMENTS)
            folder = docs / "case-lessons"
            index = (folder / "index.md").read_text()
            self.assertNotIn("<audio", index)
            self.assertIn("public sources", index)
            for code in codes:
                route = f"{code.lower()}/index.md"
                self.assertIn(route, index)
                listening = (folder / route).read_text()
                self.assertIn(lookup[code]["study_guide_url"], listening)
                self.assertIn("not an exam dump", listening)
                self.assertIn("<audio", listening)
                guide = (ROOT / lookup[code]["guide_path"]).read_text()
                self.assertIn(f"../../case-lessons/{code.lower()}/", stage_case(
                    ROOT, docs, lookup[code], guide, codes))
            dp = (folder / "dp-900/index.md").read_text()
            ab = (folder / "ab-100/index.md").read_text()
            for date in ("November 16, 2026", "January 11, 2027"):
                self.assertLess(ab.index(date), ab.index("<audio"))
            self.assertLess(dp.index("January 15, 2027"), dp.index("<audio"))
            self.assertLess(dp.index("dp-900-data-decisions"), dp.index("dp-900-data-in-motion"))
            self.assertLess(dp.index("dp-900-data-in-motion"), dp.index("## Quick Practice"))
            self.assertNotIn("az-900", dp)
            for source in (ROOT / "data/case-lessons").glob("*.json"):
                code = source.stem
                exam = lookup[code]
                guide = (ROOT / exam["guide_path"]).read_text()
                page = stage_case(ROOT, docs, exam, guide, codes)
                listening = (folder / code.lower() / "index.md").read_text()
                self.assertIn(f"{code}.mp3", listening)
                self.assertIn(f"{code}.svg", listening)
                self.assertEqual(page.count('id="listen-and-practice"'), 1)
                self.assertIn("Quick Practice", page)
                self.assertTrue((folder / f"{code}.mp3").stat().st_size)
                ElementTree.parse(folder / f"{code}.svg")
                with self.assertRaises(ValueError):
                    stage_case(ROOT, docs, exam, "# Missing case", codes)

    def test_keep_unpublished_and_cross_exam_episodes_out(self):
        item = ["dp-900-data-decisions/part-01", "Lesson", "Example", "Learn"]
        with self.assertRaises(ValueError):
            episode(ROOT, "AB-100", item, set(PUBLIC_DOCUMENTS))
        with self.assertRaises(ValueError):
            episode(ROOT, "DP-900", item, set())
