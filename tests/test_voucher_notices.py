from datetime import date
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import prepare_site  # noqa: E402
from voucher_notices import load_notices, render_notices  # noqa: E402


class VoucherNoticeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.exams = {e["code"]: e for e in json.loads(
            (ROOT / "config/exams.json").read_text())["exams"]}
        cls.mapped = load_notices(ROOT, list(cls.exams.values()))

    def test_exact_exam_scope_and_restrictions(self):
        at = date(2026, 12, 31)
        def render(code):
            return render_notices(self.exams[code], self.mapped.get(code, []), as_of=at)
        self.assertIn("Partner-only", render("SC-500"))
        self.assertIn("confirm the issued voucher covers this exam", render("SC-500"))
        self.assertIn("Verified students only", render("GH-900"))
        self.assertIn("India-based", render("GOOGLE-PROFESSIONAL-AGENTIC-ARCHITECT"))
        self.assertIn("stock unverified", render("DP-900"))
        self.assertIn("50% off", render("MONGODB-ASSOCIATE-ATLAS-ADMINISTRATOR"))
        self.assertNotIn("free exam attempt", render("NSE-1-CYBERSECURITY"))
        self.assertNotIn("voucher-notice", render("AB-900"))
        self.assertNotIn("voucher-notice", render("PL-400"))

    def test_deadline_inclusive_and_stale_evidence(self):
        sap = self.exams["SAP-JSD"]
        rows = self.mapped["SAP-JSD"]
        self.assertIn("existing C_JSD voucher holders only", render_notices(sap, rows, as_of=date(2026, 12, 31)))
        self.assertIn("no new claim advertised", render_notices(sap, rows, as_of=date(2027, 1, 1)))
        self.assertNotIn("C_DEVJS", self.mapped)
        fresh = [{**row, "checked_on": "2027-01-01"} for row in rows]
        self.assertIn("January 31", render_notices(sap, fresh, as_of=date(2027, 1, 31)))
        self.assertEqual("", render_notices(sap, fresh, as_of=date(2027, 2, 1)))
        r = self.mapped["SC-500"]
        self.assertEqual("", render_notices(self.exams["SC-500"], r, as_of=date(2027, 2, 1)))
        self.assertEqual("", render_notices(self.exams["SC-500"], r, as_of=date(2026, 12, 30)))
        self.assertEqual("", render_notices({**self.exams["SC-500"], "status": "retired"}, r,
                                             as_of=date(2026, 12, 31)))

    def test_note_at_top_preserves_source_and_knowledge_checks(self):
        exam = self.exams["AB-100"]
        original = (ROOT / exam["guide_path"]).read_text()
        notice = render_notices(exam, self.mapped["AB-100"], as_of=date(2026, 12, 31))
        with patch.object(prepare_site, "render_notices", return_value=notice):
            rendered = prepare_site.prepare_guide_markdown(original, exam, self.mapped["AB-100"])
        self.assertLess(rendered.index('class="admonition info voucher-notice"'), rendered.index("Study guide at a glance"))
        self.assertIn("https://skillupwithlevelup.com/cert-terms-and-conditions", notice)
        self.assertIn("../../docs/VOUCHER-OPPORTUNITIES/#microsoft-partner-certification-week", notice)
        self.assertEqual(34, rendered.count('??? question "Show answer for question '))
        self.assertNotIn("voucher-notice", original)

    def test_mapping_rejects_unlisted_source_or_unknown_exam(self):
        data = json.loads((ROOT / "config/voucher-notices.json").read_text())
        directory = (ROOT / "docs/VOUCHER-OPPORTUNITIES.md").read_text()
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "config").mkdir()
            (root / "docs").mkdir()
            (root / "docs/VOUCHER-OPPORTUNITIES.md").write_text(directory)
            f = root / "config/voucher-notices.json"
            row = data["offers"][0]
            for wrong in ({"exam_codes": ["NOT-A-REAL-EXAM"]}, {"source_url": "https://example.com/unlisted"},
                          {"directory_anchor": "not-in-directory"}):
                f.write_text(json.dumps({"schema_version": 1, "offers": [{**row, **wrong}]}))
                with self.assertRaises(ValueError):
                    load_notices(root, list(self.exams.values()))


if __name__ == "__main__":
    unittest.main()
