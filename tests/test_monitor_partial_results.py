from argparse import Namespace
from email.message import Message
from http.client import IncompleteRead
from pathlib import Path
import json
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError, URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_official_study_guides as objectives
import check_source_health as health
import monitor_retry
from objective_workflow_report import changes_body

OK_HTML = b"<html><head><title>New course</title></head></html>"


def http_error(code, retry_after=None):
    headers = Message()
    if retry_after is not None:
        headers["Retry-After"] = retry_after
    return HTTPError("https://example.com/exam", code, "fixture", headers, None)


def response(url, body=OK_HTML, *, remaining=0):
    obj = Mock(length=remaining)
    obj.__enter__ = Mock(return_value=obj)
    obj.__exit__ = Mock(return_value=False)
    obj.getcode.return_value = 200
    obj.geturl.return_value = url
    obj.headers = Message()
    obj.headers["Content-Type"] = "text/html"
    if isinstance(body, Exception):
        obj.read.side_effect = body
    else:
        obj.read.return_value = body
    return obj


class MonitorPartialResultsTests(unittest.TestCase):
    def test_retry_policy_leaves_permanent_and_long_server_delays_alone(self):
        for error, attempts in (
            (http_error(403), 1),
            (http_error(404), 1),
            (http_error(429, "120"), 1),
            (http_error(503, "Wed, 21 Oct 2030 07:28:00 GMT"), 1),
            (ValueError("invalid extract"), 1),
            (URLError(TimeoutError("timeout")), 2),
            (IncompleteRead(b"", 10), 2),
            (http_error(503, "2"), 2),
        ):
            with self.subTest(error=error), patch.object(monitor_retry, "sleep") as delay:
                operation = Mock(side_effect=error)
                with self.assertRaises(type(error)):
                    monitor_retry.retry_transient(operation)
                self.assertEqual(attempts, operation.call_count)
                self.assertEqual(attempts - 1, delay.call_count)

    def test_objective_cli_retains_candidates_reports_unchecked_and_stays_failed(self):
        base = "https://example.com/"
        codes = ["FAIL", "CHANGED", "RECOVERED"]
        rows = [
            {"code": code, "title": code, "guide_path": f"guides/{code}.md",
             "study_guide_url": base + code, "objective_adapter": "fixture"}
            for code in codes
        ]
        opened = []

        def open_fixture(req, **_kwargs):
            url = req.full_url
            opened.append(url)
            if url.endswith("FAIL"):
                return response(url, IncompleteRead(b"", 100))
            if url.endswith("RECOVERED") and opened.count(url) == 1:
                raise http_error(503)
            return response(url)

        with TemporaryDirectory() as directory:
            root = Path(directory)
            args = Namespace(config=root / "exams.json", vendor_config=root / "vendors.json",
                             write=True, snapshot_dir=root / "snapshots", exam_codes=None,
                             cohort=None, limitations_config=root / "limits.json",
                             report=root / "report.json", github_output=root / "outputs")
            args.snapshot_dir.mkdir()
            accepted = objectives.snapshot_path(args.snapshot_dir, "FAIL")
            accepted.write_text("Last verified objectives")
            with (
                patch.object(objectives, "parse_args", return_value=args),
                patch.object(objectives, "load_config", return_value=rows),
                patch.object(objectives, "open_public_https", side_effect=open_fixture),
                patch.dict(objectives.OBJECTIVE_ADAPTERS, {"fixture": (lambda _: "Current", lambda _: {})}),
                patch.object(monitor_retry, "sleep"),
                patch("builtins.print"),
            ):
                self.assertEqual(1, objectives.main())
            self.assertEqual([base + code for code in ["FAIL", "FAIL", "CHANGED", "RECOVERED", "RECOVERED"]], opened)
            self.assertEqual("Last verified objectives", accepted.read_text())
            self.assertEqual("Current", objectives.snapshot_path(args.snapshot_dir, "CHANGED").read_text())
            report = json.loads(args.report.read_text())
            self.assertEqual(["CHANGED", "RECOVERED"], report["changed"])
            self.assertEqual(["FAIL"], report["errors"])
            self.assertIn("changed=true", args.github_output.read_text())
            self.assertIn("errors=true", args.github_output.read_text())
            body = changes_body(report, base)
            self.assertIn("Could not check: **FAIL**", body)
            self.assertIn("- [ ] **CHANGED**", body)
            self.assertNotIn("- [ ] **FAIL**", body)

    def test_source_health_cli_retains_other_results_on_short_reads(self):
        base = "https://example.com/"
        sources = [
            {"id": code, "url": base + code, "last_checked": "2026-12-07"}
            for code in ["short-response", "good-source", "gone"]
        ]
        opener_calls = []

        def open_fixture(req, **_kwargs):
            url = req.full_url
            opener_calls.append(url)
            if url.endswith("short-response"):
                return response(url, b"<html>partial", remaining=32)
            if url.endswith("gone"):
                raise http_error(404)
            return response(url)

        with TemporaryDirectory() as directory:
            root = Path(directory)
            args = Namespace(catalog=root / "catalog.json", snapshot=root / "baseline.json",
                             only=[], max_workers=1, timeout=1, stale_days=90, write=False,
                             report=root / "report.json", markdown_report=root / "report.md",
                             github_output=root / "outputs")
            args.catalog.write_text(json.dumps({"sources": sources}))
            prior = {**sources[1], "status": "ok", "page_title": "Old course",
                     "final_url": sources[1]["url"], "duration_signals": [], "canonical_url": ""}
            args.snapshot.write_text(json.dumps({"sources": [prior]}))
            with (
                patch.object(health, "parse_args", return_value=args),
                patch.object(health, "open_public_https", side_effect=open_fixture),
                patch.object(monitor_retry, "sleep"),
                patch("builtins.print"),
            ):
                self.assertEqual(0, health.main())
            self.assertEqual(2, opener_calls.count(base + "short-response"))
            self.assertEqual(1, opener_calls.count(base + "good-source"))
            self.assertEqual(1, opener_calls.count(base + "gone"))
            report = json.loads(args.report.read_text())
            self.assertEqual(1, report["summary"]["changed"])
            self.assertEqual(2, report["summary"]["broken"])
            markdown = args.markdown_report.read_text()
            self.assertIn("Could not check / HTTP n/a", markdown)
            self.assertIn("Missing / HTTP 404", markdown)
            self.assertIn("good-source", markdown)
            self.assertIn("needs_review=true", args.github_output.read_text())
