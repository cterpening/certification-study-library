import importlib.util
from pathlib import Path
import sys
import unittest
from unittest.mock import MagicMock, patch


ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import url_policy  # noqa: E402


SCRIPT = ROOT / "scripts" / "check_official_study_guides.py"
SPEC = importlib.util.spec_from_file_location("objective_monitor", SCRIPT)
monitor = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(monitor)


class ProviderOutlineTests(unittest.TestCase):
    def test_atlassian_escaped_exam_topics_and_lifecycle_are_fingerprinted(self):
        body = ('<title>Earn exam certification | Learning - Atlassian Community</title>'
                '<p>Exam details</p><p>This exam will be retired in January 2027.</p>'
                '<script>{\\"examTopics\\":[\\"Access - 25%\\",\\"Policies - 75%\\"]}</script>')
        outline = monitor.provider_outline(body)
        self.assertIn("Access - 25%", outline)
        self.assertIn("This exam will be retired in January 2027.", outline)
        self.assertTrue(monitor.provider_status(body)["upcoming_announcements"])
        self.assertNotEqual(monitor.provider_objectives(body),
                            monitor.provider_objectives(body.replace("25%", "26%")))
        with self.assertRaises(ValueError):
            monitor.provider_objectives(body.replace("examTopics", "other"))

    def test_veeam_security_page_tracks_prerequisite_and_title(self):
        body = ("<title>Get Veeam Certified Now!</title>"
                "<p>Veeam Certified Security Expert</p>"
                "<p>The VMCSE certification demonstrates advanced security skills.</p>"
                "<p>Step 1. Hold the VMCE+ certification and attend the Enterprise Data Security training</p>"
                "<p>Step 2. Schedule your exam</p>")
        self.assertTrue(any("Enterprise Data Security" in line
                            for line in monitor.provider_outline(body)))
        self.assertNotEqual(monitor.provider_objectives(body),
                            monitor.provider_objectives(body.replace("VMCE+", "VMCA")))

    def test_public_scope_ignores_footer_but_requires_end_marker(self):
        html = "<title>Infrastructure</title><p>Knowledge Objectives</p>" + "".join(
            f"<p>Area {i}</p>" for i in range(4)
        ) + "<p>Related Courses</p>"
        original = monitor.provider_objectives(html)
        self.assertEqual(original, monitor.provider_objectives(html + "<p>Footer</p>"))
        self.assertNotEqual(original, monitor.provider_objectives(html.replace("Area 2", "New")))
        with self.assertRaises(ValueError):
            monitor.provider_objectives(html.replace("Related Courses", "Changed"))
        with self.assertRaises(ValueError):
            monitor.provider_objectives("<title>University</title><p>Cookie Settings</p>")

    def test_panw_navigation_does_not_mask_objectives_or_audience(self):
        body = ("<p>Level:</p><p>Specialist</p><p>Format:</p><p>Certification</p>"
                "<p>Objectives</p><p>Target Audience</p><p>Recommended Prerequisites</p>"
                "<p>Objectives</p><p>Administer access</p><p>Target Audience</p><p>Operators</p>")
        self.assertIn("Administer access", monitor.extract_palo_alto_networks_objectives(body))
        self.assertIn("Target Audience: Operators",
                      monitor.extract_palo_alto_networks_status(body)["skills_versions"])

    def test_elastic_topics_change_and_missing_payload(self):
        body = ('<title>Elastic Certified Engineer Exam</title>'
                '<script>{"topics":"<p>Data Management</p><p>Mapping</p>"}</script>')
        self.assertNotEqual(monitor.provider_objectives(body),
                            monitor.provider_objectives(body.replace("Mapping", "Indexing")))
        with self.assertRaises(ValueError):
            monitor.provider_objectives(body.replace("topics", "other"))

    def test_jira_embedded_weights_and_notice(self):
        html = ('<title>Jira Administration for Cloud</title><p>Exam details</p>'
                '<p>A new version is coming</p><p>Open full exam details</p>'
                '<script>{"examTopics":["Permissions 25%-30%"]}</script>')
        self.assertTrue(monitor.provider_status(html)["upcoming_announcements"])
        self.assertNotEqual(monitor.provider_objectives(html),
                            monitor.provider_objectives(html.replace("25%", "24%")))
        with self.assertRaises(ValueError):
            monitor.provider_objectives(html.replace("examTopics", "absent"))


class ExamPdfTests(unittest.TestCase):
    def test_scanned_blueprint_is_sensitive_to_page_changes(self):
        a = monitor.scanned_blueprint(b"%PDF-1.7 first %%EOF")
        b = monitor.scanned_blueprint(b"%PDF-1.7 second %%EOF")
        self.assertNotEqual(monitor.pdf_objectives(a), monitor.pdf_objectives(b))
        with self.assertRaises(ValueError):
            monitor.scanned_blueprint(b"%PDF-1.7 truncated")

    def test_partner_guide_change_requires_scope_review(self):
        first = monitor.scanned_blueprint(b"%PDF-1.7 first %%EOF", "Claude partner")
        second = monitor.scanned_blueprint(b"%PDF-1.7 second %%EOF", "Claude partner")
        self.assertNotEqual(monitor.pdf_objectives(first), monitor.pdf_objectives(second))
        self.assertEqual(monitor.pdf_status(first)["unit"], "Document")

    def test_reject_login_and_incomplete_documents(self):
        with self.assertRaises(ValueError):
            monitor.read_exam_pdf(b"<html>Login</html>")
        with self.assertRaises(ValueError):
            monitor.pdf_objectives("VMware Exam without objectives")

    def test_objective_text_and_edition_changes(self):
        text = "VMware Exam 2026 Objective 2.1 compute Objective 2.2 storage"
        self.assertEqual(monitor.pdf_objectives(text), monitor.pdf_objectives(text.replace(" ", "  ")))
        self.assertNotEqual(monitor.pdf_objectives(text), monitor.pdf_objectives(text.replace("compute", "network")))
        self.assertNotEqual(monitor.pdf_status(text), monitor.pdf_status(text.replace("2026", "2027")))
        self.assertTrue(monitor.pdf_objectives("Citrix Domains Covered by the Test Module 1: Access").startswith("Module 1 "))


def hashicorp_review_html(heading: str, terraform: bool) -> str:
    # The current site puts the product comparison before the objective table.
    comparison = """
      <h2>Content differences between the 003 and 004 exams</h2>
      <ul><li>4f: comparison text, not an objective row</li>
          <li>Tests on Terraform version 1.12</li></ul>
      <h2>Exam content list</h2>
    """ if terraform else ""
    ids = ["1", "1a", "1b", "1c", "1d", "2", "2a", "2b", "2c", "2d"]
    rows = "".join(
        f"<tr><td><strong>{item}</strong></td>"
        f"<td>Task <code>{item}</code> &amp; context</td>"
        f"<td><a href='/docs'>Extra reading</a><br/><a href='/other'>Another</a></td>"
        f"<td><a href='/learn'>Practice tutorial</a></td></tr>"
        for item in ids
    )
    return f"""<html><body><nav>Exam content list</nav><main>
      <header><h1>{heading}</h1></header>
      <p>Introductory material and a sample <code>1a</code> identifier.</p>
      {comparison}
      <table><tr><th>Metadata</th></tr><tr><td>Ignore me</td></tr></table>
      <div><table><thead><tr><th></th><th><strong>Exam objective and sub-topics</strong></th>
        <th>Documentation</th><th>Tutorials</th></tr></thead>
        <tbody>{rows}</tbody></table></div>
      <p>* API was added to objective 5g in 2025.</p>
      <h2>Continue studying</h2><p>This exam will retire on December 1, 2030.</p>
      </main><footer>{heading}</footer></body></html>"""


class ObjectiveExtractionTests(unittest.TestCase):
    def test_ncp_aio_cards_and_performance_section(self) -> None:
        def card(name: str, weight: int, caption: str, topic: str) -> str:
            return (f'<h3 data-verticalnav-customtitle="{name}: {weight}%" id="domain">{name}</h3>'
                    f"<p>Overview of {name}.</p><h4>{caption} Potential Exam Topics:</h4>"
                    f"<ul><li>{topic}</li></ul><p><strong>{weight}%</strong><br><strong>Exam Weight</strong></p>"
                    "<h4><button>Recommended Training and Suggested Reading:</button></h4><p>Extra resources</p>")
        domains = ("Install and Deploy", "Administration", "Workload Management", "Troubleshooting and Optimization")
        weights = (31, 23, 23, 23)
        tasks = ("Deploy a container.", "Configure a quota.", "Inspect a queue.", "Diagnose storage.")
        body = ("<p>NVIDIA-Certified Professional</p><h1>NVIDIA AI Operations Certification Exam</h1>"
                "<p>(NCP-AIO)</p><h2>Certification Exam Details</h2><p>Duration: 120 minutes</p>"
                "<p>Price: $500</p><p>Number of questions: 30</p><p>Hands-on lab: Yes</p>"
                "<p>Scoring: Pass/Fail</p><p>Language: English</p><h2>Exam Structure</h2>"
                "<p>The multiple-choice and performance-based sections each count 50%.</p>"
                "<p>The lab has three challenges in a live virtual machine.</p>"
                "<h2>Certification Learning Path</h2><p>Training recommendation</p>"
                "<h2>NCP-AIO Exam Preparation Topics, Recommended Training and Reading</h2>"
                + "<ul>" + "".join(f"<li>{d}</li>" for d in domains) + "</ul>"
                + "".join(card(name, weight, name if i < 3 else domains[0], task)
                          for i, (name, weight, task) in enumerate(zip(domains, weights, tasks)))
                + "<h2>Practice Questions</h2><p>Outside objective scope</p><h2>Get Certified</h2>")
        objectives = monitor.extract_nvidia_objectives(body)
        self.assertTrue(objectives.endswith("Troubleshooting and Optimization\n23%\nDiagnose storage.\n"))
        self.assertNotIn("Extra resources", objectives)
        self.assertNotIn("Outside objective scope", objectives)
        details = monitor.extract_nvidia_status(body)["skills_versions"]
        self.assertIn("The multiple-choice and performance-based sections each count 50%.", details)
        self.assertIn("The lab has three challenges in a live virtual machine.", details)
        self.assertNotIn("Training recommendation", details)
        revised = body.replace("Number of questions: 30", "Multiple-choice section: 30 questions")
        revised = revised.replace("Hands-on lab: Yes", "Hands-on lab section: 3 problems")
        revised = revised.replace("Scoring: Pass/Fail", "Scoring: Pass/Fail each section")
        details = monitor.extract_nvidia_status(revised)["skills_versions"]
        self.assertIn("Multiple-choice section: 30 questions", details)
        self.assertIn("Hands-on lab section: 3 problems", details)
        self.assertIn("Scoring: Pass/Fail each section", details)
        for broken in (
            body.replace('data-verticalnav-customtitle="Workload Management: 23%"', 'data-verticalnav-customtitle="Workload Management: 24%"'),
            body.replace("Administration Potential Exam Topics:", "Unknown Potential Exam Topics:"),
            body.replace("Diagnose storage.", ""),
            body.replace("<h2>Practice Questions</h2>", ""),
        ):
            with self.subTest(broken=broken[-30:]), self.assertRaises(ValueError):
                monitor.extract_nvidia_objectives(broken)
        with self.assertRaises(ValueError):
            monitor.extract_nvidia_status(body.replace("Exam Structure</h2>", "Other</h2>"))

    def test_extracts_named_nvidia_potential_topics_and_limits(self) -> None:
        code = "NCA-AIIO"
        title = f"{code} Exam Preparation Topics and Recommended Reading"
        def card(domain: str, weight: int, topics: list[str]) -> str:
            items = "".join(f"<li>{topic}</li>" for topic in topics)
            return (f'<h3 data-verticalnav-customtitle="{domain}: {weight}%">{domain}</h3>'
                    f"<p>Overview of {domain}.</p>"
                    f"<h4>{domain} Potential Exam Topics:</h4><ul>{items}</ul>"
                    f"<p><strong>{weight}%</strong><br><strong>Exam Weight</strong></p>"
                    f"<h4><button>Recommended Training and Suggested Reading on {domain}:</button></h4>"
                    "<p>Suggested Reading</p><a href='/reading'>Unrelated resource</a>")
        body = ("<p>NVIDIA-Certified Associate</p><h1>AI Infrastructure and Operations</h1>"
                f"<p>({code})</p><h2>{title}</h2>"
                "<ul><li>Essential AI Knowledge</li><li>AI Infrastructure</li><li>AI Operations</li></ul>"
                + card("Essential AI Knowledge", 38, ["Explain the stack.", "Compare compute."])
                + card("AI Infrastructure", 40, ["Choose hardware.", "Plan capacity."])
                + card("AI Operations", 22, ["Describe monitoring.", "Choose metrics."])
                + "<h2>Practice Questions</h2><p>Outside objective text.</p><h2>Get Certified</h2>")
        wrong_heading = body.replace(">Essential AI Knowledge</h3>", ">Different domain</h3>")
        with self.assertRaisesRegex(ValueError, "incomplete"):
            monitor.extract_nvidia_objectives(wrong_heading)
        result = monitor.extract_nvidia_objectives(body)
        self.assertIn("Essential AI Knowledge\n38%\nExplain the stack.", result)
        self.assertIn("AI Infrastructure\n40%\nChoose hardware.", result)
        self.assertTrue(result.endswith("AI Operations\n22%\nDescribe monitoring.\nChoose metrics.\n"))
        for unwanted in ("Suggested Reading", "Unrelated resource", "Outside objective", "Overview of"):
            self.assertNotIn(unwanted, result)
        for broken in (
            body.replace("AI Infrastructure Potential Exam Topics:", "Unknown Potential Exam Topics:"),
            body.replace("AI Operations Potential Exam Topics:", "Exam Topics:"),
            body.replace("<li>Choose hardware.</li><li>Plan capacity.</li>", ""),
            body.replace("<strong>22%</strong>","<strong>21%</strong>"),
            body.replace("<strong>Exam Weight</strong>",""),
        ):
            with self.subTest(broken=broken[-70:]), self.assertRaisesRegex(ValueError, "incomplete"):
                monitor.extract_nvidia_objectives(broken)

    def test_aws_pdf_objectives_require_manual_review(self) -> None:
        with self.assertRaisesRegex(ValueError, "PDF objectives require manual review"):
            monitor.extract_aws_objectives("%PDF-1.7\n")

    def test_fetch_rejects_unsafe_url_before_opening(self) -> None:
        with patch.object(monitor, "open_public_https") as opener:
            for url in (
                "http://example.com/objectives",
                "file:///tmp/objectives",
                "https://localhost/objectives",
                "https://127.0.0.1/objectives",
                "https://user:password@example.com/objectives",
            ):
                with self.subTest(url=url), self.assertRaises(ValueError):
                    monitor.fetch(url)
            opener.assert_not_called()

    def test_fetch_rejects_cross_host_redirect(self) -> None:
        response = MagicMock()
        response.geturl.return_value = "https://unapproved.example/objectives"
        with self.assertRaisesRegex(ValueError, "host is not approved"):
            url_policy.open_public_https(
                "https://example.com/objectives",
                timeout=2.0,
                opener=lambda *_args, **_kwargs: response,
                allowed_redirect_hosts={"example.com"},
            )
        response.close.assert_called_once_with()

    def test_extracts_microsoft_office_assessed_skills(self) -> None:
        body = """
        <html><body><main>
          <h1>Exam MO-110: Microsoft Word (Microsoft 365 Apps)</h1>
          <p>You will have 50 minutes to complete this assessment.</p>
          <h2>Assessed on this exam</h2>
          <p>Manage documents (20–25%)</p>
          <p>Format text (20–25%)</p>
          <p>Manage tables (20–25%)</p>
          <p>Create references (5–10%)</p>
          <h2>Need accommodations?</h2><p>Do not include this.</p>
          <p>Retirement date:</p><p>none</p>
        </main></body></html>
        """
        objectives = monitor.extract_microsoft_office_objectives(body)
        status = monitor.extract_microsoft_office_status(body)
        self.assertIn("Manage documents (20–25%)", objectives)
        self.assertNotIn("Do not include this", objectives)
        self.assertIn("Retirement date: none", status["skills_versions"])

    def test_role_based_mos_requires_outline_and_scheduling_without_inferred_duration(self) -> None:
        body = """
        <h1>Microsoft Office Specialist: Excel for Operational Management Associate</h1>
        <h2>Assessed on this exam</h2><p>Data Management</p>
        <p>Schedule exam</p><a>Exam MO-240 skills outline</a>
        """
        status = monitor.extract_microsoft_office_status(body)
        self.assertIn("Exam MO-240 skills outline", status["skills_versions"])
        self.assertNotIn("minutes", str(status))
        for required in ("Schedule exam", "Exam MO-240 skills outline", "Assessed on this exam"):
            with self.assertRaises(ValueError):
                monitor.extract_microsoft_office_status(body.replace(required, ""))

    def test_extracts_ibm_machine_readable_objectives(self) -> None:
        import json

        body = json.dumps(
            {
                "EXAM_SERIES_CODE": "C1000-999",
                "EXAM_TITLE": "Example",
                "EXAM_STATUS": "Live",
                "EXAM_NUMBER_OF_QUESTIONS": 40,
                "EXAM_NUMBER_OF_QUESTIONS_TO_PASS": 28,
                "EXAM_TIME_LIMIT": 60,
                "LAST_MODIFIED_BY_DATE": "2026-08-20 00:00:00",
                "OBJECTIVES": [
                    {
                        "EXAM_OBJECTIVE_TITLE": "Plan",
                        "PERCENTAGE_OF_OBJECTIVE_QUESTIONS": "40",
                        "EXAM_OBJECTIVE_DESCRIPTION": "<ul><li>Choose a design</li></ul>",
                    },
                    {
                        "EXAM_OBJECTIVE_TITLE": "Build",
                        "PERCENTAGE_OF_OBJECTIVE_QUESTIONS": "60",
                        "EXAM_OBJECTIVE_DESCRIPTION": "<ul><li>Verify a deployment</li></ul>",
                    },
                ],
            }
        )
        objectives = monitor.extract_ibm_certification_objectives(body)
        status = monitor.extract_ibm_certification_status(body)
        self.assertIn("Plan (40%)", objectives)
        self.assertIn("- Choose a design", objectives)
        self.assertEqual(
            ["Exam C1000-999; status Live; last modified 2026-08-20"],
            status["skills_versions"],
        )

    def test_extracts_oracle_learning_path_exam_and_skills(self) -> None:
        import json

        payload = {
            "id": "138845",
            "name": "Become a Java SE 21 Developer",
            "description": (
                "<p>Upon completion of this Learning Path:</p><ul>"
                "<li>Gain proficiency with classes and records</li>"
                "<li>Use inheritance and generics</li>"
                "<li>Handle values and dates</li>"
                "<li>Control program flow and exceptions</li>"
                "<li>Work with streams, collections, concurrency, and I/O</li>"
                "<li>Use modules and package code</li></ul>"
                "<p>This course is intended for Java developers.</p>"
            ),
            "totalDuration": "40",
            "containerChildren": [
                {
                    "name": "Java SE 21 Developer Professional (1Z0-830)",
                    "examSeriesCode": "1Z0-830",
                    "duration": "7200",
                }
            ],
        }
        page = "var globalLpData =" + json.dumps(payload) + ";"
        objectives = monitor.extract_oracle_learning_path_objectives(page)
        status = monitor.extract_oracle_learning_path_status(page)
        self.assertIn("Exam: 1Z0-830", objectives)
        self.assertIn("Use modules and package code", objectives)
        self.assertIn("Duration: 120 minutes", status["skills_versions"])

    def test_extracts_current_oracle_mylearn_json(self) -> None:
        import json

        payload = {
            "lpPageData": {
                "id": "163541",
                "name": "Become an OCI Foundations Associate (2026)",
                "description": (
                    "<p>Skills you will learn:</p><ul>"
                    "<li>Fundamentals and identity</li>"
                    "<li>Networking and compute</li>"
                    "<li>Storage and security</li></ul>"
                    "<p>This Learning Path prepares you for certification.</p>"
                ),
                "totalDuration": "7",
                "containerChildren": [
                    {
                        "name": (
                            "Oracle Cloud Infrastructure Foundations Associate "
                            "(1Z0-1085-26) - NEW"
                        ),
                        "typeId": "19",
                        "duration": "3600",
                    }
                ],
            }
        }
        body = json.dumps(payload)

        objectives = monitor.extract_oracle_learning_path_objectives(body)
        status = monitor.extract_oracle_learning_path_status(body)

        self.assertIn("Exam: 1Z0-1085-26", objectives)
        self.assertIn("Storage and security", objectives)
        self.assertIn("Duration: 60 minutes", status["skills_versions"])
        self.assertIn("Learning path duration: 7 hours", status["skills_versions"])

    def test_monitor_skips_retired_exam_with_removed_blueprint(self) -> None:
        import json
        from tempfile import TemporaryDirectory
        from unittest.mock import patch

        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            config = root / "exams.json"
            vendors = root / "vendors.json"
            config.write_text(
                json.dumps(
                    {
                        "exams": [
                            {
                                "code": "OLD-C01",
                                "vendor_id": "example",
                                "title": "Retired example",
                                "status": "retired",
                                "study_guide_url": "https://example.test/removed",
                                "guide_path": "guides/old.md",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            vendors.write_text(
                json.dumps(
                    {
                        "vendors": [
                            {
                                "id": "example",
                                "objective_adapter": "microsoft-learn",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )

            with patch.object(
                monitor, "fetch", side_effect=AssertionError("must not fetch")
            ):
                result = monitor.monitor(
                    config, root / "snapshots", False, vendors
                )

            self.assertEqual([], result["results"])
            self.assertEqual([], result["changed"])
            self.assertEqual([], result["errors"])

    def test_monitor_filters_to_selected_exam_codes_before_fetch(self) -> None:
        from unittest.mock import patch

        configured = [{"code": "SKIP-C01", "status": "active"}]
        with patch.object(monitor, "load_config", return_value=configured), patch.object(
            monitor, "fetch", side_effect=AssertionError("must not fetch")
        ):
            result = monitor.monitor(
                Path("exams.json"),
                Path("snapshots"),
                False,
                Path("vendors.json"),
                {"ONLY-C01"},
            )

        self.assertEqual([], result["results"])

    def test_four_cohorts_cover_active_exams_once_and_do_not_shift_with_order(self) -> None:
        configured = [
            {"code": f"EX-{number:03d}", "vendor_id": "example", "status": "active"}
            for number in range(32)
        ] + [{"code": "OLD-001", "vendor_id": "example", "status": "retired"}]
        cohorts = [monitor.cohort_codes(configured, number) for number in range(1, 5)]
        self.assertEqual({row["code"] for row in configured[:-1]}, set.union(*cohorts))
        self.assertEqual(sum(map(len, cohorts)), len(configured) - 1)
        self.assertEqual(cohorts, [
            monitor.cohort_codes(list(reversed(configured)), number)
            for number in range(1, 5)
        ])
        with self.assertRaises(ValueError):
            monitor.cohort_codes(configured, 5)

    def test_monitor_separates_exact_reviewed_limitation_from_new_error(self) -> None:
        import json
        from tempfile import TemporaryDirectory

        configured = [
            {
                "code": "EXAMPLE-C01",
                "vendor_id": "example",
                "title": "Example certification",
                "status": "active",
                "study_guide_url": "https://example.test/objectives",
                "guide_path": "guides/example.md",
                "objective_adapter": "microsoft-learn",
            }
        ]
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            limitations = root / "limitations.json"
            limitations.write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "limitations": [
                            {
                                "codes": ["EXAMPLE-C01"],
                                "expected_error": "ValueError: Could not find a skills-measured section",
                                "reason": "The reviewed page is client-rendered.",
                                "review_route": "docs/SOURCE-FRESHNESS.md",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            with patch.object(monitor, "load_config", return_value=configured), patch.object(
                monitor, "fetch", return_value="<html><p>No objectives</p></html>"
            ):
                result = monitor.monitor(
                    Path("exams.json"),
                    root / "snapshots",
                    False,
                    Path("vendors.json"),
                    limitations_config=limitations,
                )

            self.assertEqual([], result["errors"])
            self.assertEqual(["EXAMPLE-C01"], result["manual_review"])
            self.assertEqual("manual-review", result["results"][0]["status"])

            data = json.loads(limitations.read_text(encoding="utf-8"))
            data["limitations"][0]["expected_error"] = "ValueError: A different failure"
            limitations.write_text(json.dumps(data), encoding="utf-8")
            with patch.object(monitor, "load_config", return_value=configured), patch.object(
                monitor, "fetch", return_value="<html><p>No objectives</p></html>"
            ):
                changed_error = monitor.monitor(
                    Path("exams.json"),
                    root / "snapshots",
                    False,
                    Path("vendors.json"),
                    limitations_config=limitations,
                )

            self.assertEqual(["EXAMPLE-C01"], changed_error["errors"])
            self.assertEqual([], changed_error["manual_review"])

    def test_valid_change_survives_short_learn_and_incomplete_python_pages(self) -> None:
        from tempfile import TemporaryDirectory
        from objective_workflow_report import changes_body

        codes = {"AZ-104", "PCAP-31-03", "AZ-400"}
        config = ROOT / "config/exams.json"
        vendors = ROOT / "data/vendors.json"
        exams = monitor.load_config(config, vendors)
        pages = {
            "AZ-104": "<h2>Skills measured as of July 1, 2026</h2><p>Truncated</p>",
            "PCAP-31-03": "<h1>Course catalog</h1><p>No syllabus available</p>",
            "AZ-400": "<h2>Skills measured as of July 27, 2026</h2>"
            + "".join(f"<p>Delivery objective {i}</p>" for i in range(12)),
        }
        responses = {e["study_guide_url"]: pages[e["code"]] for e in exams if e["code"] in codes}
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            for code in codes:
                monitor.snapshot_path(root, code).write_text("accepted", encoding="utf-8")
                monitor.status_snapshot_path(root, code).write_text("{}", encoding="utf-8")
            with patch.object(monitor, "fetch", side_effect=responses.__getitem__):
                report = monitor.monitor(config, root, True, vendors, exam_codes=codes)
            self.assertEqual(["AZ-400"], report["changed"])
            self.assertEqual({"AZ-104", "PCAP-31-03"}, set(report["errors"]))
            for code in report["errors"]:
                self.assertEqual("accepted", monitor.snapshot_path(root, code).read_text(encoding="utf-8"))
                self.assertEqual("{}", monitor.status_snapshot_path(root, code).read_text(encoding="utf-8"))
            output = root / "outputs"
            monitor.write_github_outputs(report, output)
            flags = output.read_text(encoding="utf-8").splitlines()
            self.assertIn("changed=true", flags)
            self.assertIn("errors=true", flags)
            body = changes_body(report, "https://example.test/run")
            self.assertIn("Coverage is partial", body)
            self.assertIn("- [ ] **AZ-400**", body)
            self.assertEqual(1, body.count("- [ ]"))

    def test_extracts_skills_section_and_omits_study_resources(self) -> None:
        body = """
        <html><body><main>
          <p>Review the skills measured as of August 7, 2026</p>
          <p>Change log</p>
          <h2>Skills measured as of August 7, 2026</h2>
          <h3>Skills at a glance</h3>
          <ul>
            <li>Use GitHub Copilot responsibly (15–20%)</li>
            <li>Use GitHub Copilot features (25–30%)</li>
            <li>Understand data and architecture (10–15%)</li>
            <li>Apply prompt engineering (10–15%)</li>
            <li>Improve productivity (10–15%)</li>
            <li>Configure privacy and safeguards (10–15%)</li>
          </ul>
          <h3>Use GitHub Copilot responsibly</h3>
          <p>Document releases with change logs and readmes.</p>
          <p>Describe risks and limitations.</p>
          <p>Validate AI output.</p>
          <h2>Study resources</h2><p>Do not include this text.</p>
        </main></body></html>
        """
        result = monitor.extract_skills_section(body)
        self.assertIn("Skills measured as of August 7, 2026", result)
        self.assertIn("Validate AI output.", result)
        self.assertIn("Document releases with change logs and readmes.", result)
        self.assertNotIn("Review the skills measured", result)
        self.assertEqual(
            monitor.extract_exam_status(body)["skills_versions"],
            ["Skills measured as of August 7, 2026"],
        )
        self.assertNotIn("Do not include this text", result)

    def test_ignores_script_and_repeated_lines(self) -> None:
        rows = "".join(f"<li>Objective {number}</li>" for number in range(1, 11))
        body = f"""
        <html><body><script>Skills measured as of fake</script>
        <h2>Skills at a glance</h2><p>Objective 1</p><p>Objective 1</p>
        {rows}<h2>Change log</h2></body></html>
        """
        result = monitor.extract_skills_section(body)
        self.assertNotIn("fake", result)
        self.assertNotIn("Objective 1\nObjective 1", result)

    def test_short_or_missing_section_fails_closed(self) -> None:
        with self.assertRaises(ValueError):
            monitor.extract_skills_section("<html><p>No objectives</p></html>")

    def test_extracts_future_update_announcement_separately(self) -> None:
        body = """
        <html><body><main>
          <p>This exam will be updated on October 15, 2026.</p>
          <h2>Skills measured as of August 2026</h2>
          <ul><li>Objective group</li></ul>
        </main></body></html>
        """
        status = monitor.extract_exam_status(body)
        self.assertEqual(
            ["Skills measured as of August 2026"], status["skills_versions"]
        )
        self.assertEqual(
            ["This exam will be updated on October 15, 2026."],
            status["upcoming_announcements"],
        )

    def test_undated_exam_uses_page_update_only_as_freshness_evidence(self) -> None:
        body = """
        <html><body><main>
          <h2>Skills measured</h2>
          <h3>Audience profile</h3>
          <p>Candidate description.</p>
          <h3>Skills at a glance</h3>
          <p>Plan a solution (30-35%)</p>
          <p>Build a solution (40-45%)</p>
          <p>Test a solution (20-25%)</p>
          <h3>Plan a solution (30-35%)</h3>
          <p>Plan identity.</p><p>Plan security.</p><p>Plan deployment.</p>
          <h2>Study resources</h2>
          <h2>Last updated on</h2><p>2026-04-21</p>
        </main></body></html>
        """

        status = monitor.extract_exam_status(body)

        self.assertEqual(
            [
                "Skills measured (official page last updated 2026-04-21; "
                "no skills effective date published)"
            ],
            status["skills_versions"],
        )
        self.assertEqual([], status["upcoming_announcements"])

    def test_oracle_outcomes_exclude_promotion_and_audience(self) -> None:
        description = (
            "<p>Welcome</p><h2>Upon completion of this Learning Path, you will be able to</h2>"
            "<p>Write classes</p><p>Use modules</p><p>Handle exceptions</p>"
            "<p>This course is intended for those who:</p><p>Know Java</p>"
        )
        self.assertEqual(monitor.oracle_scope_lines({"description": description}),
                         ["Write classes", "Use modules", "Handle exceptions"])

    def test_existing_uppercase_baseline_on_case_sensitive_runner(self) -> None:
        directory = Path("snapshots")
        legacy = directory / "COF-C03-official-objectives.txt"
        with patch.object(Path, "exists", return_value=False), patch.object(
            Path, "is_file", autospec=True, side_effect=lambda p: p.name == legacy.name
        ):
            self.assertEqual(monitor.snapshot_path(directory, "COF-C03").name, legacy.name)
            self.assertEqual(monitor.snapshot_path(directory, "AZ-900").name,
                             "az-900-official-objectives.txt")

    def test_dated_skills_at_a_glance(self) -> None:
        heading = "Skills at a glance as of January 2026"
        body = "<p>See skills at a glance</p><h2>" + heading + "</h2>"
        body += "".join(f"<p>Task {n}</p>" for n in range(12))
        body += "<h2>Change log</h2><p>Older version</p>"
        expected = [heading, *(f"Task {n}" for n in range(12))]
        self.assertEqual(monitor.extract_skills_section(body).splitlines(), expected)

    def test_extracts_cisco_exam_baseline_and_status(self) -> None:
        body = """
        <html><body><main>
          <p>200-301 CCNA - Cisco</p><p>Ask Cisco</p>
          <h1>200-301 CCNA</h1><h2>Cisco Certified Network Associate</h2>
          <h2>Overview</h2>
          <p>Implementing and Administering Cisco Solutions (200-301 CCNA)
          v1.1 is a 120-minute exam.</p>
          <p>Network fundamentals</p><p>Network access</p>
          <p>IP connectivity</p><p>IP services</p>
          <p>Security fundamentals</p><p>Automation and programmability</p>
          <h3>Languages</h3><p>English, Japanese</p>
          <h3>Duration</h3><p>120 minutes</p>
          <h3>Price</h3><p>$US300</p>
          <h2>Prepare for your exam</h2><p>Cisco U. learning path</p>
          <h2>12 Days of Learning</h2><p>Sign up today</p>
          <h2>Get the most from your learning journey</h2>
          <p>Do not include this text.</p>
        </main></body></html>
        """

        objectives = monitor.extract_cisco_objectives(body)
        status = monitor.extract_cisco_status(body)

        self.assertTrue(objectives.startswith("200-301 CCNA\n"))
        self.assertNotIn("Sign up today", objectives)
        self.assertIn("Automation and programmability", objectives)
        self.assertNotIn("Do not include this text", objectives)
        self.assertIn("Duration: 120 minutes", status["skills_versions"])
        self.assertTrue(
            any("v1.1" in item for item in status["skills_versions"])
        )

    def test_extracts_snowflake_scope_and_lifecycle(self) -> None:
        body = """
        <html><body><main>
          <p>GES-C02</p><h1>SnowPro Specialty: Gen AI</h1>
          <p>The certification validates Gen AI skills in Snowflake.</p>
          <h2>Certification overview</h2><p>This certification will test the ability to:</p>
          <ul><li>Use Cortex AI features and functions</li>
          <li>Build and fine-tune open-source models</li>
          <li>Build document parsing pipelines</li></ul>
          <h2>Candidate</h2><p>1 or more years of Gen AI experience with Snowflake.</p>
          <p>This exam will be retired on December 1, 2027.</p>
          <h2>SnowPro FAQs</h2><p>Do not include this text.</p>
        </main></body></html>
        """

        objectives = monitor.extract_snowflake_objectives(body)
        status = monitor.extract_snowflake_status(body)

        self.assertIn("GES-C02", objectives)
        self.assertIn("Build document parsing pipelines", objectives)
        self.assertNotIn("Do not include this text", objectives)
        self.assertIn("GES-C02", status["skills_versions"])
        self.assertTrue(
            any("December 1, 2027" in item for item in status["upcoming_announcements"])
        )

    def test_extracts_hashicorp_associate_study_tables(self) -> None:
        for heading, terraform in [
            ("Exam Content List - Terraform Associate 004", True),
            ("Exam content list - Vault Associate (003)", False),
        ]:
            with self.subTest(heading=heading):
                body = hashicorp_review_html(heading, terraform)
                objectives = monitor.extract_hashicorp_objectives(body)
                status = monitor.extract_hashicorp_status(body)
                self.assertIn("1a\nTask 1a & context\n", objectives)
                self.assertTrue(objectives.endswith("2d\nTask 2d & context\n"))
                for unwanted in ("Extra reading", "Practice tutorial", "comparison text", "Ignore me", "API was added", "Continue studying"):
                    self.assertNotIn(unwanted, objectives)
                self.assertEqual(["Terraform Associate (004) - Product version tested: Terraform 1.12"] if terraform else [heading], status["skills_versions"])
                self.assertEqual([], status["upcoming_announcements"])
                broken = body.replace("<td><strong>2d</strong></td>", "<td><strong>2c</strong></td>")
                with self.assertRaisesRegex(ValueError, "duplicate"):
                    monitor.extract_hashicorp_objectives(broken)
                with self.assertRaises(ValueError):
                    monitor.extract_hashicorp_objectives(body.replace("<th>Tutorials</th>", "<th>Unexpected header</th>"))

    def test_hashicorp_study_page_requires_current_terraform_version(self) -> None:
        body = hashicorp_review_html("Exam Content List - Terraform Associate 004", True)
        with self.assertRaisesRegex(ValueError, "product version"):
            monitor.extract_hashicorp_status(body.replace("Tests on Terraform version 1.12", "Old version 1.12"))

    def test_terraform_professional_version_and_final_domain(self) -> None:
        lines = ["Terraform Infrastructure Engineer Professional (002)", "Version tested",
                 "1.14", "Exam Objectives", "7a Example", "Renew Your Certification"]
        self.assertEqual(monitor.terraform_professional_outline(lines), [lines[0], *lines[2:-1]])
        with self.assertRaises(ValueError):
            monitor.terraform_professional_outline(lines[:-2] + lines[-1:])

    def test_section_syllabus_detects_subskill_changes_and_missing_objectives(self) -> None:
        lines = ["PCAP-31-04", "Exam code", "Blueprint version 1, 2 objectives",
                 "Syllabus contents", "Section 1", "Objective 1.1", "Example",
                 "Objective 1.2", "Passing requirement"]
        before = monitor.python_section_syllabus(lines)
        lines[6] = "Changed"
        self.assertNotEqual(before, monitor.python_section_syllabus(lines))
        with self.assertRaises(ValueError):
            monitor.python_section_syllabus(lines[:-2] + lines[-1:])

    def test_extracts_hashicorp_terraform_associate_objectives(self) -> None:
        rows = "".join(
            f"<tr><td>{number}</td><td>Objective {number}</td></tr>"
            for number in range(1, 31)
        )
        body = f"""
        <html><body><main>
          <h2>Terraform Associate (004)</h2>
          <p>Product version tested: Terraform 1.12</p>
          <p>Practice the exam objectives in a demo environment.</p>
          <h3>Exam objectives</h3>
          <table>{rows}</table>
          <h3>Content differences between the 003 and 004 exams</h3>
          <p>Do not include this text.</p>
          <h2>Terraform Authoring and Operations Advanced</h2>
          <p>This exam will be updated on December 1, 2026.</p>
        </main></body></html>
        """
        result = monitor.extract_hashicorp_objectives(body)
        self.assertIn("Terraform Associate (004)", result)
        self.assertIn("Product version tested: Terraform 1.12", result)
        self.assertIn("Objective 30", result)
        self.assertNotIn("Practice the exam objectives", result)
        self.assertNotIn("Do not include this text", result)

        status = monitor.extract_hashicorp_status(body)
        self.assertEqual(
            ["Terraform Associate (004) - Product version tested: Terraform 1.12"],
            status["skills_versions"],
        )
        self.assertEqual([], status["upcoming_announcements"])

    def test_extracts_hashicorp_vault_professional_objectives(self) -> None:
        body = """
        <html><body>
        <h1>Exam content list - Vault Operations Professional</h1>
        <h2>Exam Objective</h2>
        <p>1</p><p>Create a working Vault server configuration</p>
        <p>1a</p><p>Enable and configure secret engines</p>
        <p>1b</p><p>Practice production hardening</p>
        <p>2</p><p>Monitor a Vault environment</p>
        <p>2a</p><p>Monitor and understand Vault telemetry</p>
        <p>3</p><p>Employ the Vault security model</p>
        <p>3a</p><p>Describe secure introduction of Vault clients</p>
        <p>4</p><p>Build fault-tolerant Vault environments</p>
        <p>4a</p><p>Configure a highly available cluster</p>
        <p>5</p><p>Understand hardware security module integration</p>
        <p>6</p><p>Scale Vault for performance</p>
        <p>7</p><p>Configure access control</p>
        <p>8</p><p>Configure Vault Agent</p>
        <p>Sign up for the exam here!</p>
        </body></html>
        """

        objectives = monitor.extract_hashicorp_objectives(body)
        status = monitor.extract_hashicorp_status(body)

        self.assertIn("Create a working Vault server configuration", objectives)
        self.assertNotIn("Sign up for the exam", objectives)
        self.assertEqual(
            ["Exam content list - Vault Operations Professional"],
            status["skills_versions"],
        )

    def test_extracts_renamed_hashicorp_terraform_advanced_objectives(self) -> None:
        rows = "".join(
            f"<tr><td>{number}</td><td>Objective {number}</td></tr>"
            for number in range(1, 21)
        )
        body = f"""
        <html><body><main>
          <h1>Exam Content List - Terraform Authoring and Operations Advanced</h1>
          <h2>Exam objective and sub-topics</h2>
          <table>{rows}</table>
          <h2>Cloud provider study resources</h2>
        </main></body></html>
        """

        objectives = monitor.extract_hashicorp_objectives(body)
        status = monitor.extract_hashicorp_status(body)

        self.assertIn("Terraform Authoring and Operations Advanced", objectives)
        self.assertIn("Objective 20", objectives)
        self.assertEqual(
            ["Exam Content List - Terraform Authoring and Operations Advanced"],
            status["skills_versions"],
        )

    def test_extracts_fortinet_prepublication_state(self) -> None:
        body = """
        <html><body><main>
          <h1>NSE Industry - MSSP Security</h1>
          <p>Coming soon!</p>
        </main></body></html>
        """

        objectives = monitor.extract_fortinet_objectives(body)
        status = monitor.extract_fortinet_status(body)

        self.assertEqual("NSE Industry - MSSP Security\nComing soon!\n", objectives)
        self.assertEqual(["Coming soon!"], status["skills_versions"])
        self.assertIn("not published", status["upcoming_announcements"][0])

    def test_fortinet_keeps_current_exam_and_announced_successor_separate(self) -> None:
        for status_markup in (
            "<p>Status: <span>Coming Soon</span></p>",
            "<p>Status:</p><p>Coming Soon</p>",
        ):
            with self.subTest(status_markup=status_markup):
                tasks = "".join(f"<p>Current task {i}</p>" for i in range(10))
                body = f"""
                <h2>Fortinet NSE 4 - FortiOS 7.6 Administrator</h2>
                <p>Status: Available</p><h3>Exam Details</h3>
                <p>Exam name</p><p>FortiOS 7.6 Administrator</p>
                <p>Exam time</p><p>100 minutes</p>
                <h3>Exam Topics</h3>{tasks}<h3>Training Resources</h3>
                <h2>Fortinet NSE 4 - FortiOS 8.0 Administrator</h2>
                {status_markup}
                <!-- <h3>Exam Details</h3><p>Unpublished duration</p>
                     <h3>Exam Topics</h3><p>Unpublished task</p> -->
                """
                objectives = monitor.extract_fortinet_objectives(body)
                status = monitor.extract_fortinet_status(body)
                self.assertIn("Current task 9", objectives)
                self.assertNotIn("8.0", objectives)
                self.assertNotIn("Unpublished", objectives)
                self.assertIn("Available", status["skills_versions"])
                self.assertIn("100 minutes", status["skills_versions"])
                self.assertNotIn("Unpublished duration", status["skills_versions"])
                self.assertEqual(
                    ["Fortinet NSE 4 - FortiOS 8.0 Administrator: Coming Soon"],
                    status["upcoming_announcements"],
                )

    def test_extracts_databricks_coverage_and_assessment_status(self) -> None:
        body = """
        <html><body><main>
          <h1>Databricks Certified Data Engineer Associate</h1>
          <p>The exam covers:</p>
          <ol>
            <li>Databricks Intelligence Platform - 6%</li>
            <li>Data Ingestion and Loading - 21%</li>
            <li>Data Transformation and Modeling - 22%</li>
            <li>Working with Lakeflow Jobs - 16%</li>
            <li>Implementing CI/CD - 10%</li>
            <li>Troubleshooting, Monitoring, and Optimization - 10%</li>
            <li>Governance and Security - 15%</li>
          </ol>
          <h2>Assessment Details</h2>
          <p>Type: Proctored certification</p>
          <p>Total number of scored questions: 45</p>
          <p>Time limit: 90 minutes</p>
          <p>Question types: Multiple choice</p>
          <p>Languages: English</p>
          <p>Delivery method: Online or test center</p>
          <p>Recommended experience: hands-on data engineering</p>
          <p>Validity period: 2 years</p>
          <h2>Getting Ready for the Exam</h2>
          <p>Do not include this text.</p>
        </main></body></html>
        """

        objectives = monitor.extract_databricks_objectives(body)
        status = monitor.extract_databricks_status(body)

        self.assertIn("Databricks Intelligence Platform - 6%", objectives)
        self.assertIn("Governance and Security - 15%", objectives)
        self.assertNotIn("Do not include this text", objectives)
        self.assertIn("Time limit: 90 minutes", status["skills_versions"])
        self.assertEqual([], status["upcoming_announcements"])

    def test_databricks_extraction_fails_without_weighted_coverage(self) -> None:
        with self.assertRaises(ValueError):
            monitor.extract_databricks_objectives(
                "<h1>Databricks Certified Example</h1>"
                "<p>The exam covers:</p><p>One domain</p>"
                "<h2>Assessment Details</h2>"
            )

    def test_extracts_alternate_databricks_coverage_heading(self) -> None:
        body = """
        <h1>Databricks Certified Data Analyst Associate</h1>
        <p>This exam covers:</p>
        <p>Understanding of Databricks Data + AI Platform - 11%</p>
        <p>Managing Data - 8%</p><p>Importing Data - 5%</p>
        <p>Executing queries using Databricks SQL - 20%</p>
        <h2>Assessment Details</h2>
        <p>Type: Proctored certification</p><p>Total number of scored questions: 45</p>
        <p>Time limit: 90 minutes</p><p>Question types: Multiple choice</p>
        <h2>Getting Ready for the Exam</h2>
        """

        objectives = monitor.extract_databricks_objectives(body)

        self.assertIn("Data Analyst Associate", objectives)
        self.assertIn("Databricks SQL - 20%", objectives)

    def test_extracts_aws_weighted_domains(self) -> None:
        body = """
        <h1>AWS Certified Example - Associate (EXA-C01)</h1>
        <p>The exam also validates a candidate's ability to complete the following tasks:</p>
        <p>Build reliable systems.</p><p>Secure workloads.</p>
        <h2>Target candidate description</h2>
        <h2>Content outline</h2>
        <p>Content Domain 1: Design (30% of scored content)</p>
        <p>Content Domain 2: Build (30% of scored content)</p>
        <p>Content Domain 3: Operate (20% of scored content)</p>
        <p>Content Domain 4: Secure (20% of scored content)</p>
        """

        objectives = monitor.extract_aws_objectives(body)
        status = monitor.extract_aws_status(body)

        self.assertIn("Build reliable systems.", objectives)
        self.assertIn("Content Domain 4: Secure (20% of scored content)", objectives)
        self.assertEqual(
            ["AWS Certified Example - Associate (EXA-C01)"],
            status["skills_versions"],
        )

    def test_extracts_comptia_details_and_weighted_summary(self) -> None:
        body = """
        <h1>Example+ Certification</h1><h2>Exam details</h2>
        <p>Exam version: V1</p><p>Exam series code: EX0-001</p>
        <p>Launch date: September 1, 2026</p>
        <p>Retirement: Usually three years after launch</p>
        <h2>Example+ (V1) exam objectives summary</h2>
        <p>Concepts (20%)</p><p>Implementation (25%)</p>
        <p>Operations (25%)</p><p>Troubleshooting (30%)</p>
        """

        objectives = monitor.extract_comptia_objectives(body)
        status = monitor.extract_comptia_status(body)

        self.assertIn("Exam series code: EX0-001", objectives)
        self.assertIn("Troubleshooting (30%)", objectives)
        self.assertEqual(
            ["Retirement: Usually three years after launch"],
            status["upcoming_announcements"],
        )

    def test_extracts_red_hat_performance_objectives(self) -> None:
        rows = "".join(f"<p>Task {number}</p>" for number in range(1, 13))
        body = f"""
        <h1>Red Hat Certified Example | EX999</h1>
        <p>This exam is based on Red Hat Example 1.0.</p>
        <h2>Study points for the exam</h2>{rows}
        <h2>What you need to know</h2>
        """

        objectives = monitor.extract_red_hat_objectives(body)
        status = monitor.extract_red_hat_status(body)

        self.assertIn("Task 12", objectives)
        self.assertIn(
            "This exam is based on Red Hat Example 1.0.",
            status["skills_versions"],
        )

    def test_red_hat_readiness_objective_does_not_end_task_list(self) -> None:
        rows = "".join(f"<p>Task {number}</p>" for number in range(1, 13))
        for heading in ("What you need to know", "Readiness"):
            with self.subTest(heading=heading):
                body = f"""
                <p>This exam is based on Red Hat Example 1.0.</p>
                <h2>Study points for the exam</h2>{rows}
                <li>Implement @Startup, @Liveness and @Readiness checks.</li>
                <li>Verify readiness after application restart.</li>
                <li>Follow a distributed trace.</li>
                <h2>{heading}</h2><p>Booking information</p>
                """
                objectives = monitor.extract_red_hat_objectives(body)
                self.assertIn("@Readiness checks.", objectives)
                self.assertIn("Verify readiness after application restart.", objectives)
                self.assertIn("Follow a distributed trace.", objectives)
                self.assertNotIn("Booking information", objectives)
                self.assertNotIn(f"\n{heading}\n", objectives)

    def test_extracts_linux_foundation_domains(self) -> None:
        tasks = "".join(f"<p>Task {number}</p>" for number in range(1, 8))
        body = f"""
        <h1>Example Certification</h1>
        <h2>Domains &amp; Competencies</h2>
        <p>Domain One20%</p><p>Domain Two20%</p><p>Domain Three20%</p>
        <p>Domain Four20%</p><p>Domain Five20%</p>{tasks}
        <h2>Exam Details &amp; Resources</h2>
        <p>This exam is an online, proctored, performance-based test.</p>
        <p>Duration of Exam 2 hours</p>
        """

        objectives = monitor.extract_linux_foundation_objectives(body)
        status = monitor.extract_linux_foundation_status(body)

        self.assertIn("Domain Five20%", objectives)
        self.assertIn("Duration of Exam 2 hours", status["skills_versions"])

    def test_extracts_four_domain_linux_foundation_blueprint(self) -> None:
        body = """
        <h2>Domains &amp; Competencies</h2>
        <p>Fundamentals 18%</p><p>Architecture 22%</p>
        <p>Implementation 34%</p><p>Operations 26%</p>
        <p>Protocols</p><p>Security</p><p>Testing</p><p>Troubleshooting</p>
        <h2>Exam Details &amp; Resources</h2>
        """
        objectives = monitor.extract_linux_foundation_objectives(body)
        self.assertIn("Operations 26%", objectives)
        self.assertIn("Troubleshooting", objectives)

    def test_extracts_spaced_linux_foundation_percentage(self) -> None:
        body = """
        <h2>Domains &amp; Competencies</h2>
        <p>Fundamentals 16%</p><p>Networks 36 %</p>
        <p>Smart Contracts 24%</p><p>Clients 24%</p>
        <p>Ledger</p><p>Consensus</p><p>Queries</p><p>Events</p>
        <h2>Exam Details &amp; Resources</h2>
        """
        objectives = monitor.extract_linux_foundation_objectives(body)
        self.assertIn("Networks 36 %", objectives)

    def test_extracts_google_cloud_capabilities_and_beta_status(self) -> None:
        body = """
        <h1>Professional Example Architect</h1>
        <p>The Professional Example Architect certification assesses your ability to:</p>
        <ul><li>Design solutions</li><li>Build services</li><li>Secure workloads</li>
        <li>Operate systems</li><li>Improve outcomes</li></ul>
        <p>Beta coming in September</p>
        <h2>About this beta certification</h2>
        <p>Length: 3 hours</p><p>Registration fee: $120</p>
        <p>Language: English</p><p>Exam format: 80 questions</p>
        <p>Validity period: 1 year</p><p>Prerequisites: None</p>
        """

        objectives = monitor.extract_google_cloud_objectives(body)
        status = monitor.extract_google_cloud_status(body)

        self.assertIn("Design solutions", objectives)
        self.assertIn("Improve outcomes", objectives)
        self.assertIn("Length: 3 hours", status["skills_versions"])
        self.assertEqual(["Beta coming in September"], status["upcoming_announcements"])

    def test_extracts_isc2_weighted_domains_and_status(self) -> None:
        topics = "".join(
            f"<h2>{domain}.{item} - Topic {domain}-{item}</h2>"
            for domain in range(1, 6)
            for item in range(1, 4)
        )
        body = f"""
        <p>EFFECTIVE DATE: SEPTEMBER 1, 2026</p>
        <h1>Example Certification Exam Outline</h1>
        <p>Length of exam</p><p>2 hours</p>
        <p>Number of items</p><p>100-125</p>
        <p>Passing grade</p><p>700 out of 1000 points</p>
        <p>Domain 1 20%</p><p>Domain 2 20%</p><p>Domain 3 20%</p>
        <p>Domain 4 20%</p><p>Domain 5 20%</p>
        <h2>Domain 1: Principles</h2>{topics}
        <h2>Additional Examination Information</h2>
        """

        objectives = monitor.extract_isc2_objectives(body)
        status = monitor.extract_isc2_status(body)

        self.assertIn("5.3 - Topic 5-3", objectives)
        self.assertIn("EFFECTIVE DATE: SEPTEMBER 1, 2026", status["skills_versions"])
        self.assertIn("Length of exam: 2 hours", status["skills_versions"])

    def test_extracts_nvidia_weighted_blueprint_and_status(self) -> None:
        body = """
        <p>NVIDIA-Certified Associate</p><h1>Example AI</h1><p>(NCA-EXAI)</p>
        <h2>About This Certification</h2><p>Example certification.</p>
        <p>Duration: 1 hour</p><p>Price: $125</p>
        <p>Certification level: Associate</p><p>Subject: Example AI</p>
        <p>Number of questions: 50</p><p>Prerequisites: Basic AI</p>
        <p>Language: English</p><p>Validity: Valid for two years.</p>
        <h2>Exam Blueprint</h2>
        <p>The table below provides an overview.</p>
        <p>Foundations</p><p>40%</p><p>Build foundations</p>
        <p>Development</p><p>30%</p><p>Build applications</p>
        <p>Operations</p><p>30%</p><p>Operate applications</p>
        <h2>Contact Us</h2>
        """

        objectives = monitor.extract_nvidia_objectives(body)
        status = monitor.extract_nvidia_status(body)

        self.assertIn("Foundations\n40%", objectives)
        self.assertIn("NCA-EXAI", status["skills_versions"])
        self.assertIn("Duration: 1 hour", status["skills_versions"])

    def test_extracts_nvidia_preparation_topics_without_marketing_footer(self) -> None:
        body = """
        <p>NVIDIA-Certified Associate</p><h1>Example AI Exam</h1><p>(NCA-EXAI)</p>
        <h2>About This Exam</h2><p>Training overview</p>
        <h2>NCA-EXAI Exam Preparation Topics and Recommended Reading</h2>
        <nav>Foundations Development Operations</nav>
        <h3>Foundations</h3><p>Core knowledge.</p>
        <h4>Exam Topics:</h4><ul><li>Evaluate models.</li><li>Inspect datasets.</li></ul>
        <p>40%</p><p>Exam Weight</p><h4>Suggested Reading</h4><p>Foundation guide</p>
        <h3>Development</h3><h4>Exam Topics:</h4><p>Build applications.</p>
        <p>30%</p><p>Exam Weight</p>
        <h3>Operations</h3><h4>Exam Topics:</h4><p>Monitor applications.</p>
        <p>30%</p><p>Exam Weight</p>
        <h2>Ready to Get Certified?</h2><p>Marketing footer.</p>
        """
        objectives = monitor.extract_nvidia_objectives(body)
        self.assertTrue(objectives.startswith("NVIDIA-Certified Associate\nExample AI Exam\n(NCA-EXAI)\n"))
        self.assertIn("Evaluate models.\nInspect datasets.", objectives)
        self.assertIn("Foundation guide", objectives)
        self.assertIn("Monitor applications.\n30%\nExam Weight", objectives)
        self.assertNotIn("Marketing footer", objectives)
        self.assertNotIn("Training overview", objectives)

    def test_rejects_nvidia_preparation_heading_for_another_exam(self) -> None:
        body = """
        <p>NVIDIA-Certified Associate</p><h1>Example AI</h1><p>(NCA-EXAI)</p>
        <h2>NCA-OTHER Exam Preparation Topics and Recommended Reading</h2>
        <p>40%</p><p>30%</p><p>30%</p>
        """
        with self.assertRaisesRegex(ValueError, "Could not find NVIDIA exam blueprint"):
            monitor.extract_nvidia_objectives(body)

    def test_rejects_incomplete_nvidia_preparation_topics(self) -> None:
        prefix = """
        <p>NVIDIA-Certified Associate</p><h1>Example AI</h1><p>(NCA-EXAI)</p>
        <h2>NCA-EXAI Exam Preparation Topics and Recommended Reading</h2>
        """
        complete = """
        <h3>Foundations</h3><p>Exam Topics:</p><p>Build.</p><p>40%</p><p>Exam Weight</p>
        <h3>Development</h3><p>Exam Topics:</p><p>Test.</p><p>30%</p><p>Exam Weight</p>
        <h3>Operations</h3><p>Exam Topics:</p><p>Monitor.</p><p>30%</p><p>Exam Weight</p>
        """
        for content in (
            complete.replace("40%", "45%"),
            complete.replace("<p>Exam Topics:</p>", "", 1),
            complete.replace("<p>Exam Weight</p>", "", 1),
            complete.replace("<p>Build.</p>", "", 1),
        ):
            with self.subTest(content=content):
                with self.assertRaisesRegex(ValueError, "preparation topics were incomplete"):
                    monitor.extract_nvidia_objectives(prefix + content)

    def test_extracts_salesforce_weighted_blueprint_and_status(self) -> None:
        body = """
        <h1>Salesforce Certified Example Exam Guide</h1>
        <h2>About the Exam</h2>
        <p>Content: 60 multiple-choice questions</p>
        <p>Time allotted to complete the exam: 105 minutes</p>
        <p>Passing score: 68%</p><p>Version: Summer '26</p>
        <p>Registration fee: USD 200</p><p>Prerequisite: None</p>
        <h2>Exam Outline</h2>
        <h3>Configuration and Setup: 25%</h3><p>Configure users.</p>
        <h3>Data: 25%</h3><p>Manage data.</p>
        <h3>Automation: 25%</h3><p>Build flows.</p>
        <h3>Security: 25%</h3><p>Control access.</p>
        <h2>Recommended Training and Resources</h2>
        <p>You must complete a maintenance module once per year.</p>
        """

        objectives = monitor.extract_salesforce_objectives(body)
        status = monitor.extract_salesforce_status(body)

        self.assertIn("Configuration and Setup: 25%", objectives)
        self.assertIn("Version: Summer '26", status["skills_versions"])
        self.assertIn(
            "You must complete a maintenance module once per year.",
            status["skills_versions"],
        )

    def test_extracts_splunk_track_scope_and_exam_details(self) -> None:
        body = """
        <h2>OVERVIEW</h2>
        <h2>Advance your cybersecurity analytics and insights</h2>
        <p>Use cyber defense tools for continual monitoring.</p>
        <h2>GETTING STARTED</h2>
        <h2>Who should take this exam?</h2>
        <p>Analysts using Splunk Enterprise and Enterprise Security.</p>
        <p>Exam Details:</p>
        <ul>
          <li>Level: Intermediate</li>
          <li>Prerequisites: None</li>
          <li>Length: 75 minutes</li>
          <li>Format: 66 multiple choice questions</li>
          <li>Pricing: $130 USD per exam attempt</li>
          <li>Delivery: Pearson VUE</li>
        </ul>
        <p>Preparation:</p>
        <p>Review the blueprint.</p>
        """

        objectives = monitor.extract_splunk_objectives(body)
        status = monitor.extract_splunk_status(body)

        self.assertIn("Advance your cybersecurity analytics", objectives)
        self.assertNotIn("Who should take", objectives)
        self.assertIn("Length: 75 minutes", status["skills_versions"])
        self.assertEqual([], status["upcoming_announcements"])

    def test_extracts_isaca_job_practice_and_scheduled_update(self) -> None:
        body = """
        <h1>What is covered on the CISM exam?</h1>
        <p>The Certified Information Security Manager exam consists of 150
        questions covering 4 job practice domains.</p>
        <h2>Job practice areas tested for and validated by a CISM certification</h2>
        <h3>17% Domain 1 - Information Security Governance</h3>
        <p>Enterprise Governance</p><p>Organizational Culture</p>
        <h3>20% Domain 2 - Information Security Risk Management</h3>
        <p>Risk Assessment</p><p>Risk Response</p>
        <h3>33% Domain 3 - Information Security Program</h3>
        <p>Program Development</p><p>Program Management</p>
        <h3>30% Domain 4 - Incident Management</h3>
        <p>Readiness</p><p>Operations</p>
        <h3>Supporting tasks</h3><p>Report to stakeholders.</p>
        <h2>Getting ready for the exam</h2>
        <p>The CISM Exam Content Outline will be updated effective 3 November 2026.</p>
        """

        objectives = monitor.extract_isaca_objectives(body)
        status = monitor.extract_isaca_status(body)

        self.assertIn("17% Domain 1", objectives)
        self.assertIn("Supporting tasks", objectives)
        self.assertNotIn("Getting ready", objectives)
        self.assertIn("150 questions", status["skills_versions"][0])
        self.assertIn("3 November 2026", status["upcoming_announcements"][0])

    def test_extracts_python_institute_syllabus_and_status(self) -> None:
        body = """
        <h1>PCEP Certified Entry-Level Python Programmer: EXAM SYLLABUS</h1>
        <p>Exam: PCEP-30-02</p><p>Status: ACTIVE</p>
        <h2>Exam Syllabus</h2><p>Last updated: February 23, 2022</p>
        <p>Aligned with Exam PCEP-30-02</p>
        <h3>Exam Syllabus Contents</h3>
        <p>Block 1: Computer Programming and Python Fundamentals</p>
        <p>Objective 1.1</p><p>Objective 1.2</p><p>Objective 1.3</p>
        <p>Block 2: Control Flow - Conditional Blocks and Loops</p>
        <p>Objective 2.1</p><p>Objective 2.2</p><p>Objective 2.3</p>
        <p>Block 3: Data Collections</p>
        <p>Objective 3.1</p><p>Objective 3.2</p><p>Objective 3.3</p>
        <p>Block 4: Functions and Exceptions</p>
        <p>Objective 4.1</p><p>Objective 4.2</p><p>Objective 4.3</p>
        <p>Download PCEP-30-02 Exam Syllabus in PDF</p>
        <h2>Terms and Policies</h2>
        """

        objectives = monitor.extract_python_institute_objectives(body)
        status = monitor.extract_python_institute_status(body)

        self.assertIn("Block 1: Computer Programming", objectives)
        self.assertIn("Block 4: Functions and Exceptions", objectives)
        self.assertNotIn("Download PCEP", objectives)
        self.assertTrue(
            any("PCEP-30-02" in line for line in status["skills_versions"])
        )
        self.assertEqual([], status["upcoming_announcements"])

        pcea_status = monitor.extract_python_institute_status(
            "<p>Exam: PCEA-30-01</p><p>Status: ACTIVE</p>"
            "<p>Aligned with Exam PCEA-30-01</p>"
        )
        self.assertTrue(
            any("PCEA-30-01" in line for line in pcea_status["skills_versions"])
        )

    def test_extracts_cpp_institute_embedded_outline(self) -> None:
        body = """
        <p>Exam version:</p><p>CPE-20-01 (Active)</p>
        <h2>Exam Objectives by Block</h2>
        <h3>Block 1 - Basic Concepts</h3><p>One</p><p>Two</p>
        <h3>Block 2 - Data Types</h3><p>Three</p><p>Four</p>
        <h3>Block 3 - Operators</h3><p>Five</p><p>Six</p>
        <h3>Block 4 - Flow Control</h3><p>Seven</p><p>Eight</p>
        <h3>Block 5 - Loops</h3><p>Nine</p><p>Ten</p>
        <h2>MQC Profile</h2><p>After the outline.</p>
        <p>Last updated: July 24, 2025</p>
        <p>Aligned with Exam CPE-20-01</p>
        """
        objectives = monitor.extract_cpp_institute_objectives(body)
        status = monitor.extract_cpp_institute_status(body)
        self.assertIn("Block 4 - Flow Control", objectives)
        self.assertNotIn("MQC Profile", objectives)
        self.assertIn("CPE-20-01 (Active)", status["skills_versions"])

    def test_extracts_js_institute_exam_scope(self) -> None:
        body = """
        <p>Exam Code &amp; Current Exam Versions | JSE-40-01 - Status: Active</p>
        <h2>Exam Scope</h2>
        <h3>Exam block #1: Fundamentals</h3><p>One</p><p>Two</p>
        <h3>Exam block #2: Variables</h3><p>Three</p><p>Four</p>
        <h3>Exam block #3: Operators</h3><p>Five</p><p>Six</p>
        <h3>Exam block #4: Control flow</h3><p>Seven</p><p>Eight</p>
        <h3>Exam block #5: Functions</h3><p>Nine</p><p>Ten</p>
        <h2>Terms &amp; Policies</h2>
        """
        objectives = monitor.extract_js_institute_objectives(body)
        status = monitor.extract_js_institute_status(body)
        self.assertIn("Exam block #4: Control flow", objectives)
        self.assertNotIn("Terms & Policies", objectives)
        self.assertIn("JSE-40-01", status["skills_versions"][0])


if __name__ == "__main__":
    unittest.main()
