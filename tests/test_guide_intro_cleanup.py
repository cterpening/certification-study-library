from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from guide_intro_cleanup import (VENDORS, clean_intro, intro_blocks, intro_digest,
                                 load_cleanup, split_intro)  # noqa: E402
import prepare_site  # noqa: E402


class GuideIntroCleanupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.exams = json.loads((ROOT / "config/exams.json").read_text())["exams"]
        cls.records = load_cleanup(ROOT, cls.exams)

    def test_exact_matched_originals_and_body_preserved(self):
        for exam in self.exams:
            if exam["code"] not in self.records:
                continue
            with self.subTest(exam=exam["code"]):
                raw = (ROOT / exam["guide_path"]).read_text()
                prefix, intro, body = split_intro(raw)
                rendered = clean_intro(raw, exam, self.records)
                if intro_digest(intro) != self.records[exam["code"]]["intro_sha256"]:
                    self.assertEqual(raw, rendered)
                    continue
                a, b, c = split_intro(rendered)
                self.assertEqual(prefix, a)
                self.assertEqual(body, c)
                flattened = b.replace("\n    ", "\n")
                for block in intro_blocks(intro):
                    self.assertIn(block, flattened)
                self.assertRegex(b, r"(?m)^> \*\*Independent AI-assisted resource")
                visible = b.split('??? note "Earlier review history and source records"', 1)[0]
                if exam.get("upcoming_change_status") == "scheduled":
                    dates = re.findall(r"January \d{1,2}, 2027", intro)
                    for dt in set(dates):
                        self.assertIn(dt, visible, "Scheduled effective date must remain visible")
                if exam.get("status") == "retired":
                    self.assertRegex(visible, r"(?i)retired|retirement|historical scope")
                self.assertNotEqual(raw, rendered)

    def test_fail_closed_for_changed_source_and_outside_vendor(self):
        raw = "# Example\n\n> **Independent AI-assisted resource.** Official source.\n\nOlder review.\n\n## Topics\n\nBody\n"
        _, intro, _ = split_intro(raw)
        record = {"intro_sha256": intro_digest(intro), "archive": [1],
                  "promote": [], "replacements": {}}
        exam = {"code": "GH-EXAMPLE", "vendor_id": "github"}
        self.assertIn('??? note "Earlier review history and source records"',
                      clean_intro(raw, exam, {exam["code"]: record}))
        changed = raw.replace("Older review.", "New upcoming change: January 1.")
        self.assertEqual(changed, clean_intro(changed, exam, {exam["code"]: record}))
        self.assertEqual(raw, clean_intro(raw, {**exam, "vendor_id": "aws"}, {exam["code"]: record}))

    def test_ab100_latest_scope_and_voucher_compatibility(self):
        exam = next(row for row in self.exams if row["code"] == "AB-100")
        raw = (ROOT / exam["guide_path"]).read_text()
        _, intro, _ = split_intro(raw)
        record = self.records.get("AB-100")
        if not record or intro_digest(intro) != record["intro_sha256"]:
            self.skipTest("AB-100 introduction revised; cleanup must be re-reviewed")
        clean = clean_intro(raw, exam, self.records)
        visible = clean.split('??? note "Earlier review history and source records"', 1)[0]
        self.assertIn("**Current English outline:** November 16, 2026.", visible)
        self.assertIn("**Next English outline — January 11, 2027:**", visible)
        self.assertIn("no tasks were added or removed", visible)
        self.assertIn("**Credential prerequisites, checked December 20, 2026.**", visible)
        self.assertNotIn("Historical bounded maintenance pilot", visible)
        self.assertIn("Historical bounded maintenance pilot", clean)
        prepared = prepare_site.prepare_guide_markdown(raw, exam, intro_cleanup=self.records)
        self.assertIn("Latest recorded blueprint check", prepared)
        self.assertIn(str(exam["blueprint_last_checked"]), prepared)
        self.assertIn(prepare_site.active_reading_estimate(raw), prepared)
        self.assertEqual(prepared.count('??? question "Show answer for question '),
                         prepare_site.prepare_guide_markdown(raw, exam).count(
                             '??? question "Show answer for question '))

    def test_untargeted_guides_unchanged(self):
        for exam in self.exams:
            if exam.get("vendor_id") in VENDORS:
                continue
            raw = (ROOT / exam["guide_path"]).read_text()
            self.assertEqual(raw, clean_intro(raw, exam, self.records))


if __name__ == "__main__":
    unittest.main()
