#!/usr/bin/env python3
"""Validate catalogs, guide metadata, Markdown fences, and local links."""

from __future__ import annotations

from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlparse

from objective_adapter_registry import OBJECTIVE_ADAPTER_NAMES, inventory_errors
from certification_lifecycle import render_lifecycle_page


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")
REVIEW_STATES = {
    "ai-generated-draft",
    "source-validated",
    "community-reviewed",
    "review-required",
    "retired",
}
EXAM_STATUSES = {"active", "beta", "changing", "announced", "availability-unverified", "legacy", "retired"}
EXAM_LEVELS = {"beginner", "intermediate", "expert"}
UPCOMING_CHANGE_STATUSES = {
    "none-announced",
    "unverified",
    "scheduled",
    "retirement-announced",
}
SOURCE_CANDIDATE_STATES = {"queued", "in-review", "rejected"}
SOURCE_ACCESS_MODELS = {"public", "free-account", "partner-restricted", "paid"}
SOURCE_VALIDATION_CHECKS = {
    "official_objectives_mapped",
    "material_claims_sourced",
    "volatile_claims_labeled",
    "links_and_local_references_valid",
    "exam_integrity_policy_passed",
}
AI_AUDIT_CHECKS = {
    "official_scope",
    "objective_coverage",
    "material_claim_support",
    "exam_contract_integrity",
    "technical_coherence",
    "volatility_and_lifecycle",
    "lab_safety_and_feasibility",
    "readiness_check_quality",
    "review_evidence_accuracy",
    "duplication_and_contamination",
}
AI_AUDIT_CHECK_STATES = {"passed", "failed", "blocked", "not-applicable"}
AI_AUDIT_VERDICTS = {"pass", "pass-with-notes", "fix-required", "blocked"}
AI_AUDIT_SEVERITIES = {"info", "low", "medium", "high", "critical"}
AI_AUDIT_FINDING_STATES = {"open", "resolved", "accepted-risk", "dismissed"}
AI_AUDIT_CATEGORIES = {
    "scope-gap",
    "unsupported-claim",
    "technical-error",
    "stale-content",
    "source-mismatch",
    "exam-contract",
    "lab-safety",
    "readiness-check",
    "review-evidence",
    "duplication",
    "cross-vendor-contamination",
    "accessibility",
    "other",
}
AI_AUDIT_MAX_BATCH_SIZE = 12
SOURCE_FRESHNESS_CHECKS = {
    "official_blueprint_and_lifecycle",
    "official_product_documentation",
    "official_release_channels",
    "catalog_comparison",
    "contradiction_and_gap_review",
}
SOURCE_FRESHNESS_CHECK_STATES = {"passed", "finding", "blocked", "not-applicable"}
SOURCE_FRESHNESS_OUTCOMES = {"current", "review-required", "blocked"}
SOURCE_FRESHNESS_CATEGORIES = {
    "new-source",
    "updated-source",
    "renamed-feature",
    "lifecycle-change",
    "preview-status",
    "redirect",
    "objective-change",
    "documentation-gap",
    "other",
}
SOURCE_FRESHNESS_SOURCE_TYPES = {
    "exam-blueprint",
    "credential-page",
    "product-documentation",
    "official-training",
    "release-notes",
    "retirement-notice",
    "official-announcement",
}
SOURCE_FRESHNESS_DISPOSITIONS = {"queued", "applied", "no-action", "blocked"}
SOURCE_FRESHNESS_MAX_BATCH_SIZE = 12
FIRST_PARTY_SOURCE_TYPES = {
    "architecture-guidance",
    "credential-page",
    "exam-blueprint",
    "hands-on-lab",
    "independent-assessment",
    "lifecycle-announcement",
    "official-announcement",
    "official-certification",
    "official-certification-page",
    "official-documentation",
    "official-guidance",
    "official-learning-path",
    "official-policy",
    "official-practice",
    "official-reference",
    "official-training",
    "official-video",
    "product-documentation",
    "program-policy",
    "release-notes",
    "security-guidance",
}
CANONICAL_GUIDE_SOURCE_TYPES = {
    "exam-blueprint",
    "official-certification-page",
    "official-training",
}
GUIDE_METADATA = {
    "exam_code",
    "vendor_id",
    "official_blueprint",
    "content_basis",
    "generation_method",
    "authority",
    "review_status",
    "last_verified",
    "upcoming_change_status",
    "upcoming_change_checked",
}
IGNORED_MARKDOWN_DIRS = {".git", ".maintenance", ".learning-output", ".site-build", ".venv", "site", "__pycache__"}
IGNORED_MARKDOWN_FILES = {Path("docs/initialChat.md")}
CERTIFICATION_LIST_PATH = ROOT / "CERTIFICATIONS.txt"
CERTIFICATION_LIST_COLUMNS = (
    "vendor_id",
    "exam_code",
    "title",
    "aliases",
)
CERTIFICATION_SEED_STATUSES = {
    "active",
    "beta",
    "legacy",
    "announced",
    "availability-unverified",
    "retirement-announced",
    "retired",
}


def markdown_heading_levels(markdown: str) -> list[int]:
    """Return Markdown heading levels while ignoring fenced code examples."""

    levels: list[int] = []
    fence_marker: str | None = None
    for line in markdown.splitlines():
        fence = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence:
            marker = fence.group(1)[0]
            if fence_marker is None:
                fence_marker = marker
            elif fence_marker == marker:
                fence_marker = None
            continue
        if fence_marker is not None:
            continue
        heading = re.match(r"^(#{1,6})\s+", line)
        if heading:
            levels.append(len(heading.group(1)))
    return levels


def render_certification_list(certifications: object) -> str:
    """Render stable query seeds for downstream enrichment scripts."""
    lines = ["\t".join(CERTIFICATION_LIST_COLUMNS)]
    if not isinstance(certifications, list):
        return "\n".join(lines) + "\n"

    catalog_keys = (
        "vendor_id",
        "exam_code",
        "title",
    )
    for certification in certifications:
        if not isinstance(certification, dict):
            continue
        values = []
        for key in catalog_keys:
            value = certification.get(key, "")
            text = value if isinstance(value, str) else str(value)
            values.append(
                text.replace("\t", " ").replace("\r", " ").replace("\n", " ")
            )
        aliases = certification.get("aliases", [])
        values.append(json.dumps(aliases, ensure_ascii=False, separators=(",", ":")))
        lines.append("\t".join(values))
    return "\n".join(lines) + "\n"


def validate_certification_seed_catalog(
    seed_data: dict[str, object],
    exams: list[object],
    vendor_ids: set[str],
    errors: list[str],
) -> None:
    """Validate the broader research inventory and its generated TSV export."""
    catalog_sources = seed_data.get("catalog_sources", [])
    certifications = seed_data.get("certifications", [])
    if not isinstance(catalog_sources, list) or not catalog_sources:
        errors.append(
            "config/certification-seeds.json must contain a non-empty "
            "catalog_sources array"
        )
        return
    if not isinstance(certifications, list) or not certifications:
        errors.append(
            "config/certification-seeds.json must contain a non-empty "
            "certifications array"
        )
        return

    source_vendors: dict[str, str] = {}
    for source in catalog_sources:
        if not isinstance(source, dict):
            errors.append("Each certification seed catalog source must be an object")
            continue
        source_id = source.get("id")
        vendor_id = source.get("vendor_id")
        if not isinstance(source_id, str) or not source_id:
            errors.append("Each certification seed catalog source needs an id")
            continue
        if source_id in source_vendors:
            errors.append(f"Duplicate certification seed source id: {source_id}")
            continue
        if vendor_id not in vendor_ids:
            errors.append(
                f"Certification seed source {source_id} uses unknown vendor: "
                f"{vendor_id}"
            )
        if not valid_public_url(source.get("catalog_url")):
            errors.append(
                f"Certification seed source {source_id} needs a public catalog URL"
            )
        if not isinstance(source.get("selection"), str) or not source["selection"]:
            errors.append(
                f"Certification seed source {source_id} needs a selection rule"
            )
        if not valid_date(source.get("last_verified")):
            errors.append(
                f"Certification seed source {source_id} has an invalid "
                "last_verified date"
            )
        source_vendors[source_id] = str(vendor_id)

    seed_keys: set[tuple[str, str]] = set()
    replacement_refs: list[tuple[str, str, str]] = []
    for certification in certifications:
        if not isinstance(certification, dict):
            errors.append("Each certification seed must be an object")
            continue
        vendor_id = certification.get("vendor_id")
        exam_code = certification.get("exam_code")
        title = certification.get("title")
        source_id = certification.get("source_id")
        if not isinstance(vendor_id, str) or vendor_id not in vendor_ids:
            errors.append(
                f"Certification seed {exam_code} uses unknown vendor: {vendor_id}"
            )
            continue
        if not isinstance(exam_code, str) or not re.fullmatch(
            r"[A-Z0-9][A-Z0-9_-]+", exam_code
        ):
            errors.append(f"Invalid certification seed exam code: {exam_code}")
            continue
        key = (vendor_id, exam_code)
        if key in seed_keys:
            errors.append(f"Duplicate certification seed: {vendor_id}/{exam_code}")
        seed_keys.add(key)
        if not isinstance(title, str) or not title:
            errors.append(f"Certification seed {exam_code} needs a title")
        aliases = certification.get("aliases", [])
        if not isinstance(aliases, list):
            errors.append(f"Certification seed {exam_code} aliases must be a list")
        else:
            names = {title.casefold()} if isinstance(title, str) else set()
            for alias in aliases:
                if (
                    not isinstance(alias, str)
                    or not alias.strip()
                    or alias != alias.strip()
                    or any(ord(character) < 32 for character in alias)
                ):
                    errors.append(f"Certification seed {exam_code} has an invalid alias")
                elif alias.casefold() in names:
                    errors.append(f"Certification seed {exam_code} has a duplicate alias")
                else:
                    names.add(alias.casefold())
        lifecycle = certification.get("lifecycle")
        if lifecycle is not None:
            if not isinstance(lifecycle, dict):
                errors.append(f"Certification seed {exam_code} lifecycle must be an object")
            else:
                if not valid_date(lifecycle.get("checked_on")):
                    errors.append(f"Certification seed {exam_code} needs lifecycle checked_on")
                source_urls = lifecycle.get("source_urls", [])
                if not isinstance(source_urls, list) or any(
                    not valid_public_url(url) for url in source_urls
                ):
                    errors.append(f"Certification seed {exam_code} needs public lifecycle source URLs")
                updates = lifecycle.get("blueprint_updates", [])
                if not isinstance(updates, list):
                    errors.append(f"Certification seed {exam_code} blueprint_updates must be a list")
                    updates = []
                update_keys = set()
                for update in updates:
                    if not isinstance(update, dict) or not (
                        valid_date(update.get("effective_on"))
                        and isinstance(update.get("language"), str)
                        and update["language"].strip()
                        and valid_public_url(update.get("source_url"))
                    ):
                        errors.append(f"Certification seed {exam_code} has an invalid blueprint update")
                        continue
                    update_key = (update["effective_on"], update["language"])
                    if update_key in update_keys:
                        errors.append(f"Certification seed {exam_code} has a duplicate blueprint update")
                    update_keys.add(update_key)
                release = lifecycle.get("initial_release")
                if release is not None and (
                    not isinstance(release, dict)
                    or not valid_date(release.get("date"))
                    or release.get("stage") not in {"beta", "general-availability"}
                    or ("scope" in release and (
                        not isinstance(release["scope"], str)
                        or not release["scope"].strip()))
                    or not valid_public_url(release.get("source_url"))
                ):
                    errors.append(f"Certification seed {exam_code} has an invalid initial release")
        if not valid_public_url(certification.get("official_url")):
            errors.append(f"Certification seed {exam_code} needs an official URL")
        status = certification.get("status")
        if status not in CERTIFICATION_SEED_STATUSES:
            errors.append(f"Certification seed {exam_code} has an invalid status")
        retirement_date = certification.get("retirement_date")
        for field in ("retirement_scope", "retirement_source_url"):
            if field in certification and not retirement_date:
                errors.append(f"Certification seed {exam_code} has {field} without retirement_date")
        if "retirement_source_url" in certification and not valid_public_url(
            certification["retirement_source_url"]
        ):
            errors.append(f"Certification seed {exam_code} needs a public retirement source URL")
        if status in {"retirement-announced", "retired"}:
            if not valid_date(retirement_date):
                errors.append(
                    f"Certification seed {exam_code} needs a retirement_date "
                    f"when status is {status}"
                )
        elif retirement_date is not None:
            errors.append(
                f"Certification seed {exam_code} has retirement_date without a "
                "retirement lifecycle status"
            )
        replacement_code = certification.get("replacement_exam_code")
        replacement_url = certification.get("replacement_official_url")
        if (replacement_code is None) != (replacement_url is None):
            errors.append(
                f"Certification seed {exam_code} must provide replacement_exam_code "
                "and replacement_official_url together"
            )
        elif replacement_code is not None:
            if not isinstance(replacement_code, str) or not re.fullmatch(
                r"[A-Z][A-Z0-9-]+", replacement_code
            ):
                errors.append(
                    f"Certification seed {exam_code} has an invalid replacement exam code"
                )
            elif not valid_public_url(replacement_url):
                errors.append(
                    f"Certification seed {exam_code} needs a public replacement URL"
                )
            else:
                replacement_refs.append((vendor_id, exam_code, replacement_code))
        if not isinstance(source_id, str) or source_id not in source_vendors:
            errors.append(
                f"Certification seed {exam_code} references unknown source: "
                f"{source_id}"
            )
        elif source_vendors[source_id] != vendor_id:
            errors.append(
                f"Certification seed {exam_code} and source {source_id} use "
                "different vendors"
            )

    for vendor_id, exam_code, replacement_code in replacement_refs:
        if (vendor_id, replacement_code) not in seed_keys:
            errors.append(
                f"Certification seed {exam_code} references replacement "
                f"{replacement_code}, which is not in the seed catalog"
            )

    published_keys = {
        (str(exam.get("vendor_id")), str(exam.get("code")))
        for exam in exams
        if isinstance(exam, dict)
    }
    missing_published = published_keys.difference(seed_keys)
    if missing_published:
        errors.append(
            "Certification seed catalog is missing published guides: "
            + ", ".join(
                f"{vendor_id}/{exam_code}"
                for vendor_id, exam_code in sorted(missing_published)
            )
        )

    expected_certification_list = render_certification_list(certifications)
    try:
        actual_certification_list = CERTIFICATION_LIST_PATH.read_text(
            encoding="utf-8"
        )
    except OSError as exc:
        errors.append(f"Unable to read CERTIFICATIONS.txt: {exc}")
    else:
        if actual_certification_list != expected_certification_list:
            errors.append(
                "CERTIFICATIONS.txt is stale; run "
                "python scripts/generate_certification_list.py"
            )

    lifecycle_as_of = seed_data.get("lifecycle_as_of")
    if lifecycle_as_of is not None:
        if not valid_date(lifecycle_as_of):
            errors.append("Certification inventory needs a valid lifecycle_as_of date")
        else:
            try:
                expected = render_lifecycle_page(seed_data)
                actual = (ROOT / "docs/CERTIFICATION-LIFECYCLE.md").read_text(encoding="utf-8")
                if actual != expected:
                    errors.append("Certification lifecycle page is stale; run python scripts/generate_certification_lifecycle.py")
            except (OSError, TypeError, ValueError, KeyError) as exc:
                errors.append(f"Unable to validate certification lifecycle page: {exc}")


def load_json(path: Path, errors: list[str]) -> dict[str, object]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")
        return {}
    if not isinstance(data, dict):
        errors.append(f"Expected a JSON object in {path.relative_to(ROOT)}")
        return {}
    return data


def valid_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def valid_public_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def is_public_first_party_source(source: dict[str, object]) -> bool:
    authority = source.get("authority_class")
    return (
        isinstance(authority, int)
        and authority <= 3
        and source.get("access_model") == "public"
        and source.get("source_type") in FIRST_PARTY_SOURCE_TYPES
    )


def registered_url_aliases(
    sources: list[dict[str, object]],
    health_records: list[dict[str, object]],
) -> tuple[set[str], dict[str, set[str]]]:
    """Return registered URLs plus trustworthy redirect/canonical aliases."""

    aliases_by_id: dict[str, set[str]] = {}
    for source in sources:
        source_id = str(source.get("id", ""))
        source_url = source.get("url")
        if source_id and valid_public_url(source_url):
            aliases_by_id[source_id] = {str(source_url)}
    for health in health_records:
        source_id = str(health.get("id", ""))
        aliases = aliases_by_id.get(source_id)
        if (
            aliases is None
            or health.get("status") != "ok"
            or health.get("url") not in aliases
        ):
            continue
        for field in ("final_url", "canonical_url"):
            url = health.get(field)
            if valid_public_url(url):
                aliases.add(str(url))
    return set().union(*aliases_by_id.values()) if aliases_by_id else set(), aliases_by_id


def validate_json_schema(
    instance: dict[str, object],
    schema: dict[str, object],
    label: str,
    errors: list[str],
) -> None:
    """Apply a catalog schema, including date/URI format checks."""

    try:
        from jsonschema import Draft202012Validator, FormatChecker, SchemaError
    except ImportError:
        errors.append(f"Cannot validate {label}: install requirements-site.txt")
        return
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        errors.append(f"Invalid schema for {label}: {exc.message}")
        return
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for failure in sorted(
        validator.iter_errors(instance),
        key=lambda item: tuple(str(part) for part in item.absolute_path),
    ):
        location = ".".join(str(part) for part in failure.absolute_path) or "<root>"
        errors.append(f"{label} schema violation at {location}: {failure.message}")


CATALOG_SCHEMAS = {
    "config/certification-discovery.json": "schemas/certification-discovery.schema.json",
    "data/certification-discovery-baseline.json": "schemas/certification-discovery-baseline.schema.json",
    "config/certification-seeds.json": "schemas/certification-seed-catalog.schema.json",
    "config/exams.json": "schemas/exam-catalog.schema.json",
    "config/collections.json": "schemas/collection-catalog.schema.json",
    "config/objective-monitor-limitations.json": "schemas/objective-monitor-limitation-catalog.schema.json",
    "data/ai-audits.json": "schemas/ai-audit-catalog.schema.json",
    "data/source-candidates.json": "schemas/source-candidate-catalog.schema.json",
    "data/source-freshness.json": "schemas/source-freshness-catalog.schema.json",
    "data/reviews.json": "schemas/review-catalog.schema.json",
    "data/deep-reviews.json": "schemas/deep-review-catalog.schema.json",
    "data/vendors.json": "schemas/vendor-catalog.schema.json",
    "data/sources.json": "schemas/source-catalog.schema.json",
    "data/source-health.json": "schemas/source-health.schema.json",
}


def load_validated_catalogs(errors: list[str]) -> dict[str, dict[str, object]]:
    """Validate every trusted catalog before semantic consumers inspect its shape."""
    catalogs = {}
    for catalog_path, schema_path in CATALOG_SCHEMAS.items():
        catalog = load_json(ROOT / catalog_path, errors)
        schema = load_json(ROOT / schema_path, errors)
        validate_json_schema(catalog, schema, catalog_path, errors)
        catalogs[catalog_path] = catalog
    return catalogs


def source_health_index(
    rows: list[dict[str, object]], errors: list[str]
) -> dict[str, dict[str, object]]:
    """Check key uniqueness before any health-row reduction or alias lookup."""
    by_id: dict[str, dict[str, object]] = {}
    for row in rows:
        source_id = str(row["id"])
        if source_id in by_id:
            errors.append(f"Duplicate source-health id: {source_id}")
        else:
            by_id[source_id] = row
    return by_id


def parse_front_matter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}
    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}
    metadata: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip()
    return metadata


def validate_source_candidates(
    candidates: object,
    source_ids: set[str],
    source_urls: set[str],
    exam_codes: set[str],
    errors: list[str],
) -> None:
    if not isinstance(candidates, list):
        errors.append("data/source-candidates.json must contain a candidates array")
        return

    candidate_ids: set[str] = set()
    candidate_urls: set[str] = set()
    required = {
        "id",
        "title",
        "url",
        "added_on",
        "suggested_exams",
        "reason",
        "review_status",
    }
    for candidate in candidates:
        if not isinstance(candidate, dict):
            errors.append("Each source candidate must be an object")
            continue
        candidate_id = candidate.get("id", "<unknown>")
        missing = required.difference(candidate)
        if missing:
            errors.append(
                f"Source candidate {candidate_id} missing fields: "
                + ", ".join(sorted(missing))
            )
            continue
        if not isinstance(candidate_id, str) or not re.fullmatch(
            r"[a-z0-9-]+", candidate_id
        ):
            errors.append(f"Source candidate has invalid id: {candidate_id}")
            continue
        if candidate_id in candidate_ids:
            errors.append(f"Duplicate source candidate id: {candidate_id}")
        if candidate_id in source_ids:
            errors.append(f"Source candidate id already approved: {candidate_id}")
        candidate_ids.add(candidate_id)

        title = candidate.get("title")
        reason = candidate.get("reason")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"Source candidate {candidate_id} needs a title")
        if not isinstance(reason, str) or not reason.strip():
            errors.append(f"Source candidate {candidate_id} needs a reason")
        if not valid_date(candidate.get("added_on")):
            errors.append(f"Source candidate {candidate_id} has invalid added_on")

        url = candidate.get("url")
        if not valid_public_url(url):
            errors.append(f"Source candidate {candidate_id} has an invalid URL")
        elif url in source_urls:
            errors.append(f"Source candidate URL is already approved: {candidate_id}")
        elif url in candidate_urls:
            errors.append(f"Duplicate source candidate URL: {candidate_id}")
        else:
            candidate_urls.add(str(url))

        suggested_exams = candidate.get("suggested_exams")
        if not isinstance(suggested_exams, list):
            errors.append(f"Source candidate {candidate_id} needs suggested_exams")
        else:
            if len(suggested_exams) != len(set(suggested_exams)):
                errors.append(
                    f"Source candidate {candidate_id} has duplicate suggested exams"
                )
            unknown = set(suggested_exams).difference(exam_codes)
            if unknown:
                errors.append(
                    f"Source candidate {candidate_id} references unknown exams: "
                    + ", ".join(sorted(unknown))
                )

        status = candidate.get("review_status")
        if status not in SOURCE_CANDIDATE_STATES:
            errors.append(
                f"Source candidate {candidate_id} has invalid review status: {status}"
            )
        if status == "rejected":
            if not valid_date(candidate.get("reviewed_on")):
                errors.append(
                    f"Rejected source candidate {candidate_id} needs reviewed_on"
                )
            review_notes = candidate.get("review_notes")
            if not isinstance(review_notes, str) or not review_notes.strip():
                errors.append(
                    f"Rejected source candidate {candidate_id} needs review_notes"
                )


def superseded_source_review_ids(reviews: list, errors: list[str]) -> set[str]:
    """Preserve earlier same-day evidence through explicit, unambiguous lineage."""
    rows = {
        row["id"]: row for row in reviews
        if isinstance(row, dict) and isinstance(row.get("id"), str)
    }
    successors: dict[str, str] = {}
    for row in reviews:
        if not isinstance(row, dict) or "supersedes_review_id" not in row:
            continue
        prior_id = row["supersedes_review_id"]
        prior = rows.get(prior_id) if isinstance(prior_id, str) else None
        if (
            prior is None or prior_id == row.get("id")
            or prior.get("exam_code") != row.get("exam_code")
            or prior.get("review_type") != "source-validation"
            or row.get("review_type") != "source-validation"
            or not valid_date(row.get("reviewed_on"))
            or prior.get("reviewed_on") != row.get("reviewed_on")
        ):
            errors.append(f"Guide review {row.get('id')} has invalid same-day supersession")
            continue
        if prior_id in successors:
            errors.append(f"Guide review {prior_id} has multiple superseding reviews")
            continue
        successors[prior_id] = str(row.get("id"))
    for start in successors:
        seen: set[str] = set()
        current = start
        while current in successors:
            if current in seen:
                errors.append(f"Guide review supersession cycle at {start}")
                break
            seen.add(current)
            current = successors[current]
    return set(successors)


def validate_reviews(
    reviews: object,
    exam_by_code: dict[str, dict[str, object]],
    guide_text_by_code: dict[str, str],
    source_id_by_url: dict[str, str],
    health_by_id: dict[str, dict[str, object]],
    errors: list[str],
) -> None:
    if not isinstance(reviews, list):
        errors.append("data/reviews.json must contain a reviews array")
        return

    superseded = superseded_source_review_ids(reviews, errors)
    review_ids: set[str] = set()
    passed_source_reviews: dict[str, list[dict[str, object]]] = {}
    required = {
        "id",
        "exam_code",
        "guide_path",
        "review_type",
        "reviewed_on",
        "outcome",
        "blueprint_snapshot_path",
        "blueprint_snapshot_sha256",
        "objective_coverage",
        "checks",
        "link_evidence",
    }
    for review in reviews:
        if not isinstance(review, dict):
            errors.append("Each guide review must be an object")
            continue
        review_id = review.get("id", "<unknown>")
        missing = required.difference(review)
        if missing:
            errors.append(
                f"Guide review {review_id} missing fields: "
                + ", ".join(sorted(missing))
            )
            continue
        if not isinstance(review_id, str) or not re.fullmatch(
            r"[a-z0-9-]+", review_id
        ):
            errors.append(f"Guide review has invalid id: {review_id}")
            continue
        if review_id in review_ids:
            errors.append(f"Duplicate guide review id: {review_id}")
        review_ids.add(review_id)

        code = review.get("exam_code")
        exam = exam_by_code.get(str(code))
        if exam is None:
            errors.append(f"Guide review {review_id} references unknown exam: {code}")
            continue
        if review.get("guide_path") != exam.get("guide_path"):
            errors.append(f"Guide review {review_id} has the wrong guide path")
        if not valid_date(review.get("reviewed_on")):
            errors.append(f"Guide review {review_id} has an invalid reviewed_on date")
        if review.get("review_type") not in {"source-validation", "community-review"}:
            errors.append(f"Guide review {review_id} has an invalid review type")
        if review.get("outcome") not in {"passed", "blocked"}:
            errors.append(f"Guide review {review_id} has an invalid outcome")

        coverage = review.get("objective_coverage")
        if not isinstance(coverage, list) or not coverage:
            errors.append(f"Guide review {review_id} needs objective coverage")
        else:
            for item in coverage:
                if not isinstance(item, dict) or not isinstance(
                    item.get("objective_group"), str
                ) or not item.get("objective_group"):
                    errors.append(
                        f"Guide review {review_id} has invalid objective coverage"
                    )
                    break
                sections = item.get("guide_sections")
                if not isinstance(sections, list) or not sections:
                    errors.append(
                        f"Guide review {review_id} has empty guide-section coverage"
                    )
                    break

        checks = review.get("checks")
        if not isinstance(checks, dict) or set(checks) != SOURCE_VALIDATION_CHECKS:
            errors.append(f"Guide review {review_id} has incomplete checks")
        elif review.get("outcome") == "passed" and not all(
            value is True for value in checks.values()
        ):
            errors.append(f"Passed guide review {review_id} has a failed check")

        raw_snapshot = review.get("blueprint_snapshot_path")
        if not isinstance(raw_snapshot, str):
            errors.append(f"Guide review {review_id} has an invalid snapshot path")
        else:
            snapshot = (ROOT / raw_snapshot).resolve()
            if ROOT != snapshot and ROOT not in snapshot.parents:
                errors.append(f"Guide review {review_id} snapshot escapes repository")
            elif not snapshot.is_file():
                errors.append(f"Guide review {review_id} snapshot is missing")
            else:
                actual_hash = sha256(snapshot.read_bytes()).hexdigest()
                if actual_hash != review.get("blueprint_snapshot_sha256"):
                    errors.append(
                        f"Guide review {review_id} blueprint snapshot hash changed"
                    )

        guide_text = guide_text_by_code.get(str(code), "")
        guide_urls = {
            target.strip().strip("<>")
            for target in MARKDOWN_LINK.findall(guide_text)
            if target.startswith(("http://", "https://"))
        }
        unregistered = guide_urls.difference(source_id_by_url)
        if unregistered:
            errors.append(
                f"Guide review {review_id} has unregistered sources: "
                + ", ".join(sorted(unregistered))
            )
        health_rows = [
            health_by_id.get(source_id_by_url[url], {})
            for url in guide_urls
            if url in source_id_by_url
        ]
        expected_evidence = {
            "unique_external_links": len(guide_urls),
            "reachable": sum(row.get("status") == "ok" for row in health_rows),
            "access_blocked": sum(
                row.get("status") == "blocked" for row in health_rows
            ),
            "missing_or_error": sum(
                row.get("status") in {"missing", "error"} for row in health_rows
            ),
        }
        historical = review_id in superseded or (
            valid_date(review.get("reviewed_on"))
            and valid_date(exam.get("blueprint_last_checked"))
            and review["reviewed_on"] < exam["blueprint_last_checked"]
        )
        # Historical link counts describe the guide and source health at that
        # review, not today's guide. Still check their internal consistency.
        evidence = review.get("link_evidence")
        if historical:
            fields = ("unique_external_links", "reachable", "access_blocked", "missing_or_error")
            if (
                not isinstance(evidence, dict)
                or not all(type(evidence.get(key)) is int and evidence[key] >= 0 for key in fields)
                or evidence[fields[0]] != sum(evidence[key] for key in fields[1:])
            ):
                errors.append(f"Guide review {review_id} has invalid historical link evidence")
        elif evidence != expected_evidence:
            errors.append(f"Guide review {review_id} link evidence is stale")

        if (
            review.get("review_type") == "source-validation"
            and review.get("outcome") == "passed"
            and review_id not in superseded
        ):
            passed_source_reviews.setdefault(str(code), []).append(review)

    for code, exam in exam_by_code.items():
        if exam.get("review_status") not in {"source-validated", "community-reviewed"}:
            continue
        current = [
            review
            for review in passed_source_reviews.get(code, [])
            if review.get("reviewed_on") == exam.get("blueprint_last_checked")
        ]
        if not current:
            errors.append(
                f"{code} is {exam.get('review_status')} without a current passed "
                "source-validation record"
            )


def ai_audit_summary(results: list[object]) -> dict[str, int]:
    """Return the exact aggregate stored alongside an AI-audit batch."""

    valid_results = [result for result in results if isinstance(result, dict)]
    findings: list[dict[str, object]] = []
    for result in valid_results:
        raw_findings = result.get("findings", [])
        if isinstance(raw_findings, list):
            findings.extend(
                finding for finding in raw_findings if isinstance(finding, dict)
            )
    return {
        "guide_count": len(valid_results),
        "pass": sum(result.get("verdict") == "pass" for result in valid_results),
        "pass_with_notes": sum(
            result.get("verdict") == "pass-with-notes" for result in valid_results
        ),
        "fix_required": sum(
            result.get("verdict") == "fix-required" for result in valid_results
        ),
        "blocked": sum(
            result.get("verdict") == "blocked" for result in valid_results
        ),
        "open_findings": sum(
            finding.get("status") == "open" for finding in findings
        ),
        "closed_findings": sum(
            finding.get("status") in {"resolved", "accepted-risk", "dismissed"}
            for finding in findings
        ),
    }


def validate_ai_audit_result(
    result: object,
    batch_id: str,
    exam_by_code: dict[str, dict[str, object]],
    errors: list[str],
    *,
    guide_hash_required: bool = False,
) -> str | None:
    """Validate one semantic-audit result and return its exam code when usable."""

    if not isinstance(result, dict):
        errors.append(f"AI audit batch {batch_id} contains a non-object result")
        return None
    code = result.get("exam_code")
    label = f"AI audit result {batch_id}/{code}"
    exam = exam_by_code.get(str(code))
    if exam is None:
        errors.append(f"{label} references an unknown exam")
        return str(code)
    if result.get("vendor_id") != exam.get("vendor_id"):
        errors.append(f"{label} has the wrong vendor")
    if result.get("guide_path") != exam.get("guide_path"):
        errors.append(f"{label} has the wrong guide path")
    if not valid_date(result.get("audited_on")):
        errors.append(f"{label} has an invalid audited_on date")

    guide_hash = result.get("guide_content_sha256")
    if guide_hash_required or "guide_content_sha256" in result:
        if not isinstance(guide_hash, str) or not re.fullmatch(r"[a-f0-9]{64}", guide_hash):
            errors.append(f"{label} needs a valid guide_content_sha256")
    # A historical guide hash may differ from today's guide. Selection, not ledger
    # validation, determines current eligibility; never rewrite historical hashes.

    raw_snapshot = result.get("blueprint_snapshot_path")
    if not isinstance(raw_snapshot, str):
        errors.append(f"{label} has an invalid snapshot path")
    else:
        snapshot = (ROOT / raw_snapshot).resolve()
        expected_parent = (ROOT / "data/objective-snapshots").resolve()
        if expected_parent not in snapshot.parents:
            errors.append(f"{label} snapshot is outside data/objective-snapshots")
        elif not snapshot.is_file():
            errors.append(f"{label} snapshot is missing")
        else:
            actual_hash = sha256(snapshot.read_bytes()).hexdigest()
            if actual_hash != result.get("blueprint_snapshot_sha256"):
                errors.append(f"{label} blueprint snapshot hash changed")

    checks = result.get("checks")
    check_states: dict[str, object] = {}
    if not isinstance(checks, dict) or set(checks) != AI_AUDIT_CHECKS:
        errors.append(f"{label} has incomplete checks")
    else:
        for check_name, check in checks.items():
            if not isinstance(check, dict):
                errors.append(f"{label} check {check_name} must be an object")
                continue
            status = check.get("status")
            check_states[check_name] = status
            if status not in AI_AUDIT_CHECK_STATES:
                errors.append(f"{label} check {check_name} has an invalid status")
            notes = check.get("notes")
            if not isinstance(notes, str) or not notes.strip():
                errors.append(f"{label} check {check_name} needs evidence notes")

    findings = result.get("findings")
    usable_findings: list[dict[str, object]] = []
    finding_ids: set[str] = set()
    if not isinstance(findings, list):
        errors.append(f"{label} findings must be an array")
    else:
        for finding in findings:
            if not isinstance(finding, dict):
                errors.append(f"{label} contains a non-object finding")
                continue
            usable_findings.append(finding)
            finding_id = finding.get("id")
            if not isinstance(finding_id, str) or not re.fullmatch(
                r"[a-z0-9-]+", finding_id
            ):
                errors.append(f"{label} has an invalid finding id: {finding_id}")
            elif finding_id in finding_ids:
                errors.append(f"{label} has duplicate finding id: {finding_id}")
            else:
                finding_ids.add(finding_id)
            if finding.get("check") not in AI_AUDIT_CHECKS:
                errors.append(f"{label}/{finding_id} references an invalid check")
            if finding.get("severity") not in AI_AUDIT_SEVERITIES:
                errors.append(f"{label}/{finding_id} has an invalid severity")
            if finding.get("category") not in AI_AUDIT_CATEGORIES:
                errors.append(f"{label}/{finding_id} has an invalid category")
            finding_status = finding.get("status")
            if finding_status not in AI_AUDIT_FINDING_STATES:
                errors.append(f"{label}/{finding_id} has an invalid status")
            for field in ("location", "evidence", "recommendation"):
                value = finding.get(field)
                if not isinstance(value, str) or not value.strip():
                    errors.append(f"{label}/{finding_id} needs {field}")
            resolution = finding.get("resolution")
            if finding_status == "open" and resolution is not None:
                errors.append(f"{label}/{finding_id} is open but has a resolution")
            elif finding_status in {"resolved", "accepted-risk", "dismissed"} and (
                not isinstance(resolution, str) or not resolution.strip()
            ):
                errors.append(f"{label}/{finding_id} needs a resolution")

    for check_name, status in check_states.items():
        if status not in {"failed", "blocked"}:
            continue
        if not any(
            finding.get("check") == check_name and finding.get("status") == "open"
            for finding in usable_findings
        ):
            errors.append(f"{label} {check_name} needs an open finding")

    verdict = result.get("verdict")
    if verdict not in AI_AUDIT_VERDICTS:
        errors.append(f"{label} has an invalid verdict")
    else:
        states = set(check_states.values())
        open_findings = [
            finding for finding in usable_findings if finding.get("status") == "open"
        ]
        open_severities = {finding.get("severity") for finding in open_findings}
        all_clear = states.issubset({"passed", "not-applicable"})
        has_material_open = bool(
            open_severities.intersection({"medium", "high", "critical"})
        )
        consistent = (
            (verdict == "pass" and all_clear and not open_findings)
            or (
                verdict == "pass-with-notes"
                and all_clear
                and bool(open_findings)
                and open_severities.issubset({"info", "low"})
            )
            or (
                verdict == "fix-required"
                and "blocked" not in states
                and ("failed" in states or has_material_open)
            )
            or (verdict == "blocked" and "blocked" in states)
        )
        if not consistent:
            errors.append(f"{label} verdict is inconsistent with checks/findings")

    notes = result.get("notes")
    if not isinstance(notes, str) or not notes.strip():
        errors.append(f"{label} needs notes")
    return str(code)


def validate_ai_audits(
    audit_data: dict[str, object],
    exam_by_code: dict[str, dict[str, object]],
    reviews: object,
    errors: list[str],
) -> None:
    """Validate bounded AI-audit batches without conflating them with human review."""

    rubric_version = audit_data.get("rubric_version")
    if not isinstance(rubric_version, int) or rubric_version < 1:
        errors.append("data/ai-audits.json needs a positive integer rubric_version")
    batches = audit_data.get("batches")
    if not isinstance(batches, list):
        errors.append("data/ai-audits.json must contain a batches array")
        return
    review_rows = reviews if isinstance(reviews, list) else []
    superseded = {
        review.get("supersedes_review_id") for review in review_rows
        if isinstance(review, dict) and isinstance(review.get("supersedes_review_id"), str)
    }
    current_review_by_code = {
        str(review.get("exam_code")): review
        for review in review_rows
        if isinstance(review, dict)
        and review.get("id") not in superseded
        and review.get("review_type") == "source-validation"
        and review.get("reviewed_on")
        == exam_by_code.get(str(review.get("exam_code")), {}).get(
            "blueprint_last_checked"
        )
    }

    batch_ids: set[str] = set()
    for batch in batches:
        if not isinstance(batch, dict):
            errors.append("Each AI audit batch must be an object")
            continue
        batch_id = batch.get("id")
        if not isinstance(batch_id, str) or not re.fullmatch(r"[a-z0-9-]+", batch_id):
            errors.append(f"AI audit batch has an invalid id: {batch_id}")
            continue
        if batch_id in batch_ids:
            errors.append(f"Duplicate AI audit batch id: {batch_id}")
        batch_ids.add(batch_id)
        label = f"AI audit batch {batch_id}"
        batch_rubric = batch.get("rubric_version")
        if not isinstance(batch_rubric, int) or batch_rubric < 1:
            errors.append(f"{label} has an invalid rubric version")
        elif isinstance(rubric_version, int) and batch_rubric > rubric_version:
            errors.append(f"{label} uses a future rubric version")
        if not isinstance(batch.get("title"), str) or not batch["title"].strip():
            errors.append(f"{label} needs a title")
        if not valid_date(batch.get("created_on")):
            errors.append(f"{label} has an invalid created_on date")
        status = batch.get("status")
        if status not in {"planned", "in-progress", "completed"}:
            errors.append(f"{label} has an invalid status")
        completed_on = batch.get("completed_on")
        if status == "completed" and not valid_date(completed_on):
            errors.append(f"{label} needs a valid completed_on date")
        elif status != "completed" and completed_on is not None:
            errors.append(f"{label} cannot have completed_on before completion")
        if batch.get("audit_mode") != "read-only":
            errors.append(f"{label} must use read-only audit mode")
        if batch.get("rubric_path") != "docs/AI-AUDIT.md":
            errors.append(f"{label} has the wrong rubric path")
        if not isinstance(batch.get("selection_method"), str) or not batch[
            "selection_method"
        ].strip():
            errors.append(f"{label} needs a selection method")
        auditor = batch.get("auditor")
        if not isinstance(auditor, dict):
            errors.append(f"{label} needs an auditor disclosure")
        else:
            if (
                auditor.get("kind") != "ai-agent"
                or auditor.get("human_review") is not False
            ):
                errors.append(f"{label} has an invalid auditor disclosure")
            if auditor.get("independence") not in {"fresh-context", "same-context"}:
                errors.append(f"{label} has an invalid independence disclosure")
            if not isinstance(auditor.get("label"), str) or not auditor[
                "label"
            ].strip():
                errors.append(f"{label} needs an auditor label")

        exam_codes = batch.get("exam_codes")
        if not isinstance(exam_codes, list) or not exam_codes:
            errors.append(f"{label} needs exam codes")
            selected_codes: list[str] = []
        else:
            selected_codes = [code for code in exam_codes if isinstance(code, str)]
            if len(selected_codes) != len(exam_codes):
                errors.append(f"{label} exam codes must be strings")
            if len(exam_codes) > AI_AUDIT_MAX_BATCH_SIZE:
                errors.append(f"{label} exceeds {AI_AUDIT_MAX_BATCH_SIZE} guides")
            if len(selected_codes) != len(set(selected_codes)):
                errors.append(f"{label} contains duplicate exam codes")
            unknown = set(selected_codes).difference(exam_by_code)
            if unknown:
                errors.append(
                    f"{label} references unknown exams: " + ", ".join(sorted(unknown))
                )

        results = batch.get("results")
        if not isinstance(results, list):
            errors.append(f"{label} results must be an array")
            usable_results: list[object] = []
        else:
            usable_results = results
        result_codes = [
            code
            for result in usable_results
            if (
                code := validate_ai_audit_result(
                    result, batch_id, exam_by_code, errors,
                    guide_hash_required=isinstance(batch_rubric, int) and batch_rubric >= 2,
                )
            )
        ]
        for result in usable_results:
            if not isinstance(result, dict):
                continue
            result_code = str(result.get("exam_code"))
            current_review = current_review_by_code.get(result_code)
            source_reviews = [
                review for review in review_rows
                if isinstance(review, dict)
                and review.get("exam_code") == result_code
                and review.get("review_type") == "source-validation"
                and valid_date(review.get("reviewed_on"))
            ]
            audited_on = result.get("audited_on")
            checked_on = exam_by_code.get(result_code, {}).get("blueprint_last_checked")
            dated_reviews = [
                review for review in source_reviews
                if valid_date(audited_on) and review["reviewed_on"] <= audited_on
            ]
            dated_superseded = {
                review.get("supersedes_review_id") for review in dated_reviews
                if isinstance(review.get("supersedes_review_id"), str)
            }
            dated_reviews = [review for review in dated_reviews if review.get("id") not in dated_superseded]
            # Prefer evidence that existed at the audit date. Legacy catalogs
            # overwrote older source reviews: bind that gap to the earliest
            # retained record, not a later refresh's outcome. Exact paths and
            # hashes still have to match; this does not renew the old audit.
            bound_review = (
                max(dated_reviews, key=lambda row: row["reviewed_on"])
                if dated_reviews else
                min(
                    [row for row in source_reviews if not row.get("supersedes_review_id")]
                    or source_reviews,
                    key=lambda row: row["reviewed_on"],
                )
                if source_reviews else None
            )
            needs_current_review = (
                not valid_date(audited_on) or not valid_date(checked_on)
                or audited_on >= checked_on
            )
            if bound_review is None or (needs_current_review and current_review is None):
                errors.append(
                    f"{label}/{result_code} lacks a current source-validation record"
                )
                continue
            if (
                result.get("verdict") in {"pass", "pass-with-notes"}
                and bound_review.get("outcome") != "passed"
            ):
                errors.append(
                    f"{label}/{result_code} cannot pass with a blocked "
                    "source-validation record"
                )
            for field in (
                "blueprint_snapshot_path",
                "blueprint_snapshot_sha256",
            ):
                if result.get(field) != bound_review.get(field):
                    errors.append(
                        f"{label}/{result_code} {field} does not match the "
                        "source-validation record applicable to the audit"
                    )
        if len(result_codes) != len(set(result_codes)):
            errors.append(f"{label} contains duplicate result exam codes")
        if not set(result_codes).issubset(set(selected_codes)):
            errors.append(f"{label} has results outside its selected exam codes")
        if status == "completed" and set(result_codes) != set(selected_codes):
            errors.append(
                f"{label} does not have exactly one result per selected guide"
            )
        expected_summary = ai_audit_summary(usable_results)
        if batch.get("summary") != expected_summary:
            errors.append(f"{label} summary is stale or incorrect")


def source_freshness_summary(results: list[object]) -> dict[str, int]:
    usable = [result for result in results if isinstance(result, dict)]
    findings = [
        finding
        for result in usable
        for finding in result.get("findings", [])
        if isinstance(finding, dict)
    ]
    return {
        "exam_count": len(usable),
        "current": sum(result.get("outcome") == "current" for result in usable),
        "review_required": sum(
            result.get("outcome") == "review-required" for result in usable
        ),
        "blocked": sum(result.get("outcome") == "blocked" for result in usable),
        "queued_findings": sum(
            finding.get("disposition") == "queued" for finding in findings
        ),
        "applied_findings": sum(
            finding.get("disposition") == "applied" for finding in findings
        ),
        "no_action_findings": sum(
            finding.get("disposition") == "no-action" for finding in findings
        ),
        "blocked_findings": sum(
            finding.get("disposition") == "blocked" for finding in findings
        ),
    }


def validate_source_freshness(
    freshness_data: dict[str, object],
    exam_by_code: dict[str, dict[str, object]],
    sources: list[object],
    candidates: list[object],
    health_records: list[object],
    errors: list[str],
) -> None:
    """Validate review-gated official-source discovery batches."""

    rubric_version = freshness_data.get("rubric_version")
    if not isinstance(rubric_version, int) or rubric_version < 1:
        errors.append("data/source-freshness.json needs a positive rubric_version")
    batches = freshness_data.get("batches")
    if not isinstance(batches, list):
        errors.append("data/source-freshness.json must contain a batches array")
        return
    usable_sources = [source for source in sources if isinstance(source, dict)]
    usable_candidates = [
        candidate for candidate in candidates if isinstance(candidate, dict)
    ]
    usable_health = [record for record in health_records if isinstance(record, dict)]
    source_by_id = {
        str(source.get("id")): source for source in usable_sources if source.get("id")
    }
    candidate_by_id = {
        str(candidate.get("id")): candidate
        for candidate in usable_candidates
        if candidate.get("id")
    }
    source_urls, source_aliases_by_id = registered_url_aliases(
        usable_sources, usable_health
    )
    candidate_urls = {
        str(candidate.get("url"))
        for candidate in usable_candidates
        if candidate.get("review_status") == "queued"
    }

    batch_ids: set[str] = set()
    for batch in batches:
        if not isinstance(batch, dict):
            errors.append("Each source freshness batch must be an object")
            continue
        batch_id = batch.get("id")
        if not isinstance(batch_id, str) or not re.fullmatch(r"[a-z0-9-]+", batch_id):
            errors.append(f"Source freshness batch has an invalid id: {batch_id}")
            continue
        label = f"Source freshness batch {batch_id}"
        if batch_id in batch_ids:
            errors.append(f"Duplicate source freshness batch id: {batch_id}")
        batch_ids.add(batch_id)
        batch_rubric = batch.get("rubric_version")
        if not isinstance(batch_rubric, int) or batch_rubric < 1:
            errors.append(f"{label} has an invalid rubric version")
        elif isinstance(rubric_version, int) and batch_rubric > rubric_version:
            errors.append(f"{label} uses a future rubric version")
        if not isinstance(batch.get("title"), str) or not batch["title"].strip():
            errors.append(f"{label} needs a title")
        created_on = batch.get("created_on")
        created_date = date.fromisoformat(created_on) if valid_date(created_on) else None
        if created_date is None:
            errors.append(f"{label} has an invalid created_on date")
        elif created_date > date.today():
            errors.append(f"{label} created_on cannot be in the future")
        status = batch.get("status")
        if status not in {"planned", "in-progress", "completed"}:
            errors.append(f"{label} has an invalid status")
        completed_on = batch.get("completed_on")
        completed_date = (
            date.fromisoformat(completed_on) if valid_date(completed_on) else None
        )
        if status == "completed" and completed_date is None:
            errors.append(f"{label} needs a valid completed_on date")
        elif status != "completed" and completed_on is not None:
            errors.append(f"{label} cannot have completed_on before completion")
        if completed_date is not None:
            if completed_date > date.today():
                errors.append(f"{label} completed_on cannot be in the future")
            if created_date is not None and completed_date < created_date:
                errors.append(f"{label} completed_on precedes created_on")
        if batch.get("scan_mode") != "read-only":
            errors.append(f"{label} must use read-only scan mode")
        if batch.get("rubric_path") != "docs/SOURCE-FRESHNESS.md":
            errors.append(f"{label} has the wrong rubric path")
        if not isinstance(batch.get("selection_method"), str) or not batch[
            "selection_method"
        ].strip():
            errors.append(f"{label} needs a selection method")
        auditor = batch.get("auditor")
        if not isinstance(auditor, dict):
            errors.append(f"{label} needs an auditor disclosure")
        else:
            labels = auditor.get("labels")
            if (
                auditor.get("kind") != "ai-agent"
                or auditor.get("human_review") is not False
                or auditor.get("independence")
                not in {"fresh-context", "same-context", "mixed"}
                or not isinstance(labels, list)
                or not labels
                or not all(isinstance(value, str) and value.strip() for value in labels)
                or len(labels) != len(set(labels))
            ):
                errors.append(f"{label} has an invalid auditor disclosure")

        raw_codes = batch.get("exam_codes")
        if not isinstance(raw_codes, list) or not raw_codes:
            errors.append(f"{label} needs exam codes")
            selected_codes: list[str] = []
        else:
            selected_codes = [code for code in raw_codes if isinstance(code, str)]
            if len(selected_codes) != len(raw_codes):
                errors.append(f"{label} exam codes must be strings")
            if len(raw_codes) > SOURCE_FRESHNESS_MAX_BATCH_SIZE:
                errors.append(
                    f"{label} exceeds {SOURCE_FRESHNESS_MAX_BATCH_SIZE} guides"
                )
            if len(selected_codes) != len(set(selected_codes)):
                errors.append(f"{label} contains duplicate exam codes")
            unknown = set(selected_codes).difference(exam_by_code)
            if unknown:
                errors.append(
                    f"{label} references unknown exams: "
                    + ", ".join(sorted(unknown))
                )

        raw_results = batch.get("results")
        if not isinstance(raw_results, list):
            errors.append(f"{label} results must be an array")
            results: list[object] = []
        else:
            results = raw_results
        result_codes: list[str] = []
        for result in results:
            if not isinstance(result, dict):
                errors.append(f"{label} contains a non-object result")
                continue
            code = str(result.get("exam_code", ""))
            result_label = f"{label}/{code}"
            result_codes.append(code)
            exam = exam_by_code.get(code)
            if exam is None:
                errors.append(f"{result_label} references an unknown exam")
                continue
            if result.get("vendor_id") != exam.get("vendor_id"):
                errors.append(f"{result_label} has the wrong vendor")
            if result.get("guide_path") != exam.get("guide_path"):
                errors.append(f"{result_label} has the wrong guide path")
            scanned_on = result.get("scanned_on")
            scanned_date = (
                date.fromisoformat(scanned_on) if valid_date(scanned_on) else None
            )
            if scanned_date is None:
                errors.append(f"{result_label} has an invalid scanned_on date")
            else:
                if scanned_date > date.today():
                    errors.append(f"{result_label} scanned_on cannot be in the future")
                if created_date is not None and scanned_date < created_date:
                    errors.append(f"{result_label} scanned_on precedes created_on")
                if completed_date is not None and scanned_date > completed_date:
                    errors.append(f"{result_label} scanned_on follows completed_on")
            baseline = result.get("baseline_sha256")
            if not isinstance(baseline, str) or not re.fullmatch(r"[a-f0-9]{64}", baseline):
                errors.append(f"{result_label} has an invalid source baseline")

            checks = result.get("checks")
            check_states: dict[str, object] = {}
            if not isinstance(checks, dict) or set(checks) != SOURCE_FRESHNESS_CHECKS:
                errors.append(f"{result_label} has incomplete checks")
            else:
                for check_name, check in checks.items():
                    if not isinstance(check, dict):
                        errors.append(f"{result_label} check {check_name} is invalid")
                        continue
                    check_states[check_name] = check.get("status")
                    if check.get("status") not in SOURCE_FRESHNESS_CHECK_STATES:
                        errors.append(
                            f"{result_label} check {check_name} has invalid status"
                        )
                    if not isinstance(check.get("notes"), str) or not check[
                        "notes"
                    ].strip():
                        errors.append(
                            f"{result_label} check {check_name} needs evidence notes"
                        )

            raw_findings = result.get("findings")
            findings: list[dict[str, object]] = []
            finding_ids: set[str] = set()
            if not isinstance(raw_findings, list):
                errors.append(f"{result_label} findings must be an array")
            else:
                for finding in raw_findings:
                    if not isinstance(finding, dict):
                        errors.append(f"{result_label} contains a non-object finding")
                        continue
                    findings.append(finding)
                    finding_id = finding.get("id")
                    finding_label = f"{result_label}/{finding_id}"
                    if not isinstance(finding_id, str) or not re.fullmatch(
                        r"[a-z0-9-]+", finding_id
                    ):
                        errors.append(f"{result_label} has invalid finding id")
                    elif finding_id in finding_ids:
                        errors.append(f"{result_label} has duplicate finding id")
                    else:
                        finding_ids.add(finding_id)
                    if finding.get("check") not in SOURCE_FRESHNESS_CHECKS:
                        errors.append(f"{finding_label} has an invalid check")
                    if finding.get("category") not in SOURCE_FRESHNESS_CATEGORIES:
                        errors.append(f"{finding_label} has an invalid category")
                    if finding.get("source_type") not in SOURCE_FRESHNESS_SOURCE_TYPES:
                        errors.append(f"{finding_label} has an invalid source type")
                    if finding.get("confidence") not in {"high", "medium", "low"}:
                        errors.append(f"{finding_label} has invalid confidence")
                    disposition = finding.get("disposition")
                    if disposition not in SOURCE_FRESHNESS_DISPOSITIONS:
                        errors.append(f"{finding_label} has an invalid disposition")
                    for field in ("title", "evidence", "recommendation"):
                        value = finding.get(field)
                        if not isinstance(value, str) or not value.strip():
                            errors.append(f"{finding_label} needs {field}")
                    url = finding.get("url")
                    if not valid_public_url(url):
                        errors.append(f"{finding_label} has an invalid URL")
                    affected = finding.get("affected_exams")
                    if not isinstance(affected, list) or not affected:
                        errors.append(f"{finding_label} needs affected exams")
                    else:
                        if len(affected) != len(set(affected)):
                            errors.append(f"{finding_label} repeats affected exams")
                        if code not in affected:
                            errors.append(f"{finding_label} omits its result exam")
                        unknown = set(affected).difference(exam_by_code)
                        if unknown:
                            errors.append(f"{finding_label} has unknown affected exams")
                    catalog_status = finding.get("catalog_status")
                    actual_status = (
                        "registered"
                        if str(url) in source_urls
                        else "candidate"
                        if str(url) in candidate_urls
                        else "not-registered"
                    )
                    if catalog_status != actual_status:
                        errors.append(f"{finding_label} catalog status is stale")
                    check_state = check_states.get(str(finding.get("check")))
                    if (
                        check_state in {"passed", "not-applicable"}
                        and disposition in {"queued", "blocked"}
                    ):
                        errors.append(
                            f"{finding_label} disposition conflicts with its check state"
                        )
                    if check_state == "blocked" and disposition != "blocked":
                        errors.append(
                            f"{finding_label} blocked check needs a blocked disposition"
                        )
                    if disposition == "queued":
                        if "source_id" in finding or "resolution" in finding:
                            errors.append(
                                f"{finding_label} queued disposition has conflicting fields"
                            )
                        candidate = candidate_by_id.get(str(finding.get("candidate_id")))
                        if (
                            candidate is None
                            or candidate.get("url") != url
                            or candidate.get("review_status") != "queued"
                        ):
                            errors.append(
                                f"{finding_label} needs a matching queued candidate"
                            )
                        elif isinstance(affected, list):
                            suggested = candidate.get("suggested_exams", [])
                            if not isinstance(suggested, list) or not set(
                                affected
                            ).issubset(set(suggested)):
                                errors.append(
                                    f"{finding_label} affected exams do not match "
                                    "its candidate"
                                )
                    elif disposition == "applied":
                        if "candidate_id" in finding:
                            errors.append(
                                f"{finding_label} applied disposition has conflicting fields"
                            )
                        source = source_by_id.get(str(finding.get("source_id")))
                        source_aliases = source_aliases_by_id.get(
                            str(finding.get("source_id")), set()
                        )
                        if (
                            source is None
                            or str(url) not in source_aliases
                            or not is_public_first_party_source(source)
                        ):
                            errors.append(
                                f"{finding_label} needs a matching approved source"
                            )
                        elif isinstance(affected, list):
                            supported = source.get("supported_exams", [])
                            if not isinstance(supported, list) or not set(
                                affected
                            ).issubset(set(supported).union(source.get("historical_exams", []))):
                                errors.append(
                                    f"{finding_label} affected exams do not match "
                                    "its source"
                                )
                        if not isinstance(finding.get("resolution"), str) or not finding[
                            "resolution"
                        ].strip():
                            errors.append(f"{finding_label} needs a resolution")
                    elif disposition == "no-action":
                        if "candidate_id" in finding or "source_id" in finding:
                            errors.append(
                                f"{finding_label} no-action disposition has conflicting fields"
                            )
                        if (
                            not isinstance(finding.get("resolution"), str)
                            or not finding["resolution"].strip()
                        ):
                            errors.append(f"{finding_label} needs a resolution")
                    elif disposition == "blocked" and any(
                        field in finding for field in ("candidate_id", "source_id", "resolution")
                    ):
                        errors.append(
                            f"{finding_label} blocked disposition has conflicting fields"
                        )

            for check_name, check_state in check_states.items():
                required_disposition = (
                    "queued"
                    if check_state == "finding"
                    else "blocked"
                    if check_state == "blocked"
                    else None
                )
                if required_disposition and not any(
                    finding.get("check") == check_name
                    and finding.get("disposition") == required_disposition
                    for finding in findings
                ):
                    errors.append(
                        f"{result_label} check {check_name} needs a "
                        f"{required_disposition} finding"
                    )

            outcome = result.get("outcome")
            if outcome not in SOURCE_FRESHNESS_OUTCOMES:
                errors.append(f"{result_label} has an invalid outcome")
            else:
                states = set(check_states.values())
                dispositions = {finding.get("disposition") for finding in findings}
                consistent = (
                    (
                        outcome == "current"
                        and states.issubset({"passed", "not-applicable"})
                        and not dispositions.intersection({"queued", "blocked"})
                    )
                    or (
                        outcome == "review-required"
                        and "blocked" not in states
                        and "blocked" not in dispositions
                        and ("finding" in states or "queued" in dispositions)
                    )
                    or (
                        outcome == "blocked"
                        and "blocked" in states
                        and "blocked" in dispositions
                    )
                )
                if not consistent:
                    errors.append(
                        f"{result_label} outcome is inconsistent with findings"
                    )
            if not isinstance(result.get("notes"), str) or not result["notes"].strip():
                errors.append(f"{result_label} needs notes")

        if len(result_codes) != len(set(result_codes)):
            errors.append(f"{label} contains duplicate result exam codes")
        if not set(result_codes).issubset(set(selected_codes)):
            errors.append(f"{label} has results outside selected exam codes")
        if status == "completed" and set(result_codes) != set(selected_codes):
            errors.append(f"{label} does not have exactly one result per exam")
        if batch.get("summary") != source_freshness_summary(results):
            errors.append(f"{label} summary is stale or incorrect")


def validate_catalogs(errors: list[str]) -> None:
    previous_error_count = len(errors)
    catalogs = load_validated_catalogs(errors)
    if len(errors) != previous_error_count:
        return
    certification_seeds_data = catalogs["config/certification-seeds.json"]
    exams_data = catalogs["config/exams.json"]
    collections_data = catalogs["config/collections.json"]
    limitations_data = catalogs["config/objective-monitor-limitations.json"]
    audits_data = catalogs["data/ai-audits.json"]
    candidates_data = catalogs["data/source-candidates.json"]
    freshness_data = catalogs["data/source-freshness.json"]
    reviews_data = catalogs["data/reviews.json"]
    vendors_data = catalogs["data/vendors.json"]
    sources_data = catalogs["data/sources.json"]
    health_data = catalogs["data/source-health.json"]

    exams = exams_data.get("exams", [])
    collections = collections_data.get("collections", [])
    vendors = vendors_data.get("vendors", [])
    sources = sources_data.get("sources", [])
    candidates = candidates_data.get("candidates", [])
    reviews = reviews_data.get("reviews", [])
    health_sources = health_data.get("sources", [])
    health_by_id = source_health_index(health_sources, errors)
    if len(errors) != previous_error_count:
        return
    if not isinstance(exams, list) or not exams:
        errors.append("config/exams.json must contain a non-empty exams array")
        return
    if not isinstance(vendors, list) or not vendors:
        errors.append("data/vendors.json must contain a non-empty vendors array")
        return
    if not isinstance(sources, list) or not sources:
        errors.append("data/sources.json must contain a non-empty sources array")
        return
    if not isinstance(collections, list) or not collections:
        errors.append("config/collections.json must contain a non-empty collections array")
        return

    guide_vendors = {exam.get("vendor_id") for exam in exams
                     if isinstance(exam, dict) and isinstance(exam.get("vendor_id"), str)}
    vendor_ids: set[str] = set()
    for vendor in vendors:
        if not isinstance(vendor, dict):
            errors.append("Each vendor entry must be an object")
            continue
        vendor_id = vendor.get("id")
        if not isinstance(vendor_id, str) or not vendor_id:
            errors.append("Each vendor needs a non-empty id")
        elif vendor_id in vendor_ids:
            errors.append(f"Duplicate vendor id: {vendor_id}")
        else:
            vendor_ids.add(vendor_id)
        if not valid_public_url(vendor.get("certification_url")):
            errors.append(f"Invalid certification URL for vendor: {vendor_id}")
        adapter = vendor.get("objective_adapter")
        # Inventory-only vendors have no guide objectives to fetch.
        if (adapter is None and "objective_adapter" in vendor
                and isinstance(vendor_id, str) and vendor_id not in guide_vendors):
            continue
        if not isinstance(adapter, str) or not adapter:
            errors.append(f"Vendor {vendor_id} needs an objective_adapter")
        elif adapter not in OBJECTIVE_ADAPTER_NAMES:
            errors.append(
                f"Vendor {vendor_id} has unsupported objective_adapter: {adapter}"
            )

    adapter_readme = ROOT / "adapters" / "README.md"
    adapter_readme_text = (
        adapter_readme.read_text(encoding="utf-8") if adapter_readme.exists() else ""
    )
    errors.extend(inventory_errors(vendors, adapter_readme_text))

    validate_certification_seed_catalog(
        certification_seeds_data, exams, vendor_ids, errors
    )

    exam_codes: set[str] = set()
    guide_paths: set[str] = set()
    exam_by_code: dict[str, dict[str, object]] = {}
    guide_text_by_code: dict[str, str] = {}
    required_exam_fields = {
        "code",
        "vendor_id",
        "title",
        "level",
        "status",
        "study_guide_url",
        "guide_path",
        "blueprint_last_checked",
        "upcoming_change_status",
        "upcoming_change_checked",
        "review_status",
        "content_basis",
        "study_prerequisites",
    }
    for exam in exams:
        if not isinstance(exam, dict):
            errors.append("Each exam entry must be an object")
            continue
        missing = required_exam_fields.difference(exam)
        code = exam.get("code", "<unknown>")
        if missing:
            errors.append(f"Exam {code} missing fields: {', '.join(sorted(missing))}")
            continue
        if not isinstance(code, str) or not code:
            errors.append("Each exam needs a non-empty code")
            continue
        if code in exam_codes:
            errors.append(f"Duplicate exam code: {code}")
        exam_codes.add(code)
        exam_by_code[code] = exam
        if exam["vendor_id"] not in vendor_ids:
            errors.append(f"Exam {code} references unknown vendor: {exam['vendor_id']}")
        if exam["status"] not in EXAM_STATUSES:
            errors.append(f"Exam {code} has invalid status: {exam['status']}")
        if exam["level"] not in EXAM_LEVELS:
            errors.append(f"Exam {code} has invalid level: {exam['level']}")
        if exam["review_status"] not in REVIEW_STATES:
            errors.append(f"Exam {code} has invalid review status: {exam['review_status']}")
        if exam["upcoming_change_status"] not in UPCOMING_CHANGE_STATUSES:
            errors.append(
                f"Exam {code} has invalid upcoming-change status: "
                f"{exam['upcoming_change_status']}"
            )
        if exam["content_basis"] != "public-sources-only":
            errors.append(f"Exam {code} must use public-sources-only content")
        if not isinstance(exam["study_prerequisites"], str) or not exam[
            "study_prerequisites"
        ].strip():
            errors.append(f"Exam {code} needs study_prerequisites")
        if not valid_date(exam["blueprint_last_checked"]):
            errors.append(f"Exam {code} has invalid blueprint_last_checked")
        if not valid_date(exam["upcoming_change_checked"]):
            errors.append(f"Exam {code} has invalid upcoming_change_checked")
        if not valid_public_url(exam["study_guide_url"]):
            errors.append(f"Exam {code} has invalid study-guide URL")

        guide_path = exam["guide_path"]
        if not isinstance(guide_path, str):
            errors.append(f"Exam {code} has a non-string guide path")
            continue
        if guide_path in guide_paths:
            errors.append(f"Duplicate guide path: {guide_path}")
        guide_paths.add(guide_path)
        guide = ROOT / guide_path
        if not guide.is_file():
            errors.append(f"Missing configured guide: {guide_path}")
            continue

        text = guide.read_text(encoding="utf-8")
        guide_text_by_code[code] = text
        metadata = parse_front_matter(text)
        missing_metadata = GUIDE_METADATA.difference(metadata)
        if missing_metadata:
            errors.append(
                f"Guide {guide_path} missing metadata: "
                f"{', '.join(sorted(missing_metadata))}"
            )
            continue
        expected = {
            "exam_code": code,
            "vendor_id": str(exam["vendor_id"]),
            "official_blueprint": str(exam["study_guide_url"]),
            "content_basis": str(exam["content_basis"]),
            "review_status": str(exam["review_status"]),
            "last_verified": str(exam["blueprint_last_checked"]),
            "upcoming_change_status": str(exam["upcoming_change_status"]),
            "upcoming_change_checked": str(exam["upcoming_change_checked"]),
        }
        for key, value in expected.items():
            if metadata.get(key) != value:
                errors.append(
                    f"Guide {guide_path} metadata {key} does not match catalog"
                )
        if metadata.get("generation_method") != "AI-assisted synthesis":
            errors.append(f"Guide {guide_path} has an unknown generation method")
        if metadata.get("authority") != "unofficial":
            errors.append(f"Guide {guide_path} must identify itself as unofficial")
        if "Independent AI-assisted resource" not in text:
            errors.append(f"Guide {guide_path} is missing its visible AI disclosure")
        heading_levels = markdown_heading_levels(text)
        if heading_levels.count(1) != 1:
            errors.append(
                f"Guide {guide_path} must contain exactly one level-one heading"
            )
        if "> **About related items:**" not in text:
            errors.append(f"Guide {guide_path} is missing its related-item explanation")
        if "# Places to learn" not in text:
            errors.append(f"Guide {guide_path} is missing its Places to learn section")
        places_to_learn = text.split("# Places to learn", 1)[-1]
        has_timed_resource_table = "| Resource | Access | Estimated time |" in text
        has_timed_resource_list = bool(
            re.search(
                r"(?m)^- .*\*\*[^*]*(?:minutes?|hours?|days?)\*\*",
                places_to_learn,
            )
        )
        if not (has_timed_resource_table or has_timed_resource_list):
            errors.append(f"Guide {guide_path} is missing learning-resource time estimates")
        if "not a complete list" not in text:
            errors.append(f"Guide {guide_path} must say its learning list is incomplete")
        if "Downstream mirrors may append" in text:
            errors.append(f"Guide {guide_path} contains obsolete mirror boilerplate")

    limitation_codes: set[str] = set()
    for limitation in limitations_data.get("limitations", []):
        for code in limitation.get("codes", []):
            if code in limitation_codes:
                errors.append(f"Duplicate objective-monitor limitation for {code}")
            limitation_codes.add(code)
            if code not in exam_codes:
                errors.append(f"Objective-monitor limitation references unknown exam: {code}")

    source_ids: set[str] = set()
    source_urls: set[str] = set()
    blueprint_urls: dict[str, str] = {}
    canonical_guide_source_urls: dict[str, set[str]] = {}
    for source in sources:
        if not isinstance(source, dict):
            errors.append("Each source entry must be an object")
            continue
        source_id = source.get("id")
        if not isinstance(source_id, str) or not source_id:
            errors.append("Each source needs a non-empty id")
            continue
        if source_id in source_ids:
            errors.append(f"Duplicate source id: {source_id}")
        source_ids.add(source_id)
        if not valid_public_url(source.get("url")):
            errors.append(f"Source {source_id} has an invalid URL")
        else:
            source_urls.add(str(source.get("url")))
        authority = source.get("authority_class")
        if not isinstance(authority, int) or not 1 <= authority <= 6:
            errors.append(f"Source {source_id} has an invalid authority class")
        access_model = source.get("access_model")
        if access_model not in SOURCE_ACCESS_MODELS:
            errors.append(f"Source {source_id} has an invalid access model")
        if not valid_date(source.get("last_checked")):
            errors.append(f"Source {source_id} has an invalid last_checked date")
        supported = source.get("supported_exams")
        if not isinstance(supported, list):
            errors.append(f"Source {source_id} needs a supported_exams array")
            continue
        historical = source.get("historical_exams", [])
        if not isinstance(historical, list) or not all(isinstance(item, str) for item in historical):
            errors.append(f"Invalid historical exams for {source_id}")
            continue
        unknown = set(supported).union(historical).difference(exam_codes)
        if unknown:
            errors.append(
                f"Source {source_id} references unknown exams: "
                f"{', '.join(sorted(unknown))}"
            )
        source_type = source.get("source_type")
        if source_type == "exam-blueprint" and authority != 1:
            errors.append(f"Blueprint source {source_id} must be authority class 1")
        if source_type in CANONICAL_GUIDE_SOURCE_TYPES and authority == 1:
            for code in supported:
                canonical_guide_source_urls.setdefault(code, set()).add(
                    str(source.get("url"))
                )
                if source_type == "exam-blueprint":
                    if code in blueprint_urls:
                        errors.append(f"Multiple blueprint sources registered for {code}")
                    else:
                        blueprint_urls[code] = str(source.get("url"))

    for code, exam in exam_by_code.items():
        if str(exam.get("study_guide_url")) not in canonical_guide_source_urls.get(
            code, set()
        ):
            errors.append(f"Missing matching canonical official source for {code}")

    collection_ids: set[str] = set()
    collected_exam_codes: set[str] = set()
    for collection in collections:
        if not isinstance(collection, dict):
            errors.append("Each collection entry must be an object")
            continue
        collection_id = collection.get("id")
        if not isinstance(collection_id, str) or not collection_id:
            errors.append("Each collection needs a non-empty id")
            continue
        if collection_id in collection_ids:
            errors.append(f"Duplicate collection id: {collection_id}")
        collection_ids.add(collection_id)
        if not isinstance(collection.get("title"), str) or not collection["title"]:
            errors.append(f"Collection {collection_id} needs a title")
        if not isinstance(collection.get("summary"), str) or not collection["summary"]:
            errors.append(f"Collection {collection_id} needs a summary")
        collection_exams = collection.get("exam_codes")
        if not isinstance(collection_exams, list) or not collection_exams:
            errors.append(f"Collection {collection_id} needs exam codes")
            continue
        if len(collection_exams) != len(set(collection_exams)):
            errors.append(f"Collection {collection_id} contains duplicate exam codes")
        unknown = set(collection_exams).difference(exam_codes)
        if unknown:
            errors.append(
                f"Collection {collection_id} references unknown exams: "
                f"{', '.join(sorted(unknown))}"
            )
        collected_exam_codes.update(str(code) for code in collection_exams)

    ungrouped = exam_codes.difference(collected_exam_codes)
    if ungrouped:
        errors.append(
            "Every exam must appear in at least one collection; missing: "
            + ", ".join(sorted(ungrouped))
        )

    usable_sources = [source for source in sources if isinstance(source, dict)]
    usable_health = (
        [record for record in health_sources if isinstance(record, dict)]
        if isinstance(health_sources, list)
        else []
    )
    registered_urls, _ = registered_url_aliases(usable_sources, usable_health)
    validate_source_candidates(candidates, source_ids, registered_urls, exam_codes, errors)
    validate_source_freshness(
        freshness_data,
        exam_by_code,
        sources,
        candidates,
        health_sources if isinstance(health_sources, list) else [],
        errors,
    )

    missing_health = source_ids.difference(health_by_id)
    unknown_health = set(health_by_id).difference(source_ids)
    if missing_health:
        errors.append(
            "Source-health snapshot is missing: " + ", ".join(sorted(missing_health))
        )
    if unknown_health:
        errors.append(
            "Source-health snapshot contains unknown sources: "
            + ", ".join(sorted(unknown_health))
        )

    source_id_by_url = {
        str(source.get("url")): str(source.get("id"))
        for source in sources
        if isinstance(source, dict) and source.get("url") and source.get("id")
    }
    validate_reviews(
        reviews,
        exam_by_code,
        guide_text_by_code,
        source_id_by_url,
        health_by_id,
        errors,
    )
    validate_ai_audits(audits_data, exam_by_code, reviews, errors)
    from prepare_deep_review_queue import validate_records
    try:
        validate_records(ROOT, list(exam_by_code.values()), load_json(ROOT / "data/deep-reviews.json", errors))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"Deep-review receipts: {exc}")


def validate_markdown(errors: list[str]) -> None:
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if relative in IGNORED_MARKDOWN_FILES or any(
            part in IGNORED_MARKDOWN_DIRS for part in relative.parts
        ):
            continue
        text = path.read_text(encoding="utf-8")
        fences = sum(1 for line in text.splitlines() if line.startswith("```"))
        if fences % 2:
            errors.append(f"Unbalanced code fences: {relative}")
        for raw_target in MARKDOWN_LINK.findall(text):
            target = raw_target.strip().strip("<>")
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            local_target = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not local_target:
                continue
            resolved = (path.parent / local_target).resolve()
            if ROOT != resolved and ROOT not in resolved.parents:
                errors.append(
                    f"Local link escapes repository in {relative}: "
                    f"{raw_target}"
                )
            elif not resolved.exists():
                errors.append(
                    f"Broken local link in {relative}: {raw_target}"
                )


def main() -> int:
    errors: list[str] = []
    validate_catalogs(errors)
    validate_markdown(errors)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
