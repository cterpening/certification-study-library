import importlib.util
import csv
import io
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
SCRIPT = ROOT / "scripts" / "validate_repository.py"
SPEC = importlib.util.spec_from_file_location("repository_validator", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(validator)


class RepositoryValidationTests(unittest.TestCase):
    def test_rubric_two_schema_requires_guide_hash_and_preserves_legacy_records(self) -> None:
        schema = json.loads((validator.ROOT / "schemas/ai-audit-catalog.schema.json").read_text(encoding="utf-8"))
        catalog = json.loads((validator.ROOT / "data/ai-audits.json").read_text(encoding="utf-8"))
        catalog["batches"] = [catalog["batches"][0]]
        errors = []
        validator.validate_json_schema(catalog, schema, "audits", errors)
        self.assertEqual([], errors)
        batch = catalog["batches"][0]
        batch["rubric_version"] = 2
        validator.validate_json_schema(catalog, schema, "audits", errors)
        self.assertTrue(any("guide_content_sha256" in e for e in errors))
        for result in batch["results"]:
            result["guide_content_sha256"] = "a" * 64
        errors = []
        validator.validate_json_schema(catalog, schema, "audits", errors)
        self.assertEqual([], errors)
        batch["results"][0]["guide_content_sha256"] = "not-a-hash"
        validator.validate_json_schema(catalog, schema, "audits", errors)
        self.assertTrue(any("guide_content_sha256" in e for e in errors))

    def test_rubric_two_semantic_validation_requires_hash_but_allows_history(self) -> None:
        catalog = json.loads((validator.ROOT / "data/ai-audits.json").read_text(encoding="utf-8"))
        catalog["batches"] = [catalog["batches"][0]]
        catalog["batches"][0]["rubric_version"] = 2
        exams = json.loads((validator.ROOT / "config/exams.json").read_text(encoding="utf-8"))["exams"]
        reviews = json.loads((validator.ROOT / "data/reviews.json").read_text(encoding="utf-8"))["reviews"]
        by_code = {exam["code"]: exam for exam in exams}
        errors = []
        validator.validate_ai_audits(catalog, by_code, reviews, errors)
        self.assertTrue(any("needs a valid guide_content_sha256" in e for e in errors))
        for result in catalog["batches"][0]["results"]:
            # A historical digest need not match the guide currently on disk.
            result["guide_content_sha256"] = "a" * 64
        errors = []
        validator.validate_ai_audits(catalog, by_code, reviews, errors)
        self.assertEqual([], errors)

    def test_catalog_schema_registry_covers_every_catalog(self) -> None:
        expected = {
            "config/certification-discovery.json", "data/certification-discovery-baseline.json",
            "config/certification-seeds.json", "config/exams.json",
            "config/collections.json", "config/objective-monitor-limitations.json",
            "data/ai-audits.json",
            "data/source-candidates.json", "data/source-freshness.json", "data/deep-reviews.json",
            "data/reviews.json", "data/vendors.json", "data/sources.json",
            "data/source-health.json",
        }
        self.assertEqual(expected, set(validator.CATALOG_SCHEMAS))
        errors = []
        catalogs = validator.load_validated_catalogs(errors)
        self.assertEqual([], errors)
        self.assertEqual(expected, set(catalogs))

    def test_published_guide_vendor_still_requires_an_objective_adapter(self) -> None:
        original_load = validator.load_json

        def load(path, errors):
            value = original_load(path, errors)
            if path == validator.ROOT / "data/vendors.json":
                for vendor in value["vendors"]:
                    if vendor["id"] == "github":
                        vendor["objective_adapter"] = None
            return value

        errors = []
        with patch.object(validator, "load_json", side_effect=load):
            validator.validate_catalogs(errors)
        self.assertIn("Vendor github needs an objective_adapter", errors)

    def test_every_catalog_rejects_bad_shape_before_semantic_validation(self) -> None:
        original_load = validator.load_json
        for catalog_path in validator.CATALOG_SCHEMAS:
            with self.subTest(catalog=catalog_path):
                def load(path, errors):
                    value = original_load(path, errors)
                    if path == validator.ROOT / catalog_path:
                        for field, item in value.items():
                            if isinstance(item, list):
                                value[field] = [None]
                                break
                    return value

                errors = []
                with patch.object(validator, "load_json", side_effect=load), patch.object(
                    validator, "validate_certification_seed_catalog"
                ) as semantic_check:
                    validator.validate_catalogs(errors)
                self.assertTrue(any(catalog_path + " schema violation" in e for e in errors))
                semantic_check.assert_not_called()

    def test_every_catalog_rejects_missing_wrong_type_and_unknown_fields(self) -> None:
        for catalog_path, schema_path in validator.CATALOG_SCHEMAS.items():
            schema = json.loads((validator.ROOT / schema_path).read_text(encoding="utf-8"))
            catalog = json.loads((validator.ROOT / catalog_path).read_text(encoding="utf-8"))
            for mutation in ("missing", "wrong-type", "unknown"):
                with self.subTest(catalog=catalog_path, mutation=mutation):
                    broken = deepcopy(catalog)
                    if mutation == "missing":
                        del broken["schema_version"]
                    elif mutation == "wrong-type":
                        broken["schema_version"] = "1"
                    else:
                        broken["unexpected_property"] = True
                    errors = []
                    validator.validate_json_schema(broken, schema, catalog_path, errors)
                    self.assertTrue(any("schema violation" in e for e in errors))

    def test_invalid_schema_is_reported_without_traceback(self) -> None:
        errors = []
        validator.validate_json_schema({}, {"type": "not-a-type"}, "fixture", errors)
        self.assertTrue(any("Invalid schema for fixture" in e for e in errors))

    def test_duplicate_health_ids_fail_before_alias_or_review_validation(self) -> None:
        original_load = validator.load_json

        def load(path, errors):
            value = original_load(path, errors)
            if path == validator.ROOT / "data/source-health.json":
                duplicate = deepcopy(value["sources"][0])
                duplicate["status"] = "blocked"
                value["sources"].append(duplicate)
            return value

        errors = []
        with patch.object(validator, "load_json", side_effect=load), patch.object(
            validator, "registered_url_aliases"
        ) as alias_check:
            validator.validate_catalogs(errors)
        self.assertTrue(any("Duplicate source-health id:" in e for e in errors))
        alias_check.assert_not_called()

    def test_unknown_source_type_is_still_rejected(self) -> None:
        schema = json.loads((validator.ROOT / "schemas/source-catalog.schema.json").read_text(encoding="utf-8"))
        catalog = json.loads((validator.ROOT / "data/sources.json").read_text(encoding="utf-8"))
        catalog["sources"][0]["source_type"] = "invented-source-category"
        errors = []
        validator.validate_json_schema(catalog, schema, "sources", errors)
        self.assertTrue(any("invented-source-category" in e for e in errors))

    def freshness_fixture(self) -> tuple[
        dict[str, object],
        dict[str, dict[str, object]],
        list[dict[str, object]],
        list[dict[str, object]],
        list[dict[str, object]],
    ]:
        exam = {
            "code": "EX-100",
            "vendor_id": "example",
            "guide_path": "guides/EX-100.md",
        }
        source = {
            "id": "official-source",
            "url": "https://example.com/old",
            "authority_class": 2,
            "source_type": "product-documentation",
            "access_model": "public",
            "supported_exams": ["EX-100"],
        }
        candidate = {
            "id": "new-source",
            "url": "https://example.com/new",
            "review_status": "queued",
            "suggested_exams": ["EX-100"],
        }
        health = {
            "id": "official-source",
            "url": "https://example.com/old",
            "status": "ok",
            "final_url": "https://example.com/current",
            "canonical_url": "https://example.com/current",
        }
        checks = {
            name: {"status": "passed", "notes": "Checked official evidence."}
            for name in validator.SOURCE_FRESHNESS_CHECKS
        }
        checks["official_release_channels"]["status"] = "finding"
        finding = {
            "id": "new-source",
            "check": "official_release_channels",
            "category": "new-source",
            "title": "New source",
            "url": "https://example.com/new",
            "source_type": "release-notes",
            "affected_exams": ["EX-100"],
            "catalog_status": "candidate",
            "confidence": "high",
            "evidence": "A current official page was found.",
            "recommendation": "Review it.",
            "disposition": "queued",
            "candidate_id": "new-source",
        }
        result = {
            "exam_code": "EX-100",
            "vendor_id": "example",
            "guide_path": "guides/EX-100.md",
            "baseline_sha256": "a" * 64,
            "scanned_on": "2026-09-05",
            "outcome": "review-required",
            "checks": checks,
            "findings": [finding],
            "notes": "Review needed.",
        }
        batch = {
            "id": "test-batch",
            "title": "Test batch",
            "rubric_version": 1,
            "created_on": "2026-09-05",
            "completed_on": "2026-09-05",
            "status": "completed",
            "scan_mode": "read-only",
            "selection_method": "Test selection.",
            "rubric_path": "docs/SOURCE-FRESHNESS.md",
            "auditor": {
                "kind": "ai-agent",
                "labels": ["test"],
                "independence": "fresh-context",
                "human_review": False,
            },
            "exam_codes": ["EX-100"],
            "results": [result],
            "summary": validator.source_freshness_summary([result]),
        }
        return (
            {"rubric_version": 1, "batches": [batch]},
            {"EX-100": exam},
            [source],
            [candidate],
            [health],
        )

    def validate_freshness_fixture(
        self,
        catalog: dict[str, object],
        exams: dict[str, dict[str, object]],
        sources: list[dict[str, object]],
        candidates: list[dict[str, object]],
        health: list[dict[str, object]],
    ) -> list[str]:
        errors: list[str] = []
        validator.validate_source_freshness(
            catalog, exams, sources, candidates, health, errors
        )
        return errors

    def test_generated_site_source_tree_is_not_revalidated_as_repository_content(self) -> None:
        self.assertIn(".site-build", validator.IGNORED_MARKDOWN_DIRS)

    def test_maintenance_backups_are_not_validated_as_public_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            scratch = root / ".maintenance" / "run" / "before-repairs"
            scratch.mkdir(parents=True)
            (scratch / "README.md").write_text("[Old link](missing.md)", encoding="utf-8")
            (root / "README.md").write_text("[Public link](missing.md)", encoding="utf-8")
            errors = []
            with patch.object(validator, "ROOT", root):
                validator.validate_markdown(errors)
            self.assertEqual(1, len(errors))
            self.assertIn("Broken local link in README.md", errors[0])

    def test_parses_required_guide_front_matter(self) -> None:
        text = """---
exam_code: GH-900
official_blueprint: https://example.com/gh-900
review_status: ai-generated-draft
---
# Guide
"""
        metadata = validator.parse_front_matter(text)
        self.assertEqual("GH-900", metadata["exam_code"])
        self.assertEqual(
            "https://example.com/gh-900", metadata["official_blueprint"]
        )

    def test_validates_dates_and_public_urls(self) -> None:
        self.assertTrue(validator.valid_date("2026-08-30"))
        self.assertFalse(validator.valid_date("08/30/2026"))
        self.assertTrue(validator.valid_public_url("https://docs.github.com/"))
        self.assertFalse(validator.valid_public_url("docs/private.md"))

    def test_heading_parser_ignores_fenced_code(self) -> None:
        markdown = """# Guide title

## Major section

```bash
# shell comment
## another shell comment
```

### Nested topic
"""
        self.assertEqual([1, 2, 3], validator.markdown_heading_levels(markdown))

    def test_renders_python_friendly_certification_query_seeds(self) -> None:
        certifications = [
            {
                "vendor_id": "example",
                "exam_code": "EX-100",
                "title": "Example Certification",
                "status": "active",
                "review_status": "source-validated",
                "guide_path": "guides/EX-100-example.md",
                "study_guide_url": "https://example.com/ex-100",
            }
        ]

        rendered = validator.render_certification_list(certifications)

        self.assertEqual(
            "vendor_id\texam_code\ttitle\taliases\n"
            "example\tEX-100\tExample Certification\t[]\n",
            rendered,
        )

    def test_alias_export_round_trips_names_without_extra_certification_rows(self) -> None:
        aliases = ['Former "Architect"', 'Architecte avancé; niveau 2']
        records = [{"vendor_id": "example", "exam_code": "EX-100",
                    "title": "Current Architect", "aliases": aliases}]
        rows = list(csv.DictReader(io.StringIO(
            validator.render_certification_list(records)), delimiter="\t"))
        self.assertEqual(len(rows), 1)
        self.assertEqual(list(rows[0]), ["vendor_id", "exam_code", "title", "aliases"])
        self.assertEqual(json.loads(rows[0]["aliases"]), aliases)
        self.assertEqual(rows[0]["exam_code"], "EX-100")

    def test_alias_validation_rejects_ambiguous_or_malformed_names(self) -> None:
        source = {"id": "example-current", "vendor_id": "example",
                  "catalog_url": "https://example.com/certifications",
                  "selection": "Selected credentials", "last_verified": "2026-09-30"}
        row = {"vendor_id": "example", "exam_code": "EX-100",
               "title": "Current Architect", "official_url": "https://example.com/ex",
               "status": "active", "source_id": "example-current"}
        for aliases in ("Former Architect", [""], [" padded "], [False],
                        ["Name\tOther"], ["Former", "former"], ["current architect"]):
            with self.subTest(aliases=aliases):
                record = dict(row, aliases=aliases)
                errors = []
                validator.validate_certification_seed_catalog(
                    {"catalog_sources": [source], "certifications": [record]},
                    [], {"example"}, errors)
                self.assertTrue(any("alias" in error for error in errors), errors)
        errors = []
        validator.validate_certification_seed_catalog(
            {"catalog_sources": [source], "certifications": [
                dict(row, aliases=["Former Architect"])]}, [], {"example"}, errors)
        self.assertFalse(any("alias" in error for error in errors), errors)

    def test_lifecycle_dates_require_sources_and_keep_language_scope(self) -> None:
        source = {"id": "example-current", "vendor_id": "example",
                  "catalog_url": "https://example.com/certifications",
                  "selection": "Selected credentials", "last_verified": "2026-09-30"}
        row = {"vendor_id": "example", "exam_code": "EX-100",
               "title": "Example", "official_url": "https://example.com/ex",
               "status": "active", "source_id": "example-current"}
        update = {"effective_on": "2026-10-14", "language": "en",
                  "source_url": "https://example.com/blueprint"}
        cases = [
            {"checked_on": "yesterday"},
            {"checked_on": "2026-09-30", "blueprint_updates": [dict(update, source_url="")]},
            {"checked_on": "2026-09-30", "blueprint_updates": [update, update]},
            {"checked_on": "2026-09-30", "initial_release":
                {"date": "2026-02-30", "stage": "beta", "source_url": "https://example.com/launch"}},
        ]
        for lifecycle in cases:
            with self.subTest(lifecycle=lifecycle):
                errors = []
                validator.validate_certification_seed_catalog(
                    {"catalog_sources": [source], "certifications": [
                        dict(row, lifecycle=lifecycle)]}, [], {"example"}, errors)
                self.assertTrue(any("lifecycle" in error or "blueprint update" in error
                                    or "initial release" in error for error in errors), errors)
        errors = []
        validator.validate_certification_seed_catalog(
            {"catalog_sources": [source], "certifications": [dict(row, lifecycle={
                "checked_on": "2026-09-30", "blueprint_updates": [
                    update, dict(update, language="ja")]})]}, [], {"example"}, errors)
        self.assertFalse(any("blueprint update" in error for error in errors), errors)

    def test_retirement_metadata_is_validated_and_replacement_is_cataloged(self) -> None:
        source = {
            "id": "example-current",
            "vendor_id": "example",
            "catalog_url": "https://example.com/certifications",
            "selection": "Every current example certification.",
            "last_verified": "2026-08-31",
        }
        retiring = {
            "vendor_id": "example",
            "exam_code": "EX-100",
            "title": "Retiring example",
            "official_url": "https://example.com/ex-100",
            "status": "retirement-announced",
            "retirement_date": "2026-09-30",
            "replacement_exam_code": "EX-200",
            "replacement_official_url": "https://example.com/ex-200",
            "source_id": "example-current",
        }
        replacement = {
            "vendor_id": "example",
            "exam_code": "EX-200",
            "title": "Replacement example",
            "official_url": "https://example.com/ex-200",
            "status": "beta",
            "source_id": "example-current",
        }
        errors: list[str] = []

        validator.validate_certification_seed_catalog(
            {"catalog_sources": [source], "certifications": [retiring, replacement]},
            [],
            {"example"},
            errors,
        )

        lifecycle_errors = [
            error for error in errors if not error.startswith("CERTIFICATIONS.txt is stale")
        ]
        self.assertEqual([], lifecycle_errors)

        missing_date = dict(retiring)
        del missing_date["retirement_date"]
        errors = []
        validator.validate_certification_seed_catalog(
            {
                "catalog_sources": [source],
                "certifications": [missing_date, replacement],
            },
            [],
            {"example"},
            errors,
        )
        self.assertTrue(any("needs a retirement_date" in error for error in errors))

    def test_certification_seed_accepts_vendor_codes_that_begin_with_digits(self) -> None:
        source = {
            "id": "example-current",
            "vendor_id": "example",
            "catalog_url": "https://example.com/certifications",
            "selection": "Every selected example certification.",
            "last_verified": "2026-09-01",
        }
        certification = {
            "vendor_id": "example",
            "exam_code": "220-1201",
            "title": "Example component exam",
            "official_url": "https://example.com/220-1201",
            "status": "active",
            "source_id": "example-current",
        }
        errors: list[str] = []

        validator.validate_certification_seed_catalog(
            {"catalog_sources": [source], "certifications": [certification]},
            [],
            {"example"},
            errors,
        )

        code_errors = [error for error in errors if "exam code" in error]
        self.assertEqual([], code_errors)

    def test_ai_audit_summary_counts_verdicts_and_dispositions(self) -> None:
        results = [
            {"verdict": "pass", "findings": []},
            {
                "verdict": "fix-required",
                "findings": [
                    {"status": "open"},
                    {"status": "resolved"},
                    {"status": "accepted-risk"},
                ],
            },
        ]

        self.assertEqual(
            {
                "guide_count": 2,
                "pass": 1,
                "pass_with_notes": 0,
                "fix_required": 1,
                "blocked": 0,
                "open_findings": 1,
                "closed_findings": 2,
            },
            validator.ai_audit_summary(results),
        )

    def test_ai_audit_rejects_pass_verdict_with_material_open_finding(self) -> None:
        snapshot_path = "data/objective-snapshots/gh-900-official-objectives.txt"
        snapshot = Path(__file__).parents[1] / snapshot_path
        checks = {
            name: {"status": "passed", "notes": "Evidence checked."}
            for name in validator.AI_AUDIT_CHECKS
        }
        result = {
            "exam_code": "GH-900",
            "vendor_id": "github",
            "guide_path": "guides/GH-900-github-foundations.md",
            "blueprint_snapshot_path": snapshot_path,
            "blueprint_snapshot_sha256": sha256(snapshot.read_bytes()).hexdigest(),
            "audited_on": "2026-09-04",
            "verdict": "pass",
            "checks": checks,
            "findings": [
                {
                    "id": "gh-900-material-gap",
                    "check": "objective_coverage",
                    "severity": "medium",
                    "category": "scope-gap",
                    "location": "Part 1",
                    "evidence": "A material objective is not explained.",
                    "recommendation": "Add substantive coverage.",
                    "status": "open",
                }
            ],
            "notes": "Fresh-context semantic audit.",
        }
        errors: list[str] = []

        validator.validate_ai_audit_result(
            result,
            "test-batch",
            {
                "GH-900": {
                    "vendor_id": "github",
                    "guide_path": "guides/GH-900-github-foundations.md",
                }
            },
            errors,
        )

        self.assertTrue(any("verdict is inconsistent" in error for error in errors))

    def audit_validation_fixture(self):
        snapshot_path = "data/objective-snapshots/gh-900-official-objectives.txt"
        snapshot_hash = sha256(
            (Path(__file__).parents[1] / snapshot_path).read_bytes()
        ).hexdigest()
        result = {
            "exam_code": "GH-900",
            "vendor_id": "github",
            "guide_path": "guides/GH-900-github-foundations.md",
            "blueprint_snapshot_path": snapshot_path,
            "blueprint_snapshot_sha256": snapshot_hash,
            "audited_on": "2026-09-05",
            "verdict": "pass",
            "checks": {
                name: {"status": "passed", "notes": "Evidence checked."}
                for name in validator.AI_AUDIT_CHECKS
            },
            "findings": [],
            "notes": "Fresh-context semantic audit.",
        }
        batch = {
            "id": "test-batch",
            "rubric_version": 1,
            "title": "Test batch",
            "created_on": "2026-09-05",
            "status": "completed",
            "completed_on": "2026-09-05",
            "audit_mode": "read-only",
            "rubric_path": "docs/AI-AUDIT.md",
            "selection_method": "One-guide validator test.",
            "auditor": {
                "kind": "ai-agent",
                "human_review": False,
                "independence": "fresh-context",
                "label": "Test agent",
            },
            "exam_codes": ["GH-900"],
            "results": [result],
            "summary": validator.ai_audit_summary([result]),
        }
        exam = {
            "vendor_id": "github",
            "guide_path": "guides/GH-900-github-foundations.md",
            "blueprint_last_checked": "2026-09-05",
        }
        review = {
            "exam_code": "GH-900",
            "review_type": "source-validation",
            "reviewed_on": "2026-09-05",
            "outcome": "blocked",
            "blueprint_snapshot_path": snapshot_path,
            "blueprint_snapshot_sha256": snapshot_hash,
        }
        return {"rubric_version": 1, "batches": [batch]}, {"GH-900": exam}, review

    def test_ai_audit_rejects_pass_against_blocked_source_validation(self) -> None:
        audit_data, exams, review = self.audit_validation_fixture()
        errors: list[str] = []

        validator.validate_ai_audits(
            audit_data,
            exams,
            [review],
            errors,
        )
        self.assertEqual(
            [
                "AI audit batch test-batch/GH-900 cannot pass with a blocked "
                "source-validation record"
            ],
            errors,
        )

    def historical_audit_fixture(self):
        audit_data, exams, historical = self.audit_validation_fixture()
        historical["outcome"] = "passed"
        current = dict(historical, reviewed_on="2026-09-27", outcome="blocked")
        # A later blueprint has different exact bytes and a separate review.
        current["blueprint_snapshot_path"] = "data/objective-snapshots/gh-300-official-objectives.txt"
        current["blueprint_snapshot_sha256"] = sha256(
            (ROOT / current["blueprint_snapshot_path"]).read_bytes()
        ).hexdigest()
        exams["GH-900"]["blueprint_last_checked"] = "2026-09-27"
        return audit_data, exams, historical, current

    def test_historical_audit_preserves_pass_when_current_review_is_blocked(self) -> None:
        data, exams, historical, current = self.historical_audit_fixture()
        for reviews in ([historical, current], [current, historical]):
            with self.subTest(order=[r["reviewed_on"] for r in reviews]):
                errors = []
                validator.validate_ai_audits(data, exams, reviews, errors)
                self.assertEqual([], errors)

    def test_legacy_audit_uses_earliest_preserved_review_after_later_block(self) -> None:
        data, exams, earliest = self.audit_validation_fixture()
        earliest.update(reviewed_on="2026-09-27", outcome="passed")
        current = dict(earliest, reviewed_on="2026-10-28", outcome="blocked")
        exams["GH-900"]["blueprint_last_checked"] = "2026-10-28"
        for reviews in ([earliest, current], [current, earliest]):
            with self.subTest(order=[r["reviewed_on"] for r in reviews]):
                errors = []
                validator.validate_ai_audits(data, exams, reviews, errors)
                self.assertEqual([], errors)

    def test_legacy_audit_does_not_use_later_pass_over_earliest_block(self) -> None:
        data, exams, earliest = self.audit_validation_fixture()
        earliest.update(reviewed_on="2026-09-27", outcome="blocked")
        current = dict(earliest, reviewed_on="2026-10-28", outcome="passed")
        exams["GH-900"]["blueprint_last_checked"] = "2026-10-28"
        errors = []
        validator.validate_ai_audits(data, exams, [current, earliest], errors)
        self.assertEqual(1, len(errors))
        self.assertIn("cannot pass with a blocked", errors[0])

    def test_historical_audit_survives_archival_without_new_current_review(self) -> None:
        data, exams, historical = self.audit_validation_fixture()
        historical.update(reviewed_on="2026-09-27", outcome="passed")
        exams["GH-900"].update(blueprint_last_checked="2026-10-28", status="retired")
        errors = []
        validator.validate_ai_audits(data, exams, [historical], errors)
        self.assertEqual([], errors)

    def test_new_audit_requires_current_review_even_with_old_preserved_pass(self) -> None:
        data, exams, historical = self.audit_validation_fixture()
        historical.update(reviewed_on="2026-09-27", outcome="passed")
        exams["GH-900"]["blueprint_last_checked"] = "2026-10-28"
        data["batches"][0]["results"][0]["audited_on"] = "2026-10-29"
        errors = []
        validator.validate_ai_audits(data, exams, [historical], errors)
        self.assertEqual(1, len(errors))
        self.assertIn("lacks a current source-validation record", errors[0])

    def test_historical_audit_cannot_use_later_pass_to_hide_blocked_review(self) -> None:
        data, exams, historical, current = self.historical_audit_fixture()
        historical["outcome"] = "blocked"
        current["outcome"] = "passed"
        errors = []
        validator.validate_ai_audits(data, exams, [historical, current], errors)
        self.assertEqual(1, len(errors))
        self.assertIn("cannot pass with a blocked", errors[0])

    def test_new_audit_cannot_use_superseded_blueprint(self) -> None:
        data, exams, historical, current = self.historical_audit_fixture()
        current["outcome"] = "passed"
        data["batches"][0]["results"][0]["audited_on"] = "2026-09-28"
        errors = []
        validator.validate_ai_audits(data, exams, [historical, current], errors)
        self.assertEqual(2, len(errors))
        self.assertTrue(all("does not match" in error for error in errors))

    def test_old_audit_needs_preserved_review_for_different_blueprint(self) -> None:
        data, exams, historical, current = self.historical_audit_fixture()
        current["outcome"] = "passed"
        errors = []
        validator.validate_ai_audits(data, exams, [current], errors)
        self.assertEqual(2, len(errors))
        self.assertTrue(all("does not match" in error for error in errors))

    def test_historical_audit_still_checks_actual_snapshot_bytes(self) -> None:
        data, exams, historical, current = self.historical_audit_fixture()
        historical["blueprint_snapshot_sha256"] = "a" * 64
        data["batches"][0]["results"][0]["blueprint_snapshot_sha256"] = "a" * 64
        errors = []
        validator.validate_ai_audits(data, exams, [historical, current], errors)
        self.assertTrue(any("snapshot hash changed" in error for error in errors))

    def test_legacy_audit_without_dated_review_must_match_current_blueprint(self) -> None:
        data, exams, current = self.audit_validation_fixture()
        current.update(reviewed_on="2026-09-27", outcome="passed")
        exams["GH-900"]["blueprint_last_checked"] = "2026-09-27"
        errors = []
        validator.validate_ai_audits(data, exams, [current], errors)
        self.assertEqual([], errors)

    def test_historical_review_keeps_original_link_evidence(self) -> None:
        data, exams, historical, current = self.historical_audit_fixture()
        historical.update(
            id="historical-review",
            guide_path=exams["GH-900"]["guide_path"],
            checks={name: True for name in validator.SOURCE_VALIDATION_CHECKS},
            objective_coverage=[{"objective_group": "Group", "guide_sections": ["Section 1"]}],
            link_evidence={"unique_external_links": 3, "reachable": 2, "access_blocked": 1, "missing_or_error": 0},
        )
        # Today's guide has no external links; the original reviewed guide had 3.
        errors = []
        validator.validate_reviews([historical], exams, {"GH-900": "Updated guide"}, {}, {}, errors)
        self.assertEqual([], errors)
        historical["link_evidence"]["unique_external_links"] = 4
        errors = []
        validator.validate_reviews([historical], exams, {"GH-900": "Updated guide"}, {}, {}, errors)
        self.assertEqual(["Guide review historical-review has invalid historical link evidence"], errors)

    def same_day_review_fixture(self):
        data, exams, old = self.audit_validation_fixture()
        old.update(
            id="old-review", outcome="passed",
            guide_path=exams["GH-900"]["guide_path"],
            checks={name: True for name in validator.SOURCE_VALIDATION_CHECKS},
            objective_coverage=[{"objective_group": "Group", "guide_sections": ["Section"]}],
            link_evidence={"unique_external_links": 3, "reachable": 2, "access_blocked": 1, "missing_or_error": 0},
        )
        new = dict(
            old, id="new-review", outcome="blocked", supersedes_review_id="old-review",
            link_evidence={"unique_external_links": 0, "reachable": 0, "access_blocked": 0, "missing_or_error": 0},
        )
        return data, exams, old, new

    def test_same_day_supersession_preserves_and_checks_old_counts(self) -> None:
        _, exams, old, new = self.same_day_review_fixture()
        errors = []
        validator.validate_reviews([old, new], exams, {"GH-900": "Updated"}, {}, {}, errors)
        self.assertEqual([], errors)
        self.assertEqual(3, old["link_evidence"]["unique_external_links"])
        old["link_evidence"]["unique_external_links"] = 4
        errors = []
        validator.validate_reviews([old, new], exams, {"GH-900": "Updated"}, {}, {}, errors)
        self.assertIn("Guide review old-review has invalid historical link evidence", errors)

    def test_same_day_block_cannot_reuse_superseded_pass(self) -> None:
        _, exams, old, new = self.same_day_review_fixture()
        exams["GH-900"]["review_status"] = "source-validated"
        errors = []
        validator.validate_reviews([old, new], exams, {"GH-900": "Updated"}, {}, {}, errors)
        self.assertEqual(1, len(errors))
        self.assertIn("without a current passed", errors[0])

    def test_review_supersession_rejects_invalid_references(self) -> None:
        _, _, old, new = self.same_day_review_fixture()
        invalid = [
            dict(new, supersedes_review_id="missing"),
            dict(new, supersedes_review_id="new-review"),
            dict(new, exam_code="GH-300"),
            dict(new, review_type="community-review"),
            dict(new, reviewed_on="2026-09-06"),
        ]
        for row in invalid:
            with self.subTest(row=row):
                errors = []
                validator.superseded_source_review_ids([old, row], errors)
                self.assertTrue(any("invalid same-day supersession" in e for e in errors))

    def test_review_supersession_rejects_forks_and_cycles(self) -> None:
        _, _, old, new = self.same_day_review_fixture()
        errors = []
        validator.superseded_source_review_ids([old, new, dict(new, id="fork")], errors)
        self.assertTrue(any("multiple superseding" in e for e in errors))
        errors = []
        validator.superseded_source_review_ids([dict(old, supersedes_review_id="new-review"), new], errors)
        self.assertTrue(any("cycle" in e for e in errors))

    def test_audit_uses_same_day_successor_regardless_of_array_order(self) -> None:
        data, exams, old, new = self.same_day_review_fixture()
        for rows in ([old, new], [new, old]):
            errors = []
            validator.validate_ai_audits(data, exams, rows, errors)
            self.assertEqual(1, len(errors))
            self.assertIn("cannot pass with a blocked", errors[0])

    def test_legacy_audit_keeps_original_earliest_same_day_fallback(self) -> None:
        data, exams, old, new = self.same_day_review_fixture()
        old["reviewed_on"] = new["reviewed_on"] = "2026-09-27"
        exams["GH-900"]["blueprint_last_checked"] = "2026-09-27"
        for rows in ([old, new], [new, old]):
            errors = []
            validator.validate_ai_audits(data, exams, rows, errors)
            self.assertEqual([], errors)

    def test_source_freshness_summary_counts_outcomes_and_dispositions(self) -> None:
        results = [
            {"outcome": "current", "findings": []},
            {
                "outcome": "review-required",
                "findings": [
                    {"disposition": "queued"},
                    {"disposition": "applied"},
                    {"disposition": "no-action"},
                ],
            },
            {
                "outcome": "blocked",
                "findings": [{"disposition": "blocked"}],
            },
        ]

        self.assertEqual(
            {
                "exam_count": 3,
                "current": 1,
                "review_required": 1,
                "blocked": 1,
                "queued_findings": 1,
                "applied_findings": 1,
                "no_action_findings": 1,
                "blocked_findings": 1,
            },
            validator.source_freshness_summary(results),
        )

    def test_freshness_rejects_queued_finding_on_passed_check(self) -> None:
        fixture = self.freshness_fixture()
        catalog = fixture[0]
        result = catalog["batches"][0]["results"][0]
        result["checks"]["official_release_channels"]["status"] = "passed"

        errors = self.validate_freshness_fixture(*fixture)

        self.assertTrue(any("conflicts with its check state" in error for error in errors))

    def test_freshness_binds_candidates_and_sources_to_affected_exams(self) -> None:
        fixture = self.freshness_fixture()
        fixture[3][0]["suggested_exams"] = []

        candidate_errors = self.validate_freshness_fixture(*fixture)

        self.assertTrue(
            any("affected exams do not match its candidate" in error for error in candidate_errors)
        )

        applied_fixture = deepcopy(self.freshness_fixture())
        catalog, _, sources, _, _ = applied_fixture
        result = catalog["batches"][0]["results"][0]
        finding = result["findings"][0]
        finding.update(
            {
                "url": "https://example.com/current",
                "catalog_status": "registered",
                "disposition": "applied",
                "source_id": "official-source",
                "resolution": "Applied.",
            }
        )
        del finding["candidate_id"]
        result["checks"]["official_release_channels"]["status"] = "passed"
        result["outcome"] = "current"
        sources[0]["supported_exams"] = []
        catalog["batches"][0]["summary"] = validator.source_freshness_summary([result])

        source_errors = self.validate_freshness_fixture(*applied_fixture)

        self.assertTrue(
            any("affected exams do not match its source" in error for error in source_errors)
        )

    def test_freshness_accepts_registered_canonical_alias(self) -> None:
        fixture = self.freshness_fixture()
        catalog = fixture[0]
        result = catalog["batches"][0]["results"][0]
        finding = result["findings"][0]
        finding.update(
            {
                "url": "https://example.com/current",
                "catalog_status": "registered",
                "disposition": "applied",
                "source_id": "official-source",
                "resolution": "Applied.",
            }
        )
        del finding["candidate_id"]
        result["checks"]["official_release_channels"]["status"] = "passed"
        result["outcome"] = "current"
        catalog["batches"][0]["summary"] = validator.source_freshness_summary([result])

        errors = self.validate_freshness_fixture(*fixture)

        self.assertEqual([], errors)

    def test_freshness_rejects_conflicting_disposition_fields(self) -> None:
        fixture = self.freshness_fixture()
        catalog = fixture[0]
        finding = catalog["batches"][0]["results"][0]["findings"][0]
        finding["source_id"] = "official-source"
        finding["resolution"] = "Contradictory queued resolution."

        queued_errors = self.validate_freshness_fixture(*fixture)

        self.assertTrue(
            any("queued disposition has conflicting fields" in error for error in queued_errors)
        )

        applied_fixture = self.freshness_fixture()
        catalog = applied_fixture[0]
        result = catalog["batches"][0]["results"][0]
        finding = result["findings"][0]
        finding.update(
            {
                "url": "https://example.com/current",
                "catalog_status": "registered",
                "disposition": "applied",
                "source_id": "official-source",
                "resolution": "Applied.",
            }
        )
        result["checks"]["official_release_channels"]["status"] = "passed"
        result["outcome"] = "current"
        catalog["batches"][0]["summary"] = validator.source_freshness_summary([result])

        applied_errors = self.validate_freshness_fixture(*applied_fixture)

        self.assertTrue(
            any("applied disposition has conflicting fields" in error for error in applied_errors)
        )

    def test_freshness_does_not_treat_rejected_candidate_as_queued(self) -> None:
        fixture = self.freshness_fixture()
        catalog = fixture[0]
        fixture[3][0]["review_status"] = "rejected"
        result = catalog["batches"][0]["results"][0]
        finding = result["findings"][0]
        finding["disposition"] = "no-action"
        finding["resolution"] = "Rejected after review."
        del finding["candidate_id"]
        result["checks"]["official_release_channels"]["status"] = "passed"
        result["outcome"] = "current"
        catalog["batches"][0]["summary"] = validator.source_freshness_summary([result])

        errors = self.validate_freshness_fixture(*fixture)

        self.assertTrue(any("catalog status is stale" in error for error in errors))

    def test_canonical_alias_requires_matching_health_url(self) -> None:
        fixture = self.freshness_fixture()
        sources = fixture[2]
        health = fixture[4]
        health[0]["url"] = "https://unrelated.example/source"

        all_aliases, aliases_by_id = validator.registered_url_aliases(sources, health)

        self.assertNotIn("https://example.com/current", all_aliases)
        self.assertEqual({"https://example.com/old"}, aliases_by_id["official-source"])

    def test_freshness_rejects_future_scan_chronology(self) -> None:
        fixture = self.freshness_fixture()
        catalog = fixture[0]
        result = catalog["batches"][0]["results"][0]
        result["scanned_on"] = "2099-01-01"

        errors = self.validate_freshness_fixture(*fixture)

        self.assertTrue(any("scanned_on cannot be in the future" in error for error in errors))
        self.assertTrue(any("scanned_on follows completed_on" in error for error in errors))

    def test_source_freshness_schema_is_applied(self) -> None:
        schema = json.loads(
            (Path(__file__).parents[1] / "schemas/source-freshness-catalog.schema.json").read_text(
                encoding="utf-8"
            )
        )
        errors: list[str] = []

        validator.validate_json_schema(
            {"schema_version": 1, "rubric_version": 1, "batches": [], "extra": True},
            schema,
            "test catalog",
            errors,
        )

        self.assertTrue(any("schema violation" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
