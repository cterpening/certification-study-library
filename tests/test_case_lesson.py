from pathlib import Path
import json
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from case_lesson import stage_case, write_index


class CaseLessonTests(unittest.TestCase):
    def test_all_lessons_match_and_publish(self):
        exams = json.loads((ROOT / "config/exams.json").read_text())["exams"]
        lookup = {exam["code"]: exam for exam in exams}
        with TemporaryDirectory() as tmp:
            docs = Path(tmp)
            write_index(ROOT, docs, exams)
            folder = docs / "case-lessons"
            index = (folder / "index.md").read_text()
            for source in (ROOT / "data/case-lessons").glob("*.json"):
                code = source.stem
                exam = lookup[code]
                guide = (ROOT / exam["guide_path"]).read_text()
                page = stage_case(ROOT, docs, exam, guide)
                self.assertIn(f"{code}.mp3", index)
                self.assertIn(f"{code}.svg", index)
                self.assertEqual(page.count('id="listen-and-practice"'), 1)
                self.assertIn('href="#listen-and-practice"', page)
                self.assertTrue((folder / f"{code}.mp3").stat().st_size)
                ElementTree.parse(folder / f"{code}.svg")
                with self.assertRaises(ValueError):
                    stage_case(ROOT, docs, exam, "# Missing case")
