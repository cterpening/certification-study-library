"""Presentation-only cleanup of reviewed Microsoft/GitHub guide introductions.

Source paragraphs are retained verbatim in the expandable history. If the
source introduction changes, do not apply an outdated editorial decision.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

CONFIG = "config/guide-intro-cleanup.json"
VENDORS = {"microsoft", "microsoft-office", "github"}


def split_intro(markdown: str) -> tuple[str, str, str] | None:
    title = re.search(r"(?m)^# .+$", markdown)
    if title is None:
        return None
    body = re.search(r"(?m)^## .+$", markdown[title.end():])
    if body is None:
        return None
    start = title.end()
    end = start + body.start()
    return markdown[:start], markdown[start:end], markdown[end:]


def intro_digest(intro: str) -> str:
    return hashlib.sha256(intro.encode("utf-8")).hexdigest()


def intro_blocks(intro: str) -> list[str]:
    return [x.strip() for x in intro.strip().split("\n\n") if x.strip()]


def load_cleanup(root: Path, exams: list[dict]) -> dict:
    data = json.loads((root / CONFIG).read_text(encoding="utf-8"))
    records = data.get("guides")
    if data.get("schema_version") != 1 or not isinstance(records, dict):
        raise ValueError("Invalid guide introduction cleanup configuration")
    by_code = {x["code"]: x for x in exams}
    for code, row in records.items():
        if code not in by_code or by_code[code].get("vendor_id") not in VENDORS:
            raise ValueError(f"Unexpected guide introduction cleanup target: {code}")
        if set(row) != {"intro_sha256", "archive", "promote", "replacements"}:
            raise ValueError(f"Invalid cleanup fields for {code}")
        if not re.fullmatch(r"[0-9a-f]{64}", row["intro_sha256"]):
            raise ValueError(f"Invalid introduction digest for {code}")
        if not isinstance(row["archive"], list) or not isinstance(row["promote"], list):
            raise ValueError(f"Invalid cleanup indices for {code}")
        if not isinstance(row["replacements"], dict):
            raise ValueError(f"Invalid cleanup replacement mapping for {code}")
        if any(type(i) is not int or i < 0 for i in row["archive"] + row["promote"]):
            raise ValueError(f"Invalid cleanup index for {code}")
        if any(not k.isdigit() or not isinstance(v, str) or not v.strip()
               for k, v in row["replacements"].items()):
            raise ValueError(f"Invalid cleanup replacement for {code}")
    return records


def clean_intro(markdown: str, exam: dict, records: dict) -> str:
    """Apply only an exact reviewed intro; preserve content and remaining body."""
    record = records.get(str(exam["code"]))
    if record is None or exam.get("vendor_id") not in VENDORS:
        return markdown
    split = split_intro(markdown)
    if split is None:
        return markdown
    prefix, intro, body = split
    if intro_digest(intro) != record["intro_sha256"]:
        # A fresh guide review can change these paragraphs. Fall back to the
        # source rather than apply stale editorial decisions to revised text.
        return markdown
    blocks = intro_blocks(intro)
    archive = set(record["archive"])
    promoted = record["promote"]
    replacements = {int(k): v for k, v in record["replacements"].items()}
    indices = archive | set(promoted) | replacements.keys()
    if (not indices.issubset(range(len(blocks))) or archive & set(promoted)
            or archive & replacements.keys() or len(promoted) != len(set(promoted))):
        raise ValueError(f"Invalid cleanup indices for {exam['code']}")
    visible = [replacements.get(i, blocks[i]) for i in promoted]
    visible += [replacements.get(i, block) for i, block in enumerate(blocks)
                if i not in archive and i not in promoted]
    original = [block for i, block in enumerate(blocks)
                if i in archive or i in replacements]
    if original:
        history = "\n\n".join("\n".join("    " + line if line else ""
                                           for line in b.splitlines()) for b in original)
        visible.append('??? note "Earlier review history and source records"\n' + history)
    result = prefix + "\n\n" + "\n\n".join(visible) + "\n\n" + body
    if not re.search(r"(?m)^> \*\*Independent AI-assisted resource", result):
        raise ValueError(f"Visible guide disclosure missing for {exam['code']}")
    return result
