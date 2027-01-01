from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from guide_inventory import FLOOR, body_words, inventory, signals, next_step, depth_progress
from study_material import ROOT, read_json
from topic_lesson import load, verify


class LessonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = read_json(ROOT / "data/lessons/ab-100-autonomy.json")
        _, cls.unit, _, _, cls.duration, _ = load(cls.plan)
        cls.recording = {"mp3_sha256": cls.plan["audio_sha256"]}

    def test_changes_require_review(self):
        with self.assertRaisesRegex(ValueError, "Review"):
            verify(self.plan, dict(self.unit, summary="Changed"), self.recording, self.duration)
        with self.assertRaisesRegex(ValueError, "Review"):
            verify(self.plan, self.unit, {"mp3_sha256": "changed"}, self.duration)

    def test_cues_inside_chapter(self):
        for bad in (0, self.duration, float("nan")):
            plan = deepcopy(self.plan)
            plan["cue_seconds"][-1] = bad
            with self.assertRaisesRegex(ValueError, "cues"):
                verify(plan, self.unit, self.recording, self.duration)

    def test_reference_lists_do_not_inflate_body(self):
        self.assertEqual(body_words("---\nkey: value\n---\n[Two words](https://example.org)\n## Places to learn\nOther text"), 2)

    def test_section_signals_and_access(self):
        self.assertEqual(signals("## Hands-on labs\n### Worked example\n"), ["Example", "Lab"])
        self.assertEqual(next_step("active", "Review required", [], FLOOR, 0, False),
                         "Check public evidence")
        self.assertEqual(next_step("active", "Review required", [], FLOOR, 2, True),
                         "Compare exam versions")

    def test_depth_progress(self):
        html = depth_progress()
        ledger = read_json(ROOT / "data/short-guide-depth-progress.json")
        self.assertEqual(len(ledger["entries"]), 113)
        self.assertIn("of 113 candidates assessed", html)
        self.assertEqual(html.count("<tr>"), 114)
        self.assertIn('href="https://cterpening.github.io/certification-study-library/guides/', html)
        self.assertNotIn('href="../guides/', html)
        self.assertIn("source-limited", html)

    def test_every_catalog_entry(self):
        rows = inventory()
        exams = read_json(ROOT / "config/exams.json")["exams"]
        self.assertCountEqual((r["code"] for r in rows if r["review"] != "No guide"), (e["code"] for e in exams))
        seeds = read_json(ROOT / "config/certification-seeds.json")["certifications"]
        self.assertCountEqual((r["code"] for r in rows), (e["exam_code"] for e in seeds))
        self.assertTrue(any(r["reading"] == FLOOR for r in rows))
        self.assertTrue(any(r["code"] == "AB-100" and r["audio"] > 0 for r in rows))
