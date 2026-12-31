"""Render tightly scoped, date-aware exam-fee notices from the voucher directory."""
from __future__ import annotations

from datetime import date, datetime
from html import escape
from pathlib import Path
import json
import re
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

DIRECTORY = "docs/VOUCHER-OPPORTUNITIES.md"
CONFIG = "config/voucher-notices.json"


def load_notices(root: Path, exams: list[dict]) -> dict[str, list[dict]]:
    """Validate explicit exam mappings, source provenance and directory anchors."""
    data = json.loads((root / CONFIG).read_text(encoding="utf-8"))
    directory = (root / DIRECTORY).read_text(encoding="utf-8")
    if data.get("schema_version") != 1 or not isinstance(data.get("offers"), list):
        raise ValueError("Invalid voucher notice configuration")
    by_code = {str(row["code"]): row for row in exams}
    mapped: dict[str, list[dict]] = {}
    ids = set()
    for offer in data["offers"]:
        required = {"id", "exam_codes", "label", "benefit", "eligibility", "timing",
                    "checked_on", "show_through", "source_url", "directory_anchor"}
        if not isinstance(offer, dict) or set(offer) != required:
            raise ValueError("Invalid voucher notice fields")
        id_ = offer["id"]
        if not isinstance(id_, str) or not re.fullmatch(r"[a-z0-9-]+", id_) or id_ in ids:
            raise ValueError("Duplicate or invalid voucher notice ID")
        ids.add(id_)
        for field in ("label", "benefit", "eligibility", "timing"):
            if not isinstance(offer[field], str) or not offer[field].strip():
                raise ValueError(f"{id_}: missing {field}")
        anchor = offer["directory_anchor"]
        if not isinstance(anchor, str) or not re.fullmatch(r"[a-z0-9-]+", anchor):
            raise ValueError(f"{id_}: invalid directory anchor")
        # Require the offer's own directory section and sponsor URL (not a search result).
        matching_sections = [
            section for section in re.split(r"(?m)(?=^#{2,3} )", directory)
            if section.strip() and re.sub(r"[^a-z0-9 -]", "", section.splitlines()[0].lstrip("# ").lower()).replace(" ", "-") == anchor
        ]
        source = offer["source_url"]
        if (not isinstance(source, str) or urlsplit(source).scheme != "https"
                or not urlsplit(source).netloc or not matching_sections
                or not any(f"]({source})" in section for section in matching_sections)):
            raise ValueError(f"{id_}: sponsor URL must appear in its directory section")
        checked = date.fromisoformat(offer["checked_on"])
        deadline = offer["show_through"]
        if deadline is not None and date.fromisoformat(deadline) < checked:
            raise ValueError(f"{id_}: end date predates evidence")
        codes = offer["exam_codes"]
        if (not isinstance(codes, list) or not codes or len(set(codes)) != len(codes)
                or any(code not in by_code for code in codes)):
            raise ValueError(f"{id_}: includes an unknown or duplicate exam code")
        for code in codes:
            mapped.setdefault(code, []).append(offer)
    return mapped


def render_notices(exam: dict, notices: list[dict], *, as_of: date | None = None) -> str:
    """Exclude expired, future-checked, stale and retired-exam notices.

    Dates are inclusive calendar dates, not promises of stock or eligibility.
    A notice with no known deadline still requires a recent source recheck.
    """
    if exam.get("status") == "retired":
        return ""
    today = as_of or datetime.now(ZoneInfo("America/New_York")).date()
    # A missing recheck must never leave an evergreen-looking promotion forever.
    visible = [
        row for row in notices if str(exam["code"]) in row["exam_codes"]
        and 0 <= (today - date.fromisoformat(row["checked_on"])).days <= 30
        and (row["show_through"] is None or today <= date.fromisoformat(row["show_through"]))
    ]
    if not visible:
        return ""
    items = []
    for row in visible:
        items.append(
            f'<li><strong>{escape(row["label"])}:</strong> {escape(row["benefit"])}. '
            f'{escape(row["eligibility"])}. {escape(row["timing"])}. '
            f'<a href="{escape(row["source_url"], quote=True)}">Official offer</a> · '
            f'<a href="../../docs/VOUCHER-OPPORTUNITIES/#{escape(row["directory_anchor"], quote=True)}">'
            f'Directory details</a>. Source checked {escape(row["checked_on"])}.</li>'
        )
    return (
        '<div class="admonition info voucher-notice" role="note">\n'
        '<p class="admonition-title">Exam vouchers and discounts — verify current</p>\n'
        '<ul>' + "\n".join(items) + '</ul>\n'
        '<p>Published offers can close early. Verify eligibility, voucher type, '
        'availability and actual exam price before booking. '
        '<a href="../../docs/VOUCHER-OPPORTUNITIES/">All voucher opportunities</a>.</p>\n'
        '</div>'
    )
