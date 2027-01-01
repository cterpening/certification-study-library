from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import prepare_site  # noqa: E402


class SitePreparationTests(unittest.TestCase):
    def test_ab100_knowledge_checks_pair_all_original_questions_and_answers(self):
        guide = (ROOT / "guides/AB-100-agentic-ai-business-solutions-architect.md").read_text(
            encoding="utf-8"
        )
        section = guide.split("### Knowledge checks\n\n", 1)[1].split(
            "### Distinctions to explain without notes", 1
        )[0]
        questions = re.findall(r"(?m)^(\d+)\. (.+)$", section)
        answers = dict(re.findall(r"(?m)^\| (\d+) \| (.+?) \|$", section))
        prepared = prepare_site.render_ab100_knowledge_checks(guide)
        self.assertEqual(len(questions), 34)
        self.assertEqual(len(answers), len(questions))
        self.assertEqual(prepared.count('??? question "Show answer for question '), len(questions))
        self.assertIn('<a id="answer-checkpoints"></a>', prepared)
        for n, question in questions:
            self.assertIn(
                f'**{n}.** {question}\n\n??? question "Show answer for question {n}"\n    {answers[n]}',
                prepared,
            )
        self.assertEqual(guide.split("### Distinctions to explain without notes", 1)[1],
                         prepared.split("### Distinctions to explain without notes", 1)[1])
        broken = guide.replace("| 26 | Record the shared-tool", "| 25 | Record the shared-tool", 1)
        self.assertEqual(prepare_site.render_ab100_knowledge_checks(broken), broken)

    def test_catalog_paths_include_identifiers_and_availability_limits(self):
        paths = prepare_site.read_json(ROOT / "config/provider-paths.json")
        vendors = prepare_site.read_json(ROOT / "data/vendors.json")["vendors"]
        self.assertFalse(set(paths) - {v["id"] for v in vendors})
        for provider, data in paths.items():
            with self.subTest(provider=provider):
                self.assertTrue(data["scope"].strip())
                self.assertTrue(data["catalog"].startswith("https://"))
                page = prepare_site.render_paths(data)
                seen = set()
                for item in data["items"]:
                    self.assertNotIn(item["title"].casefold(), seen)
                    seen.add(item["title"].casefold())
                    self.assertTrue(item["url"].startswith("https://"))
                    self.assertIn(f"[{item['title']}]({item['url']})", page)
                    self.assertIn(f"### {item['group']}", page)
                    self.assertIn(item["status"], {"listed", "legacy", "announced", "retired", "beta", "certificate"})
                    self.assertIn(item["status"].title(), page)
        self.assertEqual(5, sum(x["status"] == "certificate" for x in paths["atlassian"]["items"]))
        sap = paths["sap"]
        self.assertEqual(105, len(sap["items"]))
        self.assertEqual(117, len({row["url"] for row in sap["items"] + sap["supplemental"]}))
        direct = next(row for row in sap["items"] if row["code"] == "C_DEVJS")
        self.assertEqual("C_DEVJS", direct["guide_code"])
        self.assertIn("not in the December 20 snapshot", direct["scope_note"])
        self.assertIn("104 historical snapshot matches", sap["scope"])
        self.assertIn("P_THR81", prepare_site.render_paths(sap))
        self.assertIn("authorized partners", prepare_site.render_paths(paths["gitlab"]))
        self.assertIn("6V0-24.26", prepare_site.render_paths(paths["vmware"]))

    def test_public_review_text_preserves_scope_and_historical_records(self):
        original = "> **AI-assisted resource — SOURCES CHECKED; HUMAN REVIEW PENDING.** No lab execution."
        self.assertEqual("> **AI-assisted resource — SOURCES CHECKED.** No lab execution.",
                         prepare_site.public_review_text(original))
        self.assertEqual("Full technical review pending.",
                         prepare_site.public_review_text("Full technical review pending."))
        self.assertNotIn("human review", prepare_site.public_review_text(
            "Public evidence checked, human review pending.").lower())

    def test_queue_tracks_current_flags_and_keeps_archives_separate(self):
        records = prepare_site.read_json(ROOT / "data/guide-follow-ups.json")
        exams = prepare_site.read_json(ROOT / "config/exams.json")["exams"]
        page = prepare_site.render_queue(exams, records)
        active, archive = page.split("## Archive maintenance")
        for exam in exams:
            anchor = f"### {exam['code']} {{#"
            if exam["review_status"] != "review-required":
                self.assertNotIn(anchor, page)
                continue
            self.assertIn(anchor, archive if exam["status"] == "retired" else active)
            if exam["code"] in records:
                row = records[exam["code"]]
                self.assertTrue((ROOT / row["evidence"]).is_file())
                self.assertIn(row["remaining"], page)

    def setUp(self) -> None:
        self.exams = [
            {
                "code": "GH-999",
                "vendor_id": "github",
                "title": "Example Exam",
                "level": "intermediate",
                "study_guide_url": "https://example.com/blueprint",
                "guide_path": "guides/GH-999-example.md",
                "blueprint_last_checked": "2026-08-31",
                "upcoming_change_status": "none-announced",
                "review_status": "ai-generated-draft",
                "study_prerequisites": "Example prerequisites.",
            }
        ]
        self.collections = [
            {
                "id": "examples",
                "title": "Examples",
                "summary": "Example collection summary.",
                "exam_codes": ["GH-999"],
            }
        ]
        self.vendors = [
            {"id": "github", "name": "GitHub"},
            {"id": "hashicorp", "name": "HashiCorp"},
        ]

    def test_exam_cards_use_built_site_urls(self) -> None:
        card = prepare_site.render_exam_card(self.exams[0], page_prefix="../")
        self.assertIn('href="../guides/GH-999-example/"', card)
        self.assertNotIn("GH-999-example.md", card)
        self.assertIn("Intermediate", card)

    def test_scoped_status_check_does_not_mislabel_full_review(self) -> None:
        exam = dict(self.exams[0], upcoming_change_checked="2026-12-31")
        card = prepare_site.render_exam_card(exam)
        header = prepare_site.render_guide_start(exam, "# Example\n\n## Objective map\n")
        self.assertIn("Exam status checked 2026-12-31", card)
        self.assertNotIn("Official objectives checked 2026-12-31", card)
        self.assertIn("Latest exam-status check</span><strong>2026-12-31", header)
        baseline = prepare_site.render_exam_card(self.exams[0])
        self.assertIn("Official objectives checked 2026-08-31", baseline)

    def test_ab900_knowledge_checks_reveal_all_thirty(self) -> None:
        guide = (ROOT / "guides/AB-900-microsoft-365-copilot-agent-administration-fundamentals.md").read_text(
            encoding="utf-8"
        )
        prepared = prepare_site.render_knowledge_checks(guide, "AB-900")
        self.assertEqual(prepared.count('??? question "Show answer for question '), 30)
        self.assertIn("### Current administration checks", prepared)
        self.assertIn("### Answer checkpoints", prepared)

    def test_exam_sort_uses_level_then_natural_exam_code(self) -> None:
        exams = [
            dict(self.exams[0], code="GH-10", level="intermediate"),
            dict(self.exams[0], code="GH-1", level="expert"),
            dict(self.exams[0], code="GH-2", level="intermediate"),
            dict(self.exams[0], code="GH-900", level="beginner"),
        ]

        ordered = sorted(exams, key=prepare_site.exam_sort_key)

        self.assertEqual(
            ["GH-900", "GH-2", "GH-10", "GH-1"],
            [str(exam["code"]) for exam in ordered],
        )

    def test_vendor_page_groups_levels_and_sorts_codes(self) -> None:
        exams = [
            dict(self.exams[0], code="GH-10", level="intermediate"),
            dict(self.exams[0], code="GH-2", level="intermediate"),
            dict(self.exams[0], code="GH-900", level="beginner"),
        ]

        page = prepare_site.render_vendor_catalog(self.vendors[0], exams, self.vendors)

        self.assertLess(page.index("Beginner and foundational"), page.index("Intermediate, associate, and specialty"))
        self.assertLess(page.index("GH-2"), page.index("GH-10"))

    def test_navigation_is_generated_from_catalog_entries(self) -> None:
        nav = prepare_site.render_nav(self.exams, self.collections, self.vendors)
        self.assertIn('"GitHub": exams/github.md', nav)
        self.assertNotIn("GH-999 — Example Exam", nav)
        self.assertNotIn("guides/GH-999-example.md", nav)
        self.assertIn('"Examples": "collections/examples.md"', nav)
        self.assertIn("Exam vouchers and discounts: docs/VOUCHER-OPPORTUNITIES.md", nav)
        self.assertIn("Partner learning journeys:", nav)
        self.assertIn(
            "Frontier Transformation Engineer: docs/learning-journeys/frontier-transformation-engineer.md",
            nav,
        )
        self.assertNotIn("Partner AI references:", nav)

    def test_navigation_and_homepage_use_registered_vendors(self) -> None:
        terraform_exam = dict(
            self.exams[0],
            code="TERRAFORM-ASSOCIATE-004",
            vendor_id="hashicorp",
            title="Terraform Associate (004)",
        )
        nav = prepare_site.render_nav(
            [terraform_exam], self.collections, self.vendors
        )
        self.assertIn('"HashiCorp": exams/hashicorp.md', nav)
        self.assertNotIn("exams/microsoft.md", nav)
        homepage = prepare_site.render_homepage(
            "{{TRACK_CARDS}} {{GUIDE_COUNT}} {{SOURCE_COUNT}} "
            "{{COLLECTION_CARDS}} {{GENERATED_DATE}}",
            [terraform_exam],
            [],
            1,
            self.vendors,
        )
        self.assertIn("track-card--hashicorp", homepage)
        self.assertIn("TERRAFORM-ASSOCIATE-004", homepage)
        self.assertNotIn("track-card--microsoft", homepage)
        self.assertNotIn("track-card--openai", homepage)

    def test_references_share_vendor_routes_and_preserve_guide_counts(self) -> None:
        vendors = prepare_site.read_json(ROOT / "data/vendors.json")["vendors"]
        seeds = prepare_site.read_json(ROOT / "config/certification-seeds.json")["certifications"]
        prepare_site.attach_references(vendors, seeds)
        nav = prepare_site.render_nav(self.exams, [], vendors)
        homepage = prepare_site.render_homepage(
            "{{GUIDE_COUNT}} guides {{TRACK_CARDS}}", self.exams, [], 1, vendors
        )
        self.assertTrue(homepage.startswith("1 guides "))
        catalog = prepare_site.render_catalog(self.exams, vendors)
        inventory = prepare_site.render_certification_inventory(seeds, self.exams, vendors)
        for vendor_id, name, count in [("anthropic", "Anthropic", 5), ("openai", "OpenAI", 2)]:
            vendor = next(v for v in vendors if v["id"] == vendor_id)
            self.assertEqual(count, len(vendor["references"]))
            self.assertIn(f'"{name}": exams/{vendor_id}.md', nav)
            self.assertEqual(1, homepage.count(f'href="exams/{vendor_id}/"'))
            self.assertIn(f"## {name} {{#{vendor_id}}}", catalog)
            page = prepare_site.render_vendor_catalog(vendor, self.exams, vendors)
            self.assertNotIn("Open guide", page)
            for item in vendor["references"]:
                ref = item["reference"]
                path = f"docs/partner-ai/{ref['slug']}"
                self.assertIn(f'href="../../{path}/"', page)
                self.assertIn(f'href="../{path}/"', catalog)
                self.assertIn(f"[Open reference](../{path}.md)", inventory)
                self.assertIn(ref["access"], page)
                self.assertIn(ref["access"], inventory)
                if ref.get("library_key"):
                    self.assertIn(item["exam_code"] + " (library key)", inventory)
            for title, slug, _ in vendor["courses"]:
                self.assertIn(title, page)
                self.assertNotIn(f"{slug}.md", inventory)
        expected = {p.relative_to(ROOT).as_posix() for folder in ("partner-ai", "references")
                    for p in (ROOT / "docs" / folder).glob("*.md") if p.name != "README.md"}
        self.assertEqual(expected, set(prepare_site.reference_documents(vendors)))
        openai = next(v for v in vendors if v["id"] == "openai")
        self.assertEqual(len(openai["study_companions"]), 3)
        page = prepare_site.render_vendor_catalog(openai, self.exams, vendors)
        self.assertIn("Independent study companions", page)
        for title, slug in openai["study_companions"]:
            self.assertIn(title, page)
            self.assertNotIn(f"{slug}.md", inventory)


    def test_partner_accreditation_is_visible_without_claiming_a_certification(self) -> None:
        vendors = prepare_site.read_json(ROOT / "data/vendors.json")["vendors"]
        seeds = prepare_site.read_json(ROOT / "config/certification-seeds.json")["certifications"]
        prepare_site.attach_references(vendors, seeds)
        vendor = next(v for v in vendors if v["id"] == "spacexsi")
        self.assertIn('"SpaceX Super Intelligence": exams/spacexsi.md',
                      prepare_site.render_nav([], [], vendors))
        home = prepare_site.render_homepage("{{TRACK_CARDS}}", [], [], 1, [vendor])
        self.assertIn('href="exams/spacexsi/"', home)
        self.assertIn("1 partner accreditation", home)
        self.assertNotIn("certification references", home)
        page = prepare_site.render_vendor_catalog(vendor, [], vendors)
        reference = vendor["references"][0]["reference"]
        source = ROOT / "docs/partner-ai" / f"{reference['slug']}.md"
        citations = set(re.findall(r"\]\((https://[^)]+)\)", source.read_text(encoding="utf-8")))
        self.assertEqual(set(reference["source_urls"]), citations)
        self.assertIn("## Partner accreditations", page)
        self.assertIn("Transformation Partners", page)
        self.assertNotIn("Open guide", page)
        inventory = prepare_site.render_certification_inventory(seeds, [], vendors)
        self.assertIn("1 partner accreditation", inventory)
        self.assertIn("SPACEXSI-FDE (library key)", inventory)
        self.assertIn("../docs/partner-ai/spacexsi-grok-fde.md", inventory)

    def test_scenario_links_are_separate_from_full_guides(self) -> None:
        collection = dict(self.collections[0], exercise="Plan a migration.",
                          related_pages=["references/vmware", "learning-journeys/sentinel"])
        page = prepare_site.render_collection_page(collection, {"GH-999": self.exams[0]})
        self.assertIn("Plan a migration.", page)
        self.assertIn("../docs/references/vmware.md", page)
        self.assertIn("../docs/learning-journeys/sentinel.md", page)
        self.assertEqual(1, page.count("Open guide"))

    def test_collection_cards_link_to_generated_collection_page(self) -> None:
        card = prepare_site.render_collection_card(self.collections[0])
        self.assertIn('href="collections/examples/"', card)
        self.assertIn("1 guides", card)
        self.assertIn("GH-999", card)

    def test_collection_card_codes_use_level_then_natural_sort(self) -> None:
        exams = [
            dict(self.exams[0], code="GH-10", level="intermediate"),
            dict(self.exams[0], code="GH-2", level="intermediate"),
            dict(self.exams[0], code="GH-1", level="expert"),
            dict(self.exams[0], code="GH-900", level="beginner"),
        ]
        collection = dict(
            self.collections[0],
            exam_codes=["GH-1", "GH-10", "GH-900", "GH-2"],
        )

        card = prepare_site.render_collection_card(
            collection,
            exams_by_code={str(exam["code"]): exam for exam in exams},
        )

        self.assertIn("GH-900 · GH-2 · GH-10 · GH-1", card)

    def test_collection_page_links_to_guides_from_nested_url(self) -> None:
        page = prepare_site.render_collection_page(
            self.collections[0], {"GH-999": self.exams[0]}
        )
        self.assertIn('href="../../guides/GH-999-example/"', page)
        self.assertIn("not an official sequence", page)

    def test_publication_allowlist_excludes_background_conversation(self) -> None:
        self.assertNotIn("docs/initialChat.md", prepare_site.PUBLIC_DOCUMENTS)
        self.assertIn("docs/AI-AUDIT.md", prepare_site.PUBLIC_DOCUMENTS)
        self.assertIn("docs/VOUCHER-OPPORTUNITIES.md", prepare_site.PUBLIC_DOCUMENTS)
        self.assertIn("docs/SSH-DIRECT-EVIDENCE.md", prepare_site.PUBLIC_DOCUMENTS)
        self.assertIn(
            "docs/learning-journeys/frontier-transformation-engineer.md",
            prepare_site.PUBLIC_DOCUMENTS,
        )

    @patch.object(prepare_site, "exam_context")
    def test_stages_only_embedded_svg_at_its_guide_relative_path(self, load_context) -> None:
        with TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            docs_dir = root / ".site-build/docs"
            folder = root / "guides/diagrams/gh-999"
            folder.mkdir(parents=True)
            svg = folder / "request-flow.svg"
            svg.write_text("<svg/>", encoding="utf-8")
            spec = svg.with_suffix(".json")
            spec.write_text("{}", encoding="utf-8")
            (folder / "unpublished.svg").touch()
            embed = r"![An event reaches the handler \[example\]](diagrams/gh-999/request-flow.svg)"
            guide = "\n".join((
                "---", "![Metadata](diagrams/gh-999/absent.svg)", "---",
                "````markdown", "```", "![Example](diagrams/gh-999/absent.svg)", "````",
                "~~~", "![Example](diagrams/gh-999/absent.svg)", "~~~",
                "<!-- Draft", "![Example](diagrams/gh-999/unpublished.svg)", "-->",
                "    ![Indented code](diagrams/gh-999/absent.svg)", embed, embed,
            ))
            with patch.object(prepare_site, "build_diagram") as check:
                published = prepare_site.stage_guide_diagrams(root, docs_dir, self.exams[0], guide)

            self.assertEqual(published, ["guides/diagrams/gh-999/request-flow.svg"])
            self.assertEqual((docs_dir / published[0]).read_bytes(), svg.read_bytes())
            self.assertEqual([p.name for p in (docs_dir / published[0]).parent.iterdir()], [svg.name])
            load_context.assert_called_once_with("gh-999", root)
            check.assert_called_once_with(spec, check=True, root=root, context=load_context.return_value)

            with patch.object(prepare_site, "build_diagram", side_effect=ValueError("stale SVG")):
                new_output = root / "next-build/docs"
                with self.assertRaisesRegex(ValueError, "stale SVG"):
                    prepare_site.stage_guide_diagrams(root, new_output, self.exams[0], guide)
                self.assertFalse(new_output.exists())

    def test_rejects_invalid_diagram_paths_and_empty_alt(self) -> None:
        examples = [
            "![Trace](diagrams/gh-900/request-flow.svg)",
            "![Trace](diagrams/gh-999/../private.svg)",
            "![Trace](diagrams/gh-999/request-flow.json)",
            "![](diagrams/gh-999/request-flow.svg)",
        ]
        with TemporaryDirectory() as temp:
            for embed in examples:
                with self.subTest(embed=embed), self.assertRaisesRegex(ValueError, "Invalid diagram embed"):
                    prepare_site.stage_guide_diagrams(Path(temp), Path(temp), self.exams[0], embed)

    def test_yaml_string_quotes_punctuation(self) -> None:
        self.assertEqual(prepare_site.yaml_string("A: B"), '"A: B"')

    def test_extracts_weighted_domains_and_first_lab(self) -> None:
        guide = """## Current objective map

| Domain | Weight | Coverage |
|---|---:|---|
| Explain examples | 20–25% | Part 1 |
| Apply examples | 75–80% | Part 2 |

# Part 3: Labs

## Lab 1: Create an example
"""
        self.assertEqual(
            prepare_site.extract_domain_rows(guide),
            [("Explain examples", "20–25%"), ("Apply examples", "75–80%")],
        )
        self.assertEqual(
            prepare_site.find_first_lab(guide),
            ("Lab 1: Create an example", "lab-1-create-an-example"),
        )

    def test_extracts_unweighted_domains_without_inventing_percentages(self) -> None:
        guide = """## Objective map

| Domain | Weight | Coverage |
|---|---:|---|
| Infrastructure as Code | Not published | Part 1 |
| Terraform fundamentals | Not published | Part 2 |
"""
        self.assertEqual(
            prepare_site.extract_domain_rows(guide),
            [
                ("Infrastructure as Code", "Not published"),
                ("Terraform fundamentals", "Not published"),
            ],
        )

    def test_prepares_guide_metadata_navigation_and_feedback(self) -> None:
        guide = """---
exam_code: GH-999
---

# Example guide

> **Independent AI-assisted resource — AI-GENERATED DRAFT.** Example.

## Current objective map

| Domain | Weight | Coverage |
|---|---:|---|
| Explain examples | 100–100% | Part 1 |

## Lab 1: Create an example
"""
        prepared = prepare_site.prepare_guide_markdown(guide, self.exams[0])
        self.assertIn("description:", prepared)
        self.assertIn("Study guide at a glance", prepared)
        self.assertIn("Report an issue with GH-999", prepared)
        self.assertIn("Example prerequisites.", prepared)
        self.assertIn("Explain examples", prepared)
        self.assertNotIn('href="#key-terms-and-phrases"', prepared)
        with_terms = prepare_site.prepare_guide_markdown(
            guide + "\n## Key terms and phrases\n", self.exams[0]
        )
        self.assertIn('href="#key-terms-and-phrases"', with_terms)
        self.assertNotIn("Listen to the", prepared)
        self.assertNotIn("../../examples/podcasts/", prepared)


if __name__ == "__main__":
    unittest.main()
