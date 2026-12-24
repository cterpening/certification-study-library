#!/usr/bin/env python3
"""Monitor supported public certification objective pages for changes.

PDF monitoring additionally uses pypdf from requirements-site.txt. It downloads each configured
objective page, selects the vendor adapter registered in ``data/vendors.json``,
extracts the objective section plus any announced update or retirement, and
compares both with committed snapshots. With --write it updates changed snapshots
and emits a machine-readable report for GitHub Actions.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import time
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from typing import Iterable
from urllib.parse import parse_qs, quote, urljoin, urlparse
from urllib.request import Request

from monitor_retry import REQUEST_ERRORS, retry_transient
from objective_adapter_registry import checked_implementations
from url_policy import open_public_https, same_site_hosts, validate_public_https_url


USER_AGENT = "certification-study-library-objective-monitor/1.0"
DEFAULT_LIMITATIONS_CONFIG = Path("config/objective-monitor-limitations.json")
END_MARKERS = ("Study resources", "Change log", "Additional resources")
SKILLS_VERSION_PATTERN = re.compile(
    r"\bskills (?:measured|at a glance) "
    r"(?:as of|prior to|from|starting)\b",
    re.IGNORECASE,
)
ANNOUNCEMENT_PATTERNS = (
    re.compile(r"\bthis exam will (?:be updated|retire|be retired)\b", re.IGNORECASE),
    re.compile(
        r"\bthe English language version of this exam will be updated\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bchanges? .{0,80} will (?:take effect|be effective)\b",
        re.IGNORECASE,
    ),
)
HASHICORP_ASSOCIATE_TITLE = "Terraform Associate (004)"
HASHICORP_OBJECTIVE_END_MARKERS = (
    "Content differences between the 003 and 004 exams",
    "Renewing your certification",
)
HASHICORP_BLUEPRINTS = (
    {
        "title": "Exam Content List - Terraform Authoring and Operations Advanced",
        "start": ("Exam objective and sub-topics",),
        "end": ("Cloud provider study resources",),
    },
    {
        "title": "Exam Content List - Terraform Authoring and Operations Pro",
        "start": ("Exam objective and sub-topics",),
        "end": ("Cloud provider study resources",),
    },
    {
        "title": "Exam content list - Vault Associate (003)",
        "start": ("Objective ID",),
        "end": ("* API was added to objective", "Continue studying"),
    },
    {
        "title": "Exam content list - Vault Operations Advanced",
        # Keep the historical objective ledger stable across this title-only rename.
        "snapshot_title": "Exam content list - Vault Operations Professional",
        "start": ("Exam Objective",),
        "end": ("Sign up for the exam here!",),
    },
    {
        # Accept archived fixtures and cached copies that still use the former name.
        "title": "Exam content list - Vault Operations Professional",
        "start": ("Exam Objective",),
        "end": ("Sign up for the exam here!",),
    },
)
DATABRICKS_OBJECTIVE_STARTS = ("The exam covers:", "This exam covers:")
DATABRICKS_OBJECTIVE_END = "Assessment Details"
AWS_DOMAIN_PATTERN = re.compile(
    r"^Content Domain \d+: .+\(\d+% of scored content\)$", re.IGNORECASE
)
COMPTIA_DETAIL_PREFIXES = (
    "Exam version:",
    "Exam series code:",
    "Launch date:",
    "Retirement:",
    "Number of questions:",
    "Type of questions:",
    "Length of test:",
    "Duration:",
    "Passing score:",
    "Languages:",
)
RED_HAT_OBJECTIVE_STARTS = ("Study points for the exam", "Exam Objectives")
RED_HAT_OBJECTIVE_ENDS = ("What you need to know", "Readiness")
LINUX_FOUNDATION_OBJECTIVE_START = "Domains & Competencies"
LINUX_FOUNDATION_OBJECTIVE_END = "Exam Details & Resources"


class VisibleTextParser(HTMLParser):
    """Collect visible text while omitting script, style, and SVG content."""

    BLOCK_TAGS = {
        "article", "br", "div", "h1", "h2", "h3", "h4", "h5", "h6",
        "li", "main", "p", "section", "table", "td", "th", "tr", "ul", "ol"
    }
    OMIT_TAGS = {"script", "style", "svg", "noscript"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.omit_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in self.OMIT_TAGS:
            self.omit_depth += 1
        elif not self.omit_depth and tag in self.BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in self.OMIT_TAGS and self.omit_depth:
            self.omit_depth -= 1
        elif not self.omit_depth and tag in self.BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.omit_depth:
            self.parts.append(data)

    def text(self) -> str:
        return "".join(self.parts)


def fetch(url: str, timeout: int = 45) -> str:
    return retry_transient(lambda: _fetch_once(url, timeout))


def _fetch_once(url: str, timeout: int) -> str:
    hostname = validate_public_https_url(url, label="Objective URL")
    request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
    with open_public_https(
        request,
        timeout=timeout,
        allowed_redirect_hosts=same_site_hosts(hostname),
    ) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        payload = response.read()
        try:
            return payload.decode(charset)
        except UnicodeDecodeError:
            # Some public vendor pages declare UTF-8 while retaining Windows
            # punctuation bytes. Preserve readable objective snapshots rather
            # than silently replacing apostrophes and dashes with U+FFFD.
            for fallback in ("utf-8", "cp1252"):
                if fallback.casefold() == charset.casefold():
                    continue
                try:
                    return payload.decode(fallback)
                except UnicodeDecodeError:
                    continue
            return payload.decode(charset, errors="replace")


def visible_text(page_html: str) -> str:
    parser = VisibleTextParser()
    parser.feed(page_html)
    return html.unescape(parser.text())


def normalize_lines(text: str) -> list[str]:
    lines: list[str] = []
    for raw in text.replace("\u00a0", " ").splitlines():
        line = re.sub(r"\s+", " ", raw).strip()
        if not line:
            continue
        if lines and lines[-1] == line:
            continue
        lines.append(line)
    return lines


def find_first(lines: list[str], markers: Iterable[str], start: int = 0) -> int | None:
    for index in range(start, len(lines)):
        if any(marker.casefold() in lines[index].casefold() for marker in markers):
            return index
    return None


def find_exact(lines: list[str], marker: str, start: int = 0) -> int | None:
    for index in range(start, len(lines)):
        if lines[index].casefold() == marker.casefold():
            return index
    return None


def extract_skills_section(page_html: str) -> str:
    lines = normalize_lines(visible_text(page_html))
    # Learn also links to these sections from its introductory resource table.
    start = next((
        i for i, line in enumerate(lines)
        if line.casefold().startswith(("skills measured as of ", "skills at a glance as of "))
        or line.casefold() == "skills at a glance"
    ), None)
    if start is None:
        raise ValueError("Could not find a skills-measured section")
    # A DevOps objective can itself mention change logs or additional resources.
    end_headings = {heading.casefold() for heading in END_MARKERS}
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].casefold() in end_headings), len(lines))
    selected = lines[start:end]
    if len(selected) < 10:
        raise ValueError("Extracted objective section was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_exam_status(page_html: str) -> dict[str, list[str]]:
    """Capture baseline labels and explicit future update/retirement notices."""
    lines = normalize_lines(visible_text(page_html))
    skills_versions: list[str] = []
    announcements: list[str] = []
    for line in lines:
        if SKILLS_VERSION_PATTERN.match(line):
            if line not in skills_versions:
                skills_versions.append(line)
        if any(pattern.search(line) for pattern in ANNOUNCEMENT_PATTERNS):
            if line not in announcements:
                announcements.append(line)
    if not skills_versions:
        # Newly launched Microsoft exams sometimes publish an undated
        # "Skills measured" section. Keep the page-update date as freshness
        # evidence without misrepresenting it as the exam's effective date.
        skills_heading = find_exact(lines, "Skills measured")
        updated_heading = find_exact(lines, "Last updated on")
        updated_value = (
            lines[updated_heading + 1]
            if updated_heading is not None and updated_heading + 1 < len(lines)
            else ""
        )
        if skills_heading is not None and re.fullmatch(
            r"\d{4}-\d{2}-\d{2}", updated_value
        ):
            skills_versions.append(
                "Skills measured (official page last updated "
                f"{updated_value}; no skills effective date published)"
            )
        else:
            raise ValueError("Could not find an official skills-version label")
    return {
        "skills_versions": skills_versions,
        "upcoming_announcements": announcements,
    }


class HashiCorpStudyTable(HTMLParser):
    """Read the first two fields of numbered study objectives within a main element."""

    HEADER = ["", "Exam objective and sub-topics", "Documentation", "Tutorials"]

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_main = False
        self.heading_parts: list[str] | None = None
        self.heading = ""
        self.table: list[list[str]] | None = None
        self.row: list[str] = []
        self.cell: list[str] | None = None
        self.objective_tables: list[list[list[str]]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "main":
            self.in_main = True
        if not self.in_main:
            return
        if tag == "h1":
            self.heading_parts = []
        elif tag == "table":
            self.table = []
        elif self.table is not None:
            if tag == "tr":
                self.row = []
            elif tag in {"td", "th"}:
                self.cell = []
            elif tag == "br" and self.cell is not None:
                self.cell.append(" ")

    def handle_data(self, value: str) -> None:
        if self.heading_parts is not None:
            self.heading_parts.append(value)
        if self.cell is not None:
            self.cell.append(value)

    def handle_endtag(self, tag: str) -> None:
        if not self.in_main:
            return
        if tag == "h1" and self.heading_parts is not None:
            self.heading = " ".join("".join(self.heading_parts).split())
            self.heading_parts = None
        elif tag in {"td", "th"} and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.table is not None:
            self.table.append(self.row)
        elif tag == "table" and self.table is not None:
            if self.table and self.table[0] == self.HEADER:
                self.objective_tables.append(self.table[1:])
            self.table = None
        elif tag == "main":
            self.in_main = False


def hashicorp_associate_study_page(
    page_html: str, lines: list[str]
) -> tuple[list[str], str, list[str]] | None:
    parser = HashiCorpStudyTable()
    parser.feed(page_html)
    parser.close()
    terraform = parser.heading == "Exam Content List - Terraform Associate 004"
    vault = parser.heading == "Exam content list - Vault Associate (003)"
    if not (terraform or vault):
        return None
    if not parser.objective_tables:
        # Vault's older standalone guide uses the same h1 and an Objective ID header.
        # Its existing extractor still recognizes the archived representation.
        if vault and find_exact(lines, "Objective ID") is not None:
            return None
        raise ValueError("Missing numbered HashiCorp study table")
    if len(parser.objective_tables) != 1:
        raise ValueError("Ambiguous numbered HashiCorp study tables")

    title = find_exact(lines, parser.heading)
    if title is None:
        raise ValueError("Could not locate the HashiCorp study-page title")
    end = find_exact(lines, "Continue studying", title + 1)
    if end is None:
        raise ValueError("Could not find the end of the HashiCorp study page")
    section = lines[title:end]
    if terraform:
        matches = [m.group(1) for line in section
                   if (m := re.fullmatch(r"Tests on Terraform version (\d+\.\d+(?:\.\d+)?)", line))]
        if len(matches) != 1:
            raise ValueError("Expected one tested Terraform product version")
        label = f"Product version tested: Terraform {matches[0]}"
        prefix = [HASHICORP_ASSOCIATE_TITLE, label, "Exam objectives"]
        version = f"{HASHICORP_ASSOCIATE_TITLE} - {label}"
    else:
        prefix = [parser.heading, "Objective ID", "Exam objective"]
        version = parser.heading

    rows = parser.objective_tables[0]
    if len(rows) < 10:
        raise ValueError("Extracted HashiCorp objective table was unexpectedly short")
    seen: set[str] = set()
    for fields in rows:
        if (len(fields) != 4 or not re.fullmatch(r"[1-9]\d*[a-z]?", fields[0])
                or not fields[1] or fields[0] in seen):
            raise ValueError("Invalid or duplicate numbered HashiCorp objective")
        seen.add(fields[0])
        prefix.extend(fields[:2])
    return prefix, version, section


def terraform_professional_outline(lines: list[str]):
    title = "Terraform Infrastructure Engineer Professional (002)"
    if title not in lines or "Exam Objectives" not in lines:
        return None
    start = lines.index("Exam Objectives")
    end = lines.index("Renew Your Certification", start)
    version = lines[lines.index("Version tested") + 1:start]
    objectives = lines[start:end]
    if not version or not any(re.match(r"^7[a-z] ", line) for line in objectives):
        raise ValueError("Incomplete Terraform Professional objectives")
    return [title, version[0], *objectives]


def extract_hashicorp_objectives(page_html: str) -> str:
    """Extract a supported HashiCorp certification objective table."""

    lines = normalize_lines(visible_text(page_html))
    if professional := terraform_professional_outline(lines):
        return "\n".join(professional) + "\n"
    study_page = hashicorp_associate_study_page(page_html, lines)
    if study_page is not None:
        objective_lines, _, _ = study_page
        return "\n".join(objective_lines) + "\n"
    title = find_first(lines, (HASHICORP_ASSOCIATE_TITLE,))
    if title is not None:
        start = find_exact(lines, "Exam objectives", title + 1)
        if start is None:
            raise ValueError("Could not find HashiCorp exam objectives")
        end = find_first(lines, HASHICORP_OBJECTIVE_END_MARKERS, start + 1)
        if end is None:
            raise ValueError("Could not find the end of HashiCorp exam objectives")
        selected = [HASHICORP_ASSOCIATE_TITLE]
        product_version = find_first(lines, ("Product version tested:",), title + 1)
        if product_version is not None and product_version < start:
            selected.append(
                re.sub(r"tested:\s*", "tested: ", lines[product_version], flags=re.I)
            )
        selected.extend(lines[start:end])
    else:
        selected = []
        for blueprint in HASHICORP_BLUEPRINTS:
            title_index = find_exact(lines, str(blueprint["title"]))
            if title_index is None:
                continue
            start = find_first(lines, blueprint["start"], title_index + 1)
            if start is None:
                raise ValueError("Could not find HashiCorp exam objectives")
            end = find_first(lines, blueprint["end"], start + 1)
            if end is None:
                raise ValueError(
                    "Could not find the end of HashiCorp exam objectives"
                )
            selected = [
                str(blueprint.get("snapshot_title", blueprint["title"])),
                *lines[start:end],
            ]
            break
        if not selected:
            raise ValueError("Could not find a supported HashiCorp exam section")
    if len(selected) < 20:
        raise ValueError("Extracted HashiCorp objective section was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_hashicorp_status(page_html: str) -> dict[str, list[str]]:
    """Capture a HashiCorp baseline and explicit future announcements."""

    lines = normalize_lines(visible_text(page_html))
    if professional := terraform_professional_outline(lines):
        return {"skills_versions": professional[:2], "upcoming_announcements": [line for line in lines if "will retire" in line.lower()]}
    title = find_first(lines, (HASHICORP_ASSOCIATE_TITLE,))
    study_page = hashicorp_associate_study_page(page_html, lines)
    if study_page is not None:
        _, version_label, section = study_page
    elif title is not None:
        product_version = find_first(lines, ("Product version tested:",), title + 1)
        if product_version is None:
            raise ValueError("Could not find the tested Terraform version")
        product_label = re.sub(
            r"tested:\s*", "tested: ", lines[product_version], flags=re.I
        )
        version_label = f"{HASHICORP_ASSOCIATE_TITLE} - {product_label}"
        section_end = find_first(
            lines,
            (
                "Terraform Authoring and Operations Professional",
                "Terraform Authoring and Operations Advanced",
            ),
            title + 1,
        )
        section = lines[title:section_end] if section_end is not None else lines[title:]
    else:
        title_index = None
        version_label = ""
        for blueprint in HASHICORP_BLUEPRINTS:
            title_index = find_exact(lines, str(blueprint["title"]))
            if title_index is not None:
                version_label = str(blueprint["title"])
                break
        if title_index is None:
            raise ValueError("Could not find a supported HashiCorp exam section")
        section = lines[title_index:]
    announcements = [
        line
        for line in section
        if any(pattern.search(line) for pattern in ANNOUNCEMENT_PATTERNS)
        or "expected launch" in line.casefold()
    ]
    return {
        "skills_versions": [version_label],
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def databricks_exam_title(lines: list[str], before: int) -> str:
    """Return the closest Databricks credential title before a section."""

    candidates = [
        line
        for line in lines[:before]
        if line.startswith("Databricks Certified")
        and "Image:" not in line
        and len(line) < 140
    ]
    if not candidates:
        raise ValueError("Could not find the Databricks certification title")
    return candidates[-1]


def databricks_objective_start(lines: list[str]) -> int | None:
    """Return the first supported Databricks weighted-coverage heading."""

    starts = [
        index
        for marker in DATABRICKS_OBJECTIVE_STARTS
        if (index := find_exact(lines, marker)) is not None
    ]
    return min(starts) if starts else None


def extract_databricks_objectives(page_html: str) -> str:
    """Extract the weighted coverage map from a Databricks exam page."""

    lines = normalize_lines(visible_text(page_html))
    start = databricks_objective_start(lines)
    if start is None:
        raise ValueError("Could not find the Databricks exam coverage section")
    end = find_exact(lines, DATABRICKS_OBJECTIVE_END, start + 1)
    if end is None:
        raise ValueError("Could not find the end of Databricks exam coverage")
    selected = [databricks_exam_title(lines, start), *lines[start:end]]
    if len(selected) < 5 or not any("%" in line for line in selected):
        raise ValueError("Extracted Databricks objective section was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_databricks_status(page_html: str) -> dict[str, list[str]]:
    """Capture public Databricks assessment details and future notices."""

    lines = normalize_lines(visible_text(page_html))
    start = databricks_objective_start(lines)
    if start is None:
        raise ValueError("Could not find the Databricks exam coverage section")
    assessment = find_exact(lines, DATABRICKS_OBJECTIVE_END, start + 1)
    ready = find_exact(lines, "Getting Ready for the Exam", (assessment or start) + 1)
    if assessment is None or ready is None:
        raise ValueError("Could not find Databricks assessment details")
    title = databricks_exam_title(lines, start)
    detail_prefixes = (
        "Type:",
        "Total number of scored questions:",
        "Time limit:",
        "Question types:",
        "Languages:",
        "Delivery method:",
        "Recommended experience:",
        "Validity period:",
    )
    details = [
        line
        for line in lines[assessment + 1 : ready]
        if line.casefold().startswith(tuple(item.casefold() for item in detail_prefixes))
    ]
    if len(details) < 4:
        raise ValueError("Databricks assessment details were unexpectedly short")
    section = lines[start:ready]
    announcements = [
        line
        for line in section
        if any(pattern.search(line) for pattern in ANNOUNCEMENT_PATTERNS)
        or "exam will change" in line.casefold()
        or "exam starting on" in line.casefold()
    ]
    return {
        "skills_versions": [f"{title} — public certification page", *details],
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_aws_objectives(page_html: str) -> str:
    """Extract AWS exam identity, capability summary, and weighted domains."""

    if page_html.startswith("%PDF-"):
        raise ValueError("PDF objectives require manual review")
    lines = normalize_lines(visible_text(page_html))
    titles = [
        line
        for line in lines
        if line.startswith("AWS Certified ")
        and re.search(r"\([A-Z]{2,4}-[A-Z]\d{2}\)$", line)
    ]
    domains = [line for line in lines if AWS_DOMAIN_PATTERN.match(line)]
    if not titles or len(domains) < 3:
        raise ValueError("Could not find the AWS certification title and domains")
    capability_start = find_first(lines, ("The exam also validates a candidate's ability to complete the following tasks:",))
    capability_end = find_first(lines, ("Target candidate description", "Target Candidate Description"), (capability_start or 0) + 1)
    capabilities = (
        lines[capability_start:capability_end]
        if capability_start is not None and capability_end is not None
        else []
    )
    return "\n".join([titles[0], *capabilities, *domains]).strip() + "\n"


def extract_aws_status(page_html: str) -> dict[str, list[str]]:
    """Capture the AWS exam identity and explicit future lifecycle notices."""

    lines = normalize_lines(visible_text(page_html))
    titles = [
        line
        for line in lines
        if line.startswith("AWS Certified ")
        and re.search(r"\([A-Z]{2,4}-[A-Z]\d{2}\)$", line)
    ]
    if not titles:
        raise ValueError("Could not find the AWS certification title")
    announcements = [
        line
        for line in lines
        if any(pattern.search(line) for pattern in ANNOUNCEMENT_PATTERNS)
        or "registration for the beta" in line.casefold()
        or "last day to take" in line.casefold()
    ]
    return {
        "skills_versions": [titles[0]],
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_comptia_objectives(page_html: str) -> str:
    """Extract public CompTIA exam metadata and weighted objective summary."""

    lines = normalize_lines(visible_text(page_html))
    detail_index = find_exact(lines, "Exam details")
    objective_indexes = [
        index
        for index, line in enumerate(lines)
        if "exam objectives summary" in line.casefold()
        or re.search(r"\(V\d+\) exam objectives$", line, re.IGNORECASE)
    ]
    if detail_index is None or not objective_indexes:
        raise ValueError("Could not find CompTIA exam details and objectives")
    objective_index = objective_indexes[-1]
    details = [
        line
        for line in lines[detail_index + 1 : objective_index]
        if line.casefold().startswith(
            tuple(prefix.casefold() for prefix in COMPTIA_DETAIL_PREFIXES)
        )
    ]
    # The discount link is a global footer item added to existing summaries.
    objectives = [line for line in lines[objective_index:] if line != "Customer Discount Program"]
    weighted = [line for line in objectives if re.search(r"\(\d+%\)$", line)]
    if not any(line.startswith("Exam series code:") for line in details) or len(weighted) < 4:
        raise ValueError("Extracted CompTIA objective section was unexpectedly short")
    return "\n".join([*details, *objectives]).strip() + "\n"


def extract_comptia_status(page_html: str) -> dict[str, list[str]]:
    """Capture the CompTIA version, code, launch, and retirement baseline."""

    lines = normalize_lines(visible_text(page_html))
    details = [
        line
        for line in lines
        if line.casefold().startswith(
            tuple(prefix.casefold() for prefix in COMPTIA_DETAIL_PREFIXES)
        )
    ]
    if not any(line.startswith("Exam series code:") for line in details):
        raise ValueError("Could not find the CompTIA exam series code")
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": [
            line for line in details if line.casefold().startswith("retirement:")
        ],
    }


def extract_red_hat_objectives(page_html: str) -> str:
    """Extract the current public performance-task list from a Red Hat exam page."""

    lines = normalize_lines(visible_text(page_html))
    starts = [
        index for index, line in enumerate(lines) if line in RED_HAT_OBJECTIVE_STARTS
    ]
    if not starts:
        raise ValueError("Could not find Red Hat exam objectives")
    start = starts[-1]
    # "Readiness" is also part of health-check objectives (for example,
    # @Readiness in EX378). Only a complete section-heading line ends the list.
    end_markers = {marker.casefold() for marker in RED_HAT_OBJECTIVE_ENDS}
    end = next(
        (index for index in range(start + 1, len(lines))
         if lines[index].casefold() in end_markers),
        None,
    )
    if end is None:
        raise ValueError("Could not find the end of Red Hat exam objectives")
    versions = [
        line
        for line in lines[:start]
        if line.startswith("This exam is based on")
        or line.startswith("Objectives listed for this exam are based on")
    ]
    selected = [*versions, *lines[start:end]]
    if len(selected) < 12:
        raise ValueError("Extracted Red Hat objective section was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_red_hat_status(page_html: str) -> dict[str, list[str]]:
    """Capture Red Hat product-version baselines and version-selection notices."""

    lines = normalize_lines(visible_text(page_html))
    titles = [line for line in lines if re.search(r"\| EX\d{3}$", line)]
    versions = [
        line
        for line in lines
        if line.startswith("This exam is based on")
        or line.startswith("Objectives listed for this exam are based on")
    ]
    if not titles or not versions:
        raise ValueError("Could not find the Red Hat exam and product baseline")
    announcements = [
        line
        for line in lines
        if any(pattern.search(line) for pattern in ANNOUNCEMENT_PATTERNS)
        or "multiple versions of this exam" in line.casefold()
    ]
    return {
        "skills_versions": [titles[0], *list(dict.fromkeys(versions))],
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_linux_foundation_objectives(page_html: str) -> str:
    """Extract Linux Foundation/CNCF domains and public task competencies."""

    lines = normalize_lines(visible_text(page_html))
    start = find_exact(lines, LINUX_FOUNDATION_OBJECTIVE_START)
    end = find_exact(lines, LINUX_FOUNDATION_OBJECTIVE_END, (start or 0) + 1)
    if start is None or end is None:
        raise ValueError("Could not find Linux Foundation domains and competencies")
    selected = lines[start:end]
    weighted = [line for line in selected if re.search(r"\d+\s*%$", line)]
    # Several newly published LF/CNCF credentials use four weighted domains.
    # Keep the completeness floor while accepting that smaller valid exam map.
    if len(weighted) < 4 or len(selected) < 8:
        raise ValueError("Extracted Linux Foundation objectives were unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_linux_foundation_status(page_html: str) -> dict[str, list[str]]:
    """Capture format, duration, software version, validity, and prerequisites."""

    lines = normalize_lines(visible_text(page_html))
    status_markers = (
        "This exam is an online",
        "The exam is based on",
        "Duration of Exam",
        "Certification Valid for",
        "Software Version:",
        "There are no prerequisites",
        "candidates must have taken and passed",
    )
    details = [
        line
        for line in lines
        if line.casefold().startswith(tuple(marker.casefold() for marker in status_markers))
        or any(marker.casefold() in line.casefold() for marker in status_markers[-2:])
    ]
    if not details:
        raise ValueError("Could not find Linux Foundation assessment details")
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": [],
    }


def extract_google_cloud_objectives(page_html: str) -> str:
    """Extract the stable role-level capability list from a certification page."""

    lines = normalize_lines(visible_text(page_html))
    start = next(
        (
            index
            for index, line in enumerate(lines)
            if "assesses your" in line.casefold()
            or line.casefold().endswith("exam assesses")
        ),
        None,
    )
    if start is None:
        raise ValueError("Could not find the Google Cloud capability-list heading")
    end_markers = (
        "Register",
        "View FAQs",
        "Beta coming",
        "About this certification",
        "About this beta certification",
    )
    selected: list[str] = []
    for line in lines[start + 1 :]:
        if any(line.startswith(marker) for marker in end_markers):
            break
        selected.append(line)
    selected = [line for line in selected if line]
    if len(selected) < 4:
        raise ValueError("Google Cloud capability list was unexpectedly short")
    return "\n".join([lines[start], *selected]).strip() + "\n"


def extract_google_cloud_status(page_html: str) -> dict[str, list[str]]:
    """Capture current delivery, lifecycle, beta, and update signals."""

    lines = normalize_lines(visible_text(page_html))
    detail_prefixes = (
        "Length:",
        "Registration fee:",
        "Language:",
        "Languages:",
        "Exam format:",
        "Exam delivery method:",
        "Validity period:",
        "Prerequisites:",
        "Recommended experience:",
    )
    details = [line for line in lines if line.startswith(detail_prefixes)]
    if not details:
        raise ValueError("Could not find Google Cloud certification details")
    announcements = [
        line
        for line in lines
        if "beta coming" in line.casefold()
        or "registration for" in line.casefold()
        or "new version" in line.casefold()
        or "exam was updated" in line.casefold()
        or any(pattern.search(line) for pattern in ANNOUNCEMENT_PATTERNS)
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_cisco_objectives(page_html: str) -> str:
    """Capture Cisco's public exam baseline and preparation scope.

    Cisco publishes detailed blueprints through a JavaScript-rendered Learning
    Network page or a Cisco Public PDF. The stable exam landing page remains a
    useful independent monitor for the live exam/version, high-level scope,
    delivery details, and official preparation route. Detailed PDF objectives
    are still snapshotted and mapped during each guide's source validation.
    """

    lines = [
        line.replace("individual\u2019s", "individual's")
        for line in normalize_lines(visible_text(page_html))
    ]
    start = next(
        (
            index
            for index, line in enumerate(lines)
            if (re.match(r"^\d{3}-\d{3}\b", line) or line in {"CCNA", "CCNA Automation"})
            and not line.endswith(" - Cisco")
            and "Overview" in lines[index + 1 : index + 8]
        ),
        None,
    )
    if start is None:
        raise ValueError("Could not find Cisco exam identity")
    end = find_first(
        lines,
        ("Get the most from your learning journey", "We're here to help", "12 Days of Learning"),
        start + 1,
    )
    if end is None:
        end = len(lines)
    selected = lines[start:end]
    if len(selected) < 10:
        raise ValueError("Extracted Cisco exam baseline was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_cisco_status(page_html: str) -> dict[str, list[str]]:
    """Capture version, delivery, lifecycle, and explicit future Cisco signals."""

    lines = normalize_lines(visible_text(page_html))
    labels = {"Languages", "Duration", "Price", "Prerequisites", "Valid for"}
    details: list[str] = []
    for index, line in enumerate(lines):
        if re.search(r"\bv\d+(?:\.\d+)?\b", line, re.IGNORECASE):
            details.append(line)
        if line in labels and index + 1 < len(lines):
            details.append(f"{line}: {lines[index + 1]}")
        if re.match(r"^(Cost|Languages?|Duration|Prerequisites|Valid for):", line):
            details.append(line)
    if not details:
        identity = next(
            (line for line in lines if re.match(r"^\d{3}-\d{3}\b", line)),
            None,
        )
        if identity is None:
            raise ValueError("Could not find Cisco exam status details")
        details.append(identity)
    announcement_markers = (
        "will be updated",
        "will retire",
        "last day of testing",
        "goes live",
        "will be available",
    )
    announcements = [
        line
        for line in lines
        if any(marker in line.casefold() for marker in announcement_markers)
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_snowflake_objectives(page_html: str) -> str:
    """Capture a SnowPro exam page's public scope and candidate baseline."""

    lines = normalize_lines(visible_text(page_html))
    start = next(
        (
            index
            for index, line in enumerate(lines)
            if re.match(r"^(?:SOL|COF|DEA|GES)-C\d{2}$", line)
        ),
        None,
    )
    if start is None:
        raise ValueError("Could not find Snowflake exam identity")
    end = find_first(lines, ("SnowPro FAQs", "Frequently Asked Questions"), start + 1)
    if end is None:
        end = len(lines)
    selected = lines[start:end]
    if len(selected) < 8:
        raise ValueError("Extracted Snowflake certification scope was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_snowflake_status(page_html: str) -> dict[str, list[str]]:
    """Capture SnowPro version, experience, and explicit lifecycle signals."""

    lines = normalize_lines(visible_text(page_html))
    details = [
        line
        for line in lines
        if re.match(r"^(?:SOL|COF|DEA|GES)-C\d{2}$", line)
        or re.search(r"\b(?:months?|years?)\b.*\b(?:experience|knowledge)\b", line, re.I)
    ]
    if not details:
        raise ValueError("Could not find Snowflake certification status details")
    markers = (
        "is retiring",
        "being replaced",
        "will retire",
        "will be retired",
        "launched on",
        "will be launching",
        "will be released",
    )
    announcements = [
        line for line in lines if any(marker in line.casefold() for marker in markers)
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_isc2_objectives(page_html: str) -> str:
    """Capture an ISC2 outline's weighted domains and public subtopics."""

    lines = normalize_lines(visible_text(page_html))
    start = next(
        (
            index
            for index, line in enumerate(lines)
            if "Certification Exam Outline" in line
            or "Certification Exam Outline Summary" in line
        ),
        None,
    )
    if start is None:
        raise ValueError("Could not find ISC2 exam-outline identity")
    about = next(
        (
            index
            for index, line in enumerate(lines[start + 1 :], start + 1)
            if line.startswith("About ")
        ),
        start + 1,
    )
    first_domain = next(
        (
            index
            for index, line in enumerate(lines[about + 1 :], about + 1)
            if line.startswith("Domain 1:")
        ),
        None,
    )
    if first_domain is None:
        raise ValueError("Could not find ISC2 domain details")
    end_markers = (
        "Additional Examination Information",
        "How is AI Security Incorporated",
        "Quick Links",
    )
    end = min(
        (
            index
            for index, line in enumerate(lines[first_domain + 1 :], first_domain + 1)
            if line.startswith(end_markers)
        ),
        default=len(lines),
    )
    selected = [lines[start], *lines[about:end]]
    weighted = [line for line in selected if re.search(r"\b\d+(?:\.\d+)?%$", line)]
    detailed = [line for line in selected if re.match(r"^\d+\.\d+\s+-\s+", line)]
    if len(weighted) < 5 or len(detailed) < 10:
        raise ValueError("Extracted ISC2 outline was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_isc2_status(page_html: str) -> dict[str, list[str]]:
    """Capture the ISC2 effective baseline, delivery, and experience contract."""

    lines = normalize_lines(visible_text(page_html))
    prefixes = (
        "Effective Date:",
        "EFFECTIVE DATE:",
        "Length of exam",
        "Number of items",
        "Item format",
        "Passing grade",
        "Exam language availability",
        "Language availability",
        "Testing center",
    )
    details: list[str] = []
    labels = {prefix.casefold() for prefix in prefixes[2:]}
    for index, line in enumerate(lines):
        if line.startswith(prefixes[:2]):
            details.append(line)
        elif re.match(
            r"^(?:JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER) \d{1,2}, \d{4}$",
            line,
        ):
            details.append(line)
        elif line.casefold() in labels and index + 1 < len(lines):
            details.append(f"{line}: {lines[index + 1]}")
        elif line.startswith(prefixes[2:]):
            details.append(line)
    experience = next(
        (
            line
            for line in lines
            if line.startswith("Candidates must have a minimum")
            or line.startswith("No work experience")
        ),
        None,
    )
    if experience:
        details.append(experience)
    if not details:
        raise ValueError("Could not find ISC2 exam status details")
    announcement_markers = (
        "effective september",
        "will be based on a new",
        "will take effect",
        "will be updated",
        "will retire",
    )
    announcements = [
        line
        for line in lines
        if any(marker in line.casefold() for marker in announcement_markers)
        and not line.startswith(("Effective Date:", "EFFECTIVE DATE:"))
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


class NvidiaWeightedHeadings(HTMLParser):
    """Pair each topics subheading with the weighted domain heading in its card."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.headings: list[tuple[str, str]] = []
        self.heading: tuple[str, str] | None = None
        self.tag = ""
        self.weight = ""
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"h2", "h3"}:
            self.heading = None
        if tag == "h3":
            label = dict(attrs).get("data-verticalnav-customtitle") or ""
            match = re.search(r":\s*(\d+%)$", label)
            self.weight = match.group(1) if match else ""
        if tag in {"h2", "h3", "h4"}:
            self.tag = tag
            self.parts = []

    def handle_data(self, value: str) -> None:
        if self.tag:
            self.parts.append(value)

    def handle_endtag(self, tag: str) -> None:
        if not self.tag or tag != self.tag:
            return
        text = " ".join("".join(self.parts).split())
        if tag == "h3" and self.weight:
            self.heading = (text, self.weight)
        elif tag == "h4" and text.endswith(" Potential Exam Topics:") and self.heading:
            self.headings.append(self.heading)
            self.heading = None
        self.tag = ""
        self.parts = []


def extract_ncp_aio_cards(page_html: str, lines: list[str], code_index: int, start: int) -> str:
    end = find_exact(lines, "Practice Questions", start + 1)
    if end is None:
        raise ValueError("Could not find the end of NVIDIA AI Operations topics")
    content = lines[start:end]
    headings = NvidiaWeightedHeadings()
    headings.feed(page_html)
    headings.close()
    suffix = " Potential Exam Topics:"
    topics = [index for index, line in enumerate(content) if line.endswith(suffix)]
    weights = [index for index, line in enumerate(content) if re.fullmatch(r"\d+%", line)]
    if (len(topics) < 3 or len(topics) != len(weights) or len(topics) != len(headings.headings)
            or len({name for name, _ in headings.headings}) != len(topics)
            or sum(int(content[i][:-1]) for i in weights) != 100):
        raise ValueError("Incomplete NVIDIA AI Operations domain cards")
    selected = [*lines[code_index - 2:code_index + 1], lines[start]]
    after_previous = 0
    for (name, header_weight), topic, weight in zip(headings.headings, topics, weights):
        caption = content[topic].removesuffix(suffix)
        # The reviewed troubleshooting card repeats the installation caption. Its h3
        # and displayed weight still identify the card; fail on any other mismatch.
        known_caption = name == "Troubleshooting and Optimization" and caption == "Install and Deploy"
        if (not name or name not in content[after_previous:topic]
                or (name != caption and not known_caption)
                or weight <= topic + 1 or weight + 1 >= len(content)
                or content[weight + 1] != "Exam Weight" or content[weight] != header_weight):
            raise ValueError("Incomplete NVIDIA AI Operations domain cards")
        selected.extend([name, header_weight, *content[topic + 1:weight]])
        after_previous = weight + 2
    return "\n".join(selected) + "\n"


def extract_nvidia_objectives(page_html: str) -> str:
    """Capture an NVIDIA certification's public weighted blueprint."""

    lines = normalize_lines(visible_text(page_html))
    code_index = next(
        (
            index
            for index, line in enumerate(lines)
            if re.match(r"^\(NC(?:A|P)-[A-Z0-9]+\)$", line)
        ),
        None,
    )
    if code_index is None or code_index < 2:
        raise ValueError("Could not find NVIDIA certification identity")
    if lines[code_index] == "(NCP-AIO)":
        ncp_preparation = find_exact(
            lines, "NCP-AIO Exam Preparation Topics, Recommended Training and Reading", code_index + 1
        )
        if ncp_preparation is not None:
            return extract_ncp_aio_cards(page_html, lines, code_index, ncp_preparation)
    preparation_heading = (
        f"{lines[code_index].strip('()')} Exam Preparation Topics and Recommended Reading"
    )
    preparation = next(
        (
            index
            for index, line in enumerate(lines[code_index + 1 :], code_index + 1)
            if line == preparation_heading
        ),
        None,
    )
    if preparation is not None:
        end = next(
            (
                index
                for index, line in enumerate(lines[preparation + 1 :], preparation + 1)
                if line in {"Ready to Get Certified?", "Get Certified", "Contact Us", "Stay Informed"}
            ),
            len(lines),
        )
        content = lines[preparation:end]
        weights = [int(line[:-1]) for line in content if re.fullmatch(r"\d+%", line)]
        named_suffix = " Potential Exam Topics:"
        topic_positions = [
            index for index, line in enumerate(content)
            if line == "Exam Topics:" or line.endswith(named_suffix)
        ]
        if (
            len(weights) < 3
            or sum(weights) != 100
            or len(topic_positions) != len(weights)
            or content.count("Exam Weight") != len(weights)
        ):
            raise ValueError("Extracted NVIDIA preparation topics were incomplete")
        weight_positions = [index for index, line in enumerate(content) if re.fullmatch(r"\d+%", line)]
        named_topics = any(content[pos].endswith(named_suffix) for pos in topic_positions)
        selected = [*lines[code_index - 2 : code_index + 1], preparation_heading]
        if named_topics:
            card_headings = NvidiaWeightedHeadings()
            card_headings.feed(page_html)
            card_headings.close()
            if len(card_headings.headings) != len(topic_positions):
                raise ValueError("Extracted NVIDIA preparation topics were incomplete")
        seen_domains: set[str] = set()
        for number, (topic, weight) in enumerate(zip(topic_positions, weight_positions)):
            next_topic = topic_positions[number + 1] if number + 1 < len(topic_positions) else len(content)
            if (
                weight <= topic + 1
                or weight + 1 >= next_topic
                or content[weight + 1] != "Exam Weight"
            ):
                raise ValueError("Extracted NVIDIA preparation topics were incomplete")
            if named_topics:
                domain = content[topic].removesuffix(named_suffix)
                if (not content[topic].endswith(named_suffix) or not domain
                        or card_headings.headings[number] != (domain, content[weight])
                        or domain in seen_domains):
                    raise ValueError("Extracted NVIDIA preparation topics were incomplete")
                seen_domains.add(domain)
                selected.extend([domain, content[weight], *content[topic + 1:weight]])
        if not named_topics:
            selected = [*lines[code_index - 2 : code_index + 1], *content]
        return "\n".join(selected).strip() + "\n"
    blueprint = next(
        (
            index
            for index, line in enumerate(lines[code_index + 1 :], code_index + 1)
            if line == "Exam Blueprint"
            and any(
                "table below" in candidate.casefold()
                for candidate in lines[index + 1 : index + 5]
            )
        ),
        None,
    )
    if blueprint is None:
        raise ValueError("Could not find NVIDIA exam blueprint")
    end = next(
        (
            index
            for index, line in enumerate(lines[blueprint + 1 :], blueprint + 1)
            if line in {"Get Certified", "Contact Us", "Stay Informed"}
        ),
        len(lines),
    )
    selected = [*lines[code_index - 2 : code_index + 1], *lines[blueprint:end]]
    weights = [line for line in selected if re.fullmatch(r"\d+%", line)]
    if len(weights) < 3:
        raise ValueError("Extracted NVIDIA blueprint was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_nvidia_status(page_html: str) -> dict[str, list[str]]:
    """Capture NVIDIA exam delivery, prerequisites, validity, and lifecycle."""

    lines = normalize_lines(visible_text(page_html))
    prefixes = (
        "Duration:",
        "Price:",
        "Certification level:",
        "Subject:",
        "Number of questions:",
        "Hands-on lab:",
        "Multiple-choice section:",
        "Hands-on lab section:",
        "Scoring:",
        "Prerequisites:",
        "Language:",
        "Validity:",
    )
    details = [line for line in lines if line.startswith(prefixes)]
    code = next(
        (line for line in lines if re.match(r"^\(NC(?:A|P)-[A-Z0-9]+\)$", line)),
        None,
    )
    if code:
        details.insert(0, code.strip("()"))
    if code == "(NCP-AIO)" and find_exact(
        lines, "NCP-AIO Exam Preparation Topics, Recommended Training and Reading"
    ) is not None:
        structure = find_exact(lines, "Exam Structure")
        end = find_exact(lines, "Certification Learning Path", structure + 1) if structure is not None else None
        if structure is None or end is None:
            raise ValueError("Incomplete NVIDIA AI Operations assessment details")
        section = lines[structure + 1:end]
        if (not any("multiple-choice" in line and "performance-based" in line for line in section)
                or not any("challenge" in line.casefold() for line in section)):
            raise ValueError("Incomplete NVIDIA AI Operations assessment details")
        details.extend(section)
    if len(details) < 6:
        raise ValueError("Could not find NVIDIA exam status details")
    announcements = [
        line
        for line in lines
        if "coming soon" in line.casefold()
        or "will retire" in line.casefold()
        or "will be retired" in line.casefold()
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_salesforce_objectives(page_html: str) -> str:
    """Capture weighted objectives from Salesforce Help or Trailhead prep."""

    lines = normalize_lines(visible_text(page_html))
    start = next(
        (
            index
            for index, line in enumerate(lines)
            if line in {"Exam Outline", "This exam covers these key topics, each making up a certain percentage of the exam."}
        ),
        None,
    )
    if start is None:
        raise ValueError("Could not find Salesforce exam objectives")
    end_markers = {
        "Preparing for the Exam",
        "Recommended Training and Resources",
        "Exam Logistics and Policies",
    }
    end = next(
        (
            index
            for index, line in enumerate(lines[start + 1 :], start + 1)
            if line in end_markers
        ),
        len(lines),
    )
    selected = lines[start:end]
    weights = [line for line in selected if re.search(r"\b\d+%$", line)]
    if len(weights) < 4:
        raise ValueError("Extracted Salesforce blueprint was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_salesforce_status(page_html: str) -> dict[str, list[str]]:
    """Capture Salesforce exam delivery, release, and maintenance signals."""

    lines = normalize_lines(visible_text(page_html))
    prefixes = (
        "Content:",
        "Time allotted",
        "Passing score:",
        "Version:",
        "Registration fee:",
        "Retake fee:",
        "Delivery options:",
        "References:",
        "Prerequisite:",
        "Language offerings:",
    )
    details = [line for line in lines if line.startswith(prefixes)]
    maintenance = next(
        (
            line
            for line in lines
            if "maintenance modules" in line.casefold()
            or "maintenance module" in line.casefold()
        ),
        None,
    )
    if maintenance:
        details.append(maintenance)
    if not details:
        raise ValueError("Could not find Salesforce exam status details")
    announcement_markers = (
        "will retire",
        "retiring",
        "will be updated",
        "effective",
    )
    announcements = [
        line
        for line in lines
        if any(marker in line.casefold() for marker in announcement_markers)
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_mongodb_objectives(page_html: str) -> str:
    """Capture MongoDB's public exam identity and any exposed domain/objective lines.

    MongoDB publishes exam contracts on public landing pages while the detailed
    30-minute study guides use free enrollment. Preserve exposed sections when
    available and otherwise monitor the exact study-guide identity rather than
    attempting to cross an authentication boundary.
    """

    lines = normalize_lines(visible_text(page_html))
    selected = [
        line
        for line in lines
        if re.search(r"\b(?:domain|section|objective)\s+\d+", line, re.I)
        or "Exam Study Guide" in line
        or "Exam Guide" in line
        or line.startswith("MongoDB Associate")
    ]
    selected = list(dict.fromkeys(selected))
    if not selected:
        raise ValueError("Could not find MongoDB study-guide identity or objectives")
    return "\n".join(selected).strip() + "\n"


def extract_mongodb_status(page_html: str) -> dict[str, list[str]]:
    """Capture public MongoDB exam-contract and lifecycle signals."""

    lines = normalize_lines(visible_text(page_html))
    labels = {
        "TEST FORMAT",
        "ITEM FORMAT",
        "DELIVERY FORMAT",
        "TIME ALLOTTED",
        "PREREQUISITES",
        "COST",
        "EXAM PRICE",
        "LANGUAGE",
        "EXAM AVAILABLE",
    }
    details: list[str] = []
    for index, line in enumerate(lines):
        if line.upper() in labels:
            details.append(line)
            if index + 1 < len(lines):
                details.append(lines[index + 1])
    if not details:
        details = [line for line in lines if "30 Minutes" in line or line == "FREE"]
    if not details:
        raise ValueError("Could not find MongoDB exam status details")
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in ("will retire", "retiring", "updated learning path", "available beginning")
        )
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_servicenow_objectives(page_html: str) -> str:
    """Capture the weighted scope from a public ServiceNow mainline blueprint."""

    lines = normalize_lines(visible_text(page_html))
    start = next(
        (index for index, line in enumerate(lines) if line == "Exam Scope"),
        None,
    )
    if start is None:
        raise ValueError("Could not find ServiceNow Exam Scope")
    end = next(
        (
            index
            for index in range(start + 1, len(lines))
            if lines[index] in {"Exam Registration", "Exam Structure"}
        ),
        len(lines),
    )
    selected = lines[start:end]
    weights = [line for line in selected if re.fullmatch(r"\d+(?:\.\d+)?%", line)]
    if len(weights) < 4:
        raise ValueError("Extracted ServiceNow blueprint was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_servicenow_status(page_html: str) -> dict[str, list[str]]:
    """Capture ServiceNow revision, delivery, scoring, and maintenance signals."""

    lines = normalize_lines(visible_text(page_html))
    details = [
        line
        for line in lines
        if line.startswith("Updated ")
        or line.startswith("The exam duration is ")
        or line.startswith("The exam consists of ")
        or "Pearson test center" in line
        or "cut score" in line.casefold()
        or "maintenance exams" in line.casefold()
        or "Certification Maintenance Program" in line
        or "90 days" in line
    ]
    if not details:
        raise ValueError("Could not find ServiceNow exam status details")
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in ("will retire", "retiring", "effective", "available from")
        )
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_palo_alto_networks_objectives(page_html: str) -> str:
    """Capture the public objective statement from a PANW certification page.

    Detailed weighted objectives live in a linked datasheet. The stable landing
    page is monitored for credential identity and its public objective statement;
    each published guide separately snapshots and health-checks the datasheet.
    """

    lines = normalize_lines(visible_text(page_html))
    start = next((index for index, line in enumerate(lines[:-1]) if line == "Objectives" and lines[index + 1] != "Target Audience"), None)
    if start is None:
        raise ValueError("Could not find Palo Alto Networks certification objectives")
    end = next(
        (
            index
            for index, line in enumerate(lines[start + 1 :], start + 1)
            if line == "Target Audience"
        ),
        len(lines),
    )
    selected = lines[start:end]
    if len(selected) < 2:
        raise ValueError("Palo Alto Networks objective statement was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_palo_alto_networks_status(page_html: str) -> dict[str, list[str]]:
    """Capture PANW level, format, platform, and public lifecycle signals."""

    lines = normalize_lines(visible_text(page_html))
    details: list[str] = []
    labels = {"Level:", "Format:", "Platform:"}
    for index, line in enumerate(lines):
        if line in labels and index + 1 < len(lines):
            details.append(f"{line} {lines[index + 1]}")
    target = next(
        (
            lines[index + 1]
            for index, line in enumerate(lines[:-1])
            if line == "Target Audience" and lines[index + 1] != "Recommended Prerequisites"
        ),
        None,
    )
    if target:
        details.append(f"Target Audience: {target}")
    if len(details) < 3:
        raise ValueError("Could not find Palo Alto Networks certification status details")
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in ("will retire", "retiring", "coming soon", "available beginning")
        )
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_fortinet_objectives(page_html: str) -> str:
    """Capture a Fortinet NSE certification scope or detailed exam topics."""

    lines = normalize_lines(visible_text(page_html))
    coming_soon = next(
        (line for line in lines if line.casefold().rstrip("!") == "coming soon"),
        None,
    )
    if coming_soon is not None and not any(
        marker in lines for marker in ("Exam Topics", "Description", "Program Requirements")
    ):
        title = next(
            (line for line in lines if line.startswith("NSE Industry - ")),
            "Fortinet certification",
        )
        title = title.split(" | ", 1)[0]
        return f"{title}\n{coming_soon}\n"
    topic_start = next(
        (index for index, line in enumerate(lines) if line == "Exam Topics"),
        None,
    )
    if topic_start is not None:
        topic_end = next(
            (
                index
                for index, line in enumerate(lines[topic_start + 1 :], topic_start + 1)
                if line == "Training Resources"
            ),
            len(lines),
        )
        selected = lines[topic_start:topic_end]
        if len(selected) < 10:
            raise ValueError("Fortinet exam topics were unexpectedly short")
        return "\n".join(selected).strip() + "\n"
    start = next((index for index, line in enumerate(lines) if line == "Description"), None)
    end = next(
        (
            index
            for index, line in enumerate(lines)
            if line == "Program Requirements"
        ),
        None,
    )
    if start is None or end is None or end <= start + 1:
        raise ValueError("Could not find Fortinet certification description")
    selected = lines[start:end]
    if len(selected) < 3:
        raise ValueError("Fortinet certification description was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_fortinet_status(page_html: str) -> dict[str, list[str]]:
    """Capture Fortinet requirements, validity, and dated availability signals."""

    lines = normalize_lines(visible_text(page_html))
    coming_soon = next(
        (line for line in lines if line.casefold().rstrip("!") == "coming soon"),
        None,
    )
    if coming_soon is not None and not any(
        marker in lines for marker in ("Exam Details", "Program Requirements")
    ):
        return {
            "skills_versions": [coming_soon],
            "upcoming_announcements": [
                "Fortinet has announced the certification but has not published "
                "objectives or an availability date."
            ],
        }
    details_start = next(
        (index for index, line in enumerate(lines) if line == "Exam Details"),
        None,
    )
    if details_start is not None:
        details_end = next(
            (
                index
                for index, line in enumerate(lines[details_start + 1 :], details_start + 1)
                if line == "Exam Topics"
            ),
            len(lines),
        )
        details = lines[details_start:details_end]
        status_lines = []
        upcoming_statuses = []
        for index, line in enumerate(lines):
            if not line.startswith("Status:"):
                continue
            status = line.removeprefix("Status:").strip()
            if not status and index + 1 < len(lines):
                status = lines[index + 1]
            if status:
                status_lines.append(status)
            if "coming soon" in status.casefold():
                title = lines[index - 1] if index else "Fortinet exam"
                upcoming_statuses.append(f"{title}: {status}")
        announcements = [
            line
            for line in lines
            if any(
                marker in line.casefold()
                for marker in ("will be available", "will retire", "last delivery", "discontinued")
            )
        ]
        if len(details) < 5:
            raise ValueError("Fortinet exam details were unexpectedly short")
        return {
            "skills_versions": list(dict.fromkeys(status_lines + details)),
            "upcoming_announcements": list(dict.fromkeys(announcements + upcoming_statuses)),
        }
    start = next(
        (index for index, line in enumerate(lines) if line == "Program Requirements"),
        None,
    )
    end = next(
        (
            index
            for index, line in enumerate(lines[start + 1 :], start + 1)
            if line == "Digital Badges"
        ),
        len(lines),
    ) if start is not None else None
    if start is None or end is None or end <= start + 1:
        raise ValueError("Could not find Fortinet certification requirements")
    requirements = lines[start:end]
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in (
                "will be available",
                "will retire",
                "last delivery",
                "discontinued",
                "coming soon",
            )
        )
    ]
    return {
        "skills_versions": requirements,
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_splunk_objectives(page_html: str) -> str:
    """Capture the role and product scope from a Splunk certification track."""

    lines = normalize_lines(visible_text(page_html))
    # Splunk's global navigation also contains title-case "Overview". The
    # all-caps headings delimit the certification-track content itself.
    start = next((index for index, line in enumerate(lines) if line == "OVERVIEW"), None)
    search_from = (start + 1) if start is not None else 0
    end = next(
        (
            index
            for index, line in enumerate(lines[search_from:], search_from)
            if line == "GETTING STARTED"
        ),
        None,
    )
    if start is None or end is None or end <= start + 1:
        raise ValueError("Could not find the Splunk certification overview")
    selected = lines[start:end]
    if len(selected) < 3:
        raise ValueError("Splunk certification overview was unexpectedly short")
    return "\n".join(selected).strip() + "\n"


def extract_splunk_status(page_html: str) -> dict[str, list[str]]:
    """Capture Splunk exam details and explicit lifecycle announcements."""

    lines = normalize_lines(visible_text(page_html))
    start = find_exact(lines, "Exam Details:")
    end = find_exact(lines, "Preparation:", (start + 1) if start is not None else 0)
    if start is None or end is None or end <= start + 1:
        raise ValueError("Could not find Splunk exam details")
    details = lines[start:end]
    if len(details) < 6:
        raise ValueError("Splunk exam details were unexpectedly short")
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in (
                "will retire",
                "retirement date",
                "beta exam",
                "beta results",
            )
        )
    ]
    return {
        "skills_versions": details,
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_isaca_objectives(page_html: str) -> str:
    """Capture the public ISACA job-practice domains, subtopics, and tasks."""

    lines = normalize_lines(visible_text(page_html))
    start = next(
        (
            index
            for index, line in enumerate(lines)
            if line.casefold().startswith("job practice areas tested for")
        ),
        None,
    )
    end = next(
        (
            index
            for index, line in enumerate(lines[(start + 1) if start is not None else 0 :], (start + 1) if start is not None else 0)
            if line.casefold().startswith("getting ready for")
        ),
        None,
    )
    if start is None or end is None or end <= start + 10:
        raise ValueError("Could not find the ISACA job-practice outline")
    selected = lines[start:end]
    if not any("domain" in line.casefold() and "%" in line for line in selected):
        raise ValueError("ISACA job-practice outline did not contain weighted domains")
    return "\n".join(selected).strip() + "\n"


def extract_isaca_status(page_html: str) -> dict[str, list[str]]:
    """Capture ISACA exam size and explicit content-update announcements."""

    lines = normalize_lines(visible_text(page_html))
    exam_lines: list[str] = []
    for index, line in enumerate(lines):
        if "exam consists of 150" not in line.casefold():
            continue
        statement = line
        if "questions covering" not in line.casefold() and index + 1 < len(lines):
            statement = f"{line} {lines[index + 1]}"
        exam_lines.append(statement)
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in (
                "exam content outline will be updated",
                "exam will reflect the new exam content outline",
                "updated preparation material",
            )
        )
    ]
    if not exam_lines:
        raise ValueError("Could not find ISACA exam question-count statement")
    return {
        "skills_versions": list(dict.fromkeys(exam_lines)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def python_section_syllabus(lines: list[str]):
    """New Python Institute layout has numbered sections and no PDF download footer."""
    if "Syllabus contents" not in lines or "Exam code" not in lines:
        return None
    exam = lines[lines.index("Exam code") - 1]
    version = next((line for line in lines if line.startswith("Blueprint version ")), "")
    start = lines.index("Syllabus contents")
    end = lines.index("Passing requirement", start)
    sections = lines[start:end]
    count = re.search(r"(\d+) objectives", version)
    if (not re.fullmatch(r"PC[A-Z0-9]+-\d+-\d+", exam) or not count
            or sum(line.startswith("Objective ") for line in sections) != int(count[1])):
        raise ValueError("Incomplete Python Institute section syllabus")
    # Retain identifiers and fingerprints of the descriptions and subordinate skills.
    result = []
    for line in sections:
        if re.match(r"^(Objective \d|Section \d)", line):
            result.append(" ".join(line.split()[:2]))
    return [exam, version], [*result, "Syllabus SHA256 " + digest("\n".join(sections))]


def extract_python_institute_objectives(page_html: str) -> str:
    """Capture a Python Institute exam syllabus without page chrome."""

    lines = normalize_lines(visible_text(page_html))
    if modern := python_section_syllabus(lines):
        return "\n".join(modern[1]) + "\n"
    start = next(
        (
            index
            for index, line in enumerate(lines)
            if line.casefold() == "exam syllabus contents"
        ),
        None,
    )
    if start is None:
        start = next(
            (
                index
                for index, line in enumerate(lines)
                if re.match(r"^(block|section) 1[: -]", line, re.IGNORECASE)
            ),
            None,
        )
    end = next(
        (
            index
            for index, line in enumerate(
                lines[(start + 1) if start is not None else 0 :],
                (start + 1) if start is not None else 0,
            )
            if line.casefold().startswith("download ")
            and "syllabus" in line.casefold()
        ),
        None,
    )
    if start is None or end is None or end <= start + 10:
        raise ValueError("Could not find the Python Institute exam syllabus")
    selected = lines[start:end]
    if not any(
        re.match(r"^(block|section) 4[: -]", line, re.IGNORECASE)
        for line in selected
    ):
        raise ValueError("Python Institute syllabus did not contain four blocks")
    return "\n".join(selected).strip() + "\n"


def extract_python_institute_status(page_html: str) -> dict[str, list[str]]:
    """Capture the exam code, active state, alignment date, and transitions."""

    lines = normalize_lines(visible_text(page_html))
    if modern := python_section_syllabus(lines):
        return {"skills_versions": modern[0], "upcoming_announcements": [line for line in lines if "scheduled for retirement" in line.lower()]}
    details = [
        line
        for line in lines
        if re.match(
            r"^(exam:|status:|last updated:|aligned with exam\b)",
            line,
            re.IGNORECASE,
        )
    ]
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in (
                "scheduled for retirement",
                "status: in development",
                "scheduled for release",
            )
        )
    ]
    if not any(
        re.search(r"\bpc[a-z0-9]*-\d{2}", line, re.IGNORECASE)
        for line in details
    ):
        raise ValueError("Could not find Python Institute exam-version details")
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_cpp_institute_objectives(page_html: str) -> str:
    """Capture the embedded C++ Institute objective blocks."""

    lines = normalize_lines(visible_text(page_html))
    start = find_exact(lines, "Exam Objectives by Block")
    end = find_exact(lines, "MQC Profile", (start + 1) if start is not None else 0)
    if start is None or end is None or end <= start + 10:
        raise ValueError("Could not find the C++ Institute objective blocks")
    selected = lines[start:end]
    if not any(re.match(r"^Block 4\b", line, re.IGNORECASE) for line in selected):
        raise ValueError("C++ Institute outline did not contain four blocks")
    return "\n".join(selected).strip() + "\n"


def extract_cpp_institute_status(page_html: str) -> dict[str, list[str]]:
    """Capture active C/C++ exam versions and syllabus alignment dates."""

    lines = normalize_lines(visible_text(page_html))
    details = [
        line
        for line in lines
        if "(active)" in line.casefold()
        or line.casefold().startswith("last updated:")
        or line.casefold().startswith("aligned with exam ")
    ]
    if not any("(active)" in line.casefold() for line in details):
        raise ValueError("Could not find an active C++ Institute exam version")
    return {"skills_versions": list(dict.fromkeys(details)), "upcoming_announcements": []}


def extract_js_institute_objectives(page_html: str) -> str:
    """Capture the JS Institute exam-scope blocks without page chrome."""

    lines = normalize_lines(visible_text(page_html))
    start = find_exact(lines, "Exam Scope")
    end = find_exact(lines, "Terms & Policies", (start + 1) if start is not None else 0)
    if end is None:
        end = find_first(lines, ("FAQ and Quick References",), (start + 1) if start is not None else 0)
    if start is None or end is None or end <= start + 10:
        raise ValueError("Could not find the JS Institute exam scope")
    selected = lines[start:end]
    if not any("block #4" in line.casefold() for line in selected):
        raise ValueError("JS Institute outline did not contain four blocks")
    return "\n".join(selected).strip() + "\n"


def extract_js_institute_status(page_html: str) -> dict[str, list[str]]:
    """Capture active JS Institute exam versions and transition notices."""

    lines = normalize_lines(visible_text(page_html))
    details = [line for line in lines if "status: active" in line.casefold()]
    announcements = [
        line
        for line in lines
        if any(
            marker in line.casefold()
            for marker in ("status: in development", "scheduled for retirement")
        )
    ]
    if not details:
        raise ValueError("Could not find an active JS Institute exam version")
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": list(dict.fromkeys(announcements)),
    }


def extract_microsoft_office_objectives(page_html: str) -> str:
    """Capture the public MOS objective groups from a Microsoft credential page."""

    lines = normalize_lines(visible_text(page_html))
    start = find_exact(lines, "Assessed on this exam")
    if start is None:
        raise ValueError("Could not find the Microsoft Office assessed-skills section")
    end = find_first(
        lines,
        ("Need accommodations?", "Download exam skills outline", "Two ways to prepare"),
        start + 1,
    )
    if end is None:
        end = len(lines)
    selected = lines[start:end]
    if len(selected) < 5:
        raise ValueError("Microsoft Office assessed-skills section was too short")
    return "\n".join(selected).strip() + "\n"


def extract_microsoft_office_status(page_html: str) -> dict[str, list[str]]:
    """Capture the MOS product version, duration, and retirement signal."""

    lines = normalize_lines(visible_text(page_html))
    details: list[str] = []
    title = next(
        (
            line
            for line in lines
            if "Microsoft 365 Apps" in line
            and (line.startswith("Exam MO-") or line.startswith("Microsoft Office Specialist:"))
        ),
        None,
    )
    # Role-based MOS pages can identify the exam only in the outline link
    # and omit the timed-assessment sentence used by application exams.
    outline = next((line for line in lines if re.fullmatch(r"Exam MO-\d+ skills outline", line)), None)
    role_based = not title and outline and "Schedule exam" in lines and "Assessed on this exam" in lines
    if role_based:
        title = next((line for line in lines if line.startswith("Microsoft Office Specialist: ")
                      and line.endswith(" Associate")), None)
        details.append(outline)
    if title:
        details.append(title)
    details.extend(
        line
        for line in lines
        if line.startswith("You will have ") and "complete this assessment" in line
    )
    retirement_index = find_exact(lines, "Retirement date:")
    retirement = (
        lines[retirement_index + 1]
        if retirement_index is not None and retirement_index + 1 < len(lines)
        else "none listed"
    )
    details.append(f"Retirement date: {retirement}")
    if not title or (not role_based and not any("assessment" in line for line in details)):
        raise ValueError("Could not find the active Microsoft Office exam contract")
    announcements = [] if retirement.casefold() in {"none", "none listed"} else [
        f"Retirement date: {retirement}"
    ]
    return {
        "skills_versions": list(dict.fromkeys(details)),
        "upcoming_announcements": announcements,
    }


def extract_ibm_certification_objectives(page_json: str) -> str:
    """Capture IBM's public machine-readable exam contract and objectives."""

    try:
        payload = json.loads(page_json)
    except json.JSONDecodeError as error:
        raise ValueError("IBM objective endpoint did not return JSON") from error
    objectives = payload.get("OBJECTIVES")
    if not isinstance(objectives, list) or not objectives:
        raise ValueError("IBM objective endpoint did not include objectives")
    lines = [
        f"Exam: {payload.get('EXAM_SERIES_CODE')} — {payload.get('EXAM_TITLE')}",
        f"Status: {payload.get('EXAM_STATUS')}",
        f"Questions: {payload.get('EXAM_NUMBER_OF_QUESTIONS')}",
        f"Questions to pass: {payload.get('EXAM_NUMBER_OF_QUESTIONS_TO_PASS')}",
        f"Time allowed: {payload.get('EXAM_TIME_LIMIT')} minutes",
    ]
    for objective in objectives:
        title = str(objective.get("EXAM_OBJECTIVE_TITLE", "")).strip()
        weight = str(objective.get("PERCENTAGE_OF_OBJECTIVE_QUESTIONS", "")).strip()
        description = normalize_lines(
            visible_text(str(objective.get("EXAM_OBJECTIVE_DESCRIPTION", "")))
        )
        if not title or not weight or not description:
            raise ValueError("IBM objective endpoint contained an incomplete objective")
        lines.append(f"{title} ({weight}%)")
        lines.extend(f"- {line}" for line in description)
    return "\n".join(lines).strip() + "\n"


def extract_ibm_certification_status(page_json: str) -> dict[str, list[str]]:
    """Capture IBM's live/withdrawn state and dated exam baseline."""

    try:
        payload = json.loads(page_json)
    except json.JSONDecodeError as error:
        raise ValueError("IBM status endpoint did not return JSON") from error
    code = str(payload.get("EXAM_SERIES_CODE", "")).strip()
    status = str(payload.get("EXAM_STATUS", "")).strip()
    modified = str(payload.get("LAST_MODIFIED_BY_DATE", "")).split(" ", 1)[0]
    if not code or not status or not modified:
        raise ValueError("IBM status endpoint did not include a complete exam baseline")
    details = [f"Exam {code}; status {status}; last modified {modified}"]
    announcements = []
    replacement = payload.get("REPLACE_BY_EXAM_SERIES_CODE")
    withdrawal = payload.get("WITHDRAWAL_DATE")
    if replacement:
        announcements.append(f"Replacement exam: {replacement}")
    if withdrawal:
        announcements.append(f"Withdrawal date: {withdrawal}")
    return {
        "skills_versions": details,
        "upcoming_announcements": announcements,
    }


def parse_oracle_learning_path_payload(page_payload: str) -> dict[str, object]:
    """Parse either legacy Oracle Learn JavaScript or current MyLearn JSON."""

    match = re.search(
        r"var\s+globalLpData\s*=\s*(\{.*\})\s*;?\s*$",
        page_payload,
        re.DOTALL,
    )
    if match is not None:
        payload = json.loads(match.group(1))
    else:
        try:
            payload = json.loads(page_payload)
        except json.JSONDecodeError as error:
            raise ValueError("Could not find Oracle learning-path data") from error
        if isinstance(payload, dict) and isinstance(payload.get("lpPageData"), dict):
            payload = payload["lpPageData"]
    if not isinstance(payload, dict):
        raise ValueError("Oracle learning-path data was not an object")
    return payload


def oracle_learning_path_exams(payload: dict[str, object]) -> list[dict[str, object]]:
    """Return exam children, including newer records that encode only the name."""

    exams = [
        child
        for child in payload.get("containerChildren", [])
        if isinstance(child, dict)
        and (
            child.get("examSeriesCode")
            or re.search(r"\b1Z0-\d+(?:-\d+)?\b", str(child.get("name", "")))
        )
    ]
    if not exams:
        raise ValueError("Oracle learning path does not expose an exam record")
    for exam in exams:
        if not exam.get("examSeriesCode"):
            code = re.search(r"\b1Z0-\d+(?:-\d+)?\b", str(exam.get("name", "")))
            if code is not None:
                exam["examSeriesCode"] = code.group(0)
    return exams


def oracle_scope_lines(payload: dict[str, object]) -> list[str]:
    """Select stable public capability text from an Oracle learning path."""

    description = html.unescape(str(payload.get("description", "")))
    lines = normalize_lines(visible_text(description))
    start = next(
        (
            index + 1
            for index, line in enumerate(lines)
            if line.casefold().startswith((
                "skills you will learn", "upon completion of this learning path, you will be able to"
            ))
        ),
        None,
    )
    if start is not None:
        end = next(
            (
                index
                for index in range(start, len(lines))
                if lines[index].casefold().startswith(
                    ("this learning path", "target personas", "instructor", "this course is intended for")
                )
            ),
            len(lines),
        )
        selected = lines[start:end]
    else:
        selected = [
            line
            for line in lines
            if not line.casefold().startswith(("instructor", "prerequisites"))
        ]

    # Some concise paths publish the useful course outcomes in the first course
    # child rather than as a separate learning-path skill list.
    if len(selected) < 3:
        for child in payload.get("containerChildren", []):
            if not isinstance(child, dict) or str(child.get("typeId")) != "22":
                continue
            benefits = html.unescape(html.unescape(str(child.get("benefits", ""))))
            for line in normalize_lines(visible_text(benefits)):
                if line not in selected:
                    selected.append(line)
            if len(selected) >= 3:
                break
    if not selected:
        raise ValueError("Oracle learning-path skill list was unexpectedly empty")
    return selected


def extract_oracle_learning_path_objectives(page_payload: str) -> str:
    """Extract the public exam identity and skill groups from Oracle Learn data."""

    payload = parse_oracle_learning_path_payload(page_payload)
    exams = oracle_learning_path_exams(payload)
    exam = exams[0]
    selected = [
        f"Learning path: {str(payload.get('name', '')).strip()}",
        (
            f"Exam: {exam.get('examSeriesCode')} — "
            f"{str(exam.get('name', '')).strip()}"
        ),
        *oracle_scope_lines(payload),
    ]
    return "\n".join(selected).strip() + "\n"


def extract_oracle_learning_path_status(
    page_payload: str,
) -> dict[str, list[str]]:
    """Capture Oracle exam duration and the current learning-path baseline."""

    payload = parse_oracle_learning_path_payload(page_payload)
    exams = oracle_learning_path_exams(payload)
    exam = exams[0]
    duration = int(str(exam.get("duration", "0")) or "0") // 60
    details = [
        f"Current Oracle learning path: {str(payload.get('name', '')).strip()}",
        f"Exam: {exam.get('examSeriesCode')}",
    ]
    if duration:
        details.append(f"Duration: {duration} minutes")
    if payload.get("totalDuration"):
        details.append(f"Learning path duration: {payload.get('totalDuration')} hours")
    return {"skills_versions": details, "upcoming_announcements": []}


def fetch_oracle_mylearn_payload(url: str, timeout: int = 45) -> str:
    """Fetch current public MyLearn page data with a short-lived guest token."""

    hostname = validate_public_https_url(url, label="Oracle MyLearn URL")
    allowed_hosts = same_site_hosts(hostname)
    container = re.search(r"/(\d+)/?$", urlparse(url).path)
    if container is None:
        raise ValueError("Oracle MyLearn URL does not end with a container id")
    login_url = urljoin(
        url,
        "/api/authorization/login/guest?url=" + quote(url, safe=""),
    )
    login_request = Request(
        login_url,
        headers={"User-Agent": USER_AGENT, "Accept": "text/html"},
    )

    def guest_redirect() -> str:
        with open_public_https(
            login_request, timeout=timeout, allowed_redirect_hosts=allowed_hosts
        ) as response:
            return response.geturl()

    redirect_url = retry_transient(guest_redirect)
    token = parse_qs(urlparse(redirect_url).query).get("access_t", [""])[0]
    if not token:
        raise ValueError("Oracle MyLearn guest login did not return an access token")
    container_id = container.group(1)
    api_url = urljoin(
        url,
        f"/api/eml-content/learning-path/{container_id}/{container_id}/pagedata/",
    )
    api_request = Request(
        api_url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )

    def page_data() -> bytes:
        with open_public_https(
            api_request, timeout=timeout, allowed_redirect_hosts=allowed_hosts
        ) as response:
            return response.read()

    return retry_transient(page_data).decode("utf-8")


def read_exam_pdf(payload: bytes) -> str:
    """Reject login pages, scans and incomplete downloads rather than accepting empty outlines."""
    from pypdf import PdfReader
    if not payload.startswith(b"%PDF-") or len(payload) > 12 * 1024 * 1024:
        raise ValueError("Expected an exam PDF of at most 12 MiB")
    try:
        pdf = PdfReader(io.BytesIO(payload))
        if len(pdf.pages) > 80:
            raise ValueError("Unexpectedly long exam guide")
        return "\n".join(page.extract_text() for page in pdf.pages)
    except Exception as exc:
        raise ValueError("Unable to read exam guide PDF") from exc


VCDX_BLUEPRINT = "https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint"


def scanned_blueprint(payload: bytes, label: str = "VCDX scanned") -> str:
    """Track the complete edition when a section parser is unavailable. Any byte change needs visual review."""
    if (not payload.startswith(b"%PDF-") or b"%%EOF" not in payload[-1024:]
            or len(payload) > 12 * 1024 * 1024):
        raise ValueError("Invalid blueprint download")
    return label + " blueprint " + hashlib.sha256(payload).hexdigest()


def fetch_exam_pdf(url: str) -> str:
    hostname = validate_public_https_url(url, label="Objective URL")
    request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/pdf"})
    with open_public_https(request, timeout=45, allowed_redirect_hosts=same_site_hosts(hostname)) as response:
        payload = response.read(12 * 1024 * 1024 + 1)
        if hostname == "everpath-course-content.s3-accelerate.amazonaws.com":
            return scanned_blueprint(payload, "Claude partner")
        if hostname in {"certification-learning.hpe.com", "www.crowdstrike.com", "www.zscaler.com", "services.google.com"}:
            return scanned_blueprint(payload, "Provider exam")
        return scanned_blueprint(payload) if url == VCDX_BLUEPRINT else read_exam_pdf(payload)


def pdf_sections(text: str) -> tuple[str, list[re.Match]]:
    if re.fullmatch(r"VCDX scanned blueprint [a-f0-9]{64}", text):
        label, pattern = "Document", r"^(VCDX)"
    elif re.fullmatch(r"Claude partner blueprint [a-f0-9]{64}", text):
        label, pattern = "Document", r"^(Claude)"
    elif re.fullmatch(r"Provider exam blueprint [a-f0-9]{64}", text):
        label, pattern = "Document", r"^(Provider)"
    elif "Domains Covered by the Test" in text and "Citrix" in text:
        label, pattern = "Module", r"\bModule\s+(\d+)\s*:"
    elif "VMware" in text and "6V0-23.26" in text:
        label, pattern = "Topic", r"(?m)^0?([1-9]|1\d|2[0-4]) (?=[A-Z])"
    elif "VMware" in text and "6V0-24.26" in text:
        label, pattern = "Section", r"(?m)^Section (\d+) [–-]"
    elif "VMware" in text and "Exam" in text:
        label, pattern = "Objective", r"\bObjective\s+(\d+\.\d+)\b"
    else:
        raise ValueError("Unknown exam guide format")
    matches = list(re.finditer(pattern, text))
    if not matches:
        raise ValueError(f"No {label} identifiers in exam guide")
    return label, matches


def pdf_objectives(text: str) -> str:
    """Detect edits within sections without redistributing the issuer's question blueprint."""
    label, matches = pdf_sections(text)
    lines = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        section = " ".join(text[match.start():end].split())
        lines.append(f"{label} {match[1]} {digest(section)}")
    return "\n".join(lines) + "\n"


def pdf_status(text: str) -> dict:
    label, sections = pdf_sections(text)
    return {"unit": label, "count": len(sections), "document_sha256": digest(" ".join(text.split()))}


def provider_outline(page_html: str) -> list[str]:
    """Select the issuer's public outline or preparation scope, excluding global navigation."""
    lines = normalize_lines(visible_text(page_html))
    if not lines:
        raise ValueError("Empty provider page")
    if lines[0].startswith("Earn ") and "Learning - Atlassian Community" in lines[0]:
        # Atlassian's interactive certification pages carry their current exam topics
        # as an escaped JSON property inside the saved page HTML.
        raw = page_html.replace('\\"', '"')
        property_at = raw.find('"examTopics"')
        if property_at < 0:
            raise ValueError("Missing Atlassian exam topics")
        array_at = raw.find("[", property_at)
        topics, _ = json.JSONDecoder().raw_decode(raw[array_at:])
        if not isinstance(topics, list) or not topics or not all(
            isinstance(topic, str) and topic.strip() for topic in topics
        ):
            raise ValueError("Invalid Atlassian exam topics")
        title = lines[0].split(" |", 1)[0]
        details = [
            line for line in lines
            if line in {"Exam details", "Proctored", "Online proctored", "Online"}
            or re.search(r"\b\d+\s+(?:questions|minutes)\b", line, re.I)
            or "retired in" in line.lower()
            or "new version" in line.lower()
        ]
        return [title, *details, *topics]
    if "Get Veeam Certified Now!" in lines[0] and "Veeam Certified Security Expert" in lines:
        detail = next((i for i, line in enumerate(lines)
                       if line.startswith("The VMCSE certification demonstrates")), None)
        if detail is None:
            raise ValueError("Missing VMCSE certification summary")
        start = lines.index("Veeam Certified Security Expert")
        end = next((i for i in range(detail + 1, len(lines))
                    if lines[i].startswith("Step 2.")), min(len(lines), detail + 10))
        section = lines[start:end]
        if not any("Enterprise Data Security" in line for line in section):
            raise ValueError("Missing VMCSE training prerequisite")
        return section
    if "Elastic Certified Engineer Exam" in lines[0]:
        topics, _ = json.JSONDecoder().raw_decode(page_html.split('"topics":', 1)[-1])
        if not isinstance(topics, str) or "Data Management" not in topics:
            raise ValueError("Missing Elastic exam topics")
        return [lines[0], *normalize_lines(visible_text(topics))]
    if "Jira Administration for Cloud" in lines[0]:
        raw = page_html.replace('\\"', '"')
        topics, _ = json.JSONDecoder().raw_decode(raw.split('"examTopics":', 1)[-1])
        if not isinstance(topics, list) or not topics or not all(isinstance(t, str) and "%" in t for t in topics):
            raise ValueError("Missing Jira topic ranges")
        return [lines[0], *lines[lines.index("Exam details"):lines.index("Open full exam details")], *topics]
    if "SAP Business AI Platform Administrator" in lines[0]:
        data, _ = json.JSONDecoder().raw_decode(page_html.split('"certification":', 1)[-1])
        if data.get("objId") != "C_ADBTP" or not data.get("learningJourneys"):
            raise ValueError("Missing SAP learning journey")
        return [data["objId"], *lines[:lines.index("Roles, products and skills")],
                digest(json.dumps(data["learningJourneys"], sort_keys=True))]
    for start, stop in (
        ("What will you learn?", "Available languages for the ITIL Foundation"),
        ("The certification requires passing five exams:", "Was this article helpful?"),
        ("Exam description", "Prepare for your exam"),
        ("Exam Format", "Practice Tests"),
        ("Exam Structure", "Summary"),
        ("Knowledge Objectives", "Related Courses"),
        ("Exam objectives", "Register for"),
        ("Exam audience", "Refer to these curated resources"),
        ("The VMCE+ certification demonstrates", "VMCA and VMCE certified professionals"),
    ):
        begin = next((i for i, line in enumerate(lines) if line.startswith(start)), None)
        if begin is not None:
            end = next((i for i, line in enumerate(lines) if i > begin and line.startswith(stop)), None)
            if end is None or end - begin < 5:
                raise ValueError(f"Incomplete public scope starting at {start}")
            return [lines[0], *lines[begin:end]]
    raise ValueError("Unsupported public outline")


def provider_objectives(page_html: str) -> str:
    """Flag changes without republishing provider text."""
    return "Public scope SHA256 " + digest("\n".join(provider_outline(page_html))) + "\n"


def provider_status(page_html: str) -> dict:
    scope = provider_outline(page_html)
    return {"skills_versions": [scope[0]], "upcoming_announcements": [
        line for line in scope if any(term in line.lower() for term in (
            "new version", "will retire", "will be retired", "retired in", "last day"
        ))
    ]}


OBJECTIVE_ADAPTERS = checked_implementations({
    "provider-outline": (provider_objectives, provider_status),
    "exam-guide-pdf": (pdf_objectives, pdf_status),
    "microsoft-learn": (extract_skills_section, extract_exam_status),
    "microsoft-office-specialist": (
        extract_microsoft_office_objectives,
        extract_microsoft_office_status,
    ),
    "ibm-certification": (
        extract_ibm_certification_objectives,
        extract_ibm_certification_status,
    ),
    "oracle-learning-path": (
        extract_oracle_learning_path_objectives,
        extract_oracle_learning_path_status,
    ),
    "hashicorp-developer": (extract_hashicorp_objectives, extract_hashicorp_status),
    "databricks-certification": (
        extract_databricks_objectives,
        extract_databricks_status,
    ),
    "aws-exam-guide": (extract_aws_objectives, extract_aws_status),
    "comptia-certification": (extract_comptia_objectives, extract_comptia_status),
    "red-hat-exam": (extract_red_hat_objectives, extract_red_hat_status),
    "linux-foundation-certification": (
        extract_linux_foundation_objectives,
        extract_linux_foundation_status,
    ),
    "google-cloud-certification": (
        extract_google_cloud_objectives,
        extract_google_cloud_status,
    ),
    "cisco-certification": (extract_cisco_objectives, extract_cisco_status),
    "snowflake-certification": (
        extract_snowflake_objectives,
        extract_snowflake_status,
    ),
    "isc2-certification": (extract_isc2_objectives, extract_isc2_status),
    "nvidia-certification": (extract_nvidia_objectives, extract_nvidia_status),
    "salesforce-certification": (
        extract_salesforce_objectives,
        extract_salesforce_status,
    ),
    "mongodb-certification": (
        extract_mongodb_objectives,
        extract_mongodb_status,
    ),
    "servicenow-certification": (
        extract_servicenow_objectives,
        extract_servicenow_status,
    ),
    "palo-alto-networks-certification": (
        extract_palo_alto_networks_objectives,
        extract_palo_alto_networks_status,
    ),
    "fortinet-certification": (
        extract_fortinet_objectives,
        extract_fortinet_status,
    ),
    "splunk-certification": (
        extract_splunk_objectives,
        extract_splunk_status,
    ),
    "isaca-certification": (
        extract_isaca_objectives,
        extract_isaca_status,
    ),
    "python-institute-certification": (
        extract_python_institute_objectives,
        extract_python_institute_status,
    ),
    "cpp-institute-certification": (
        extract_cpp_institute_objectives,
        extract_cpp_institute_status,
    ),
    "js-institute-certification": (
        extract_js_institute_objectives,
        extract_js_institute_status,
    ),
})


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_config(path: Path, vendor_path: Path) -> list[dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    vendor_data = json.loads(vendor_path.read_text(encoding="utf-8"))
    exams = data.get("exams")
    vendors = vendor_data.get("vendors")
    if not isinstance(exams, list) or not exams:
        raise ValueError("Config must contain a non-empty exams array")
    if not isinstance(vendors, list) or not vendors:
        raise ValueError("Vendor config must contain a non-empty vendors array")
    adapters = {
        str(vendor["id"]): str(vendor["objective_adapter"])
        for vendor in vendors
        if isinstance(vendor, dict)
        and vendor.get("id")
        and vendor.get("objective_adapter")
    }
    required = {"code", "vendor_id", "title", "study_guide_url", "guide_path"}
    for exam in exams:
        missing = required.difference(exam)
        if missing:
            raise ValueError(f"Exam entry missing: {', '.join(sorted(missing))}")
        adapter = adapters.get(str(exam["vendor_id"]))
        if adapter not in OBJECTIVE_ADAPTERS:
            raise ValueError(
                f"Exam {exam['code']} has unsupported objective adapter: {adapter}"
            )
        exam["objective_adapter"] = adapter
    return exams


def snapshot_path(snapshot_dir: Path, code: str) -> Path:
    # Early Snowflake objectives used uppercase codes. On Linux a new
    # lowercase path would report a missing baseline on every CI run.
    canonical = snapshot_dir / f"{code.lower()}-official-objectives.txt"
    legacy = snapshot_dir / f"{code.upper()}-official-objectives.txt"
    return legacy if not canonical.exists() and legacy.is_file() else canonical


def status_snapshot_path(snapshot_dir: Path, code: str) -> Path:
    return snapshot_dir / f"{code.lower()}-official-status.json"


def load_monitor_limitations(path: Path) -> dict[str, dict[str, str]]:
    """Index exact, reviewed extraction failures that require manual freshness review."""

    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("limitations"), list):
        raise ValueError(f"Invalid objective-monitor limitation catalog: {path}")
    indexed: dict[str, dict[str, str]] = {}
    for group in data["limitations"]:
        if not isinstance(group, dict):
            raise ValueError(f"Invalid objective-monitor limitation group: {path}")
        expected_error = group.get("expected_error")
        reason = group.get("reason")
        review_route = group.get("review_route")
        codes = group.get("codes")
        if (
            not isinstance(expected_error, str)
            or not expected_error
            or not isinstance(reason, str)
            or not reason
            or not isinstance(review_route, str)
            or not review_route
            or not isinstance(codes, list)
            or not codes
        ):
            raise ValueError(f"Incomplete objective-monitor limitation group: {path}")
        for code in codes:
            if not isinstance(code, str) or not code or code in indexed:
                raise ValueError(f"Invalid or duplicate objective-monitor limitation: {code}")
            indexed[code] = {
                "expected_error": expected_error,
                "reason": reason,
                "review_route": review_route,
            }
    return indexed


def monitor(
    config: Path,
    snapshot_dir: Path,
    write: bool,
    vendor_config: Path = Path("data/vendors.json"),
    exam_codes: set[str] | None = None,
    limitations_config: Path = DEFAULT_LIMITATIONS_CONFIG,
) -> dict[str, object]:
    results: list[dict[str, object]] = []
    limitations = load_monitor_limitations(limitations_config)
    snapshot_dir.mkdir(parents=True, exist_ok=True)
    pdf_last_request = {}
    blocked_pdf_hosts = set()
    for exam in load_config(config, vendor_config):
        # A retired exam's last verified baseline is intentionally frozen. Its
        # former landing page may disappear, so lifecycle/reference links are
        # checked by the source-health workflow instead of this live-objective
        # monitor.
        if exam.get("status") == "retired":
            continue
        code = exam["code"]
        if exam_codes is not None and code not in exam_codes:
            continue
        path = snapshot_path(snapshot_dir, code)
        status_path = status_snapshot_path(snapshot_dir, code)
        result: dict[str, object] = {
            "code": code,
            "title": exam["title"],
            "url": exam["study_guide_url"],
            "guide_path": exam["guide_path"],
            "snapshot_path": str(path),
            "status_snapshot_path": str(status_path),
        }
        try:
            if exam["objective_adapter"] == "exam-guide-pdf":
                url = exam["study_guide_url"]
                host = urlparse(url).hostname
                if host in blocked_pdf_hosts:
                    raise ValueError("PDF host paused after access denial or rate limit")
                if host in pdf_last_request:
                    time.sleep(max(0, pdf_last_request[host] + 6 - time.monotonic()))
                try:
                    page_html = fetch_exam_pdf(url)
                except REQUEST_ERRORS as exc:
                    if getattr(exc, "code", None) in {401, 403, 429}:
                        blocked_pdf_hosts.add(host)
                    raise
                finally:
                    pdf_last_request[host] = time.monotonic()
            elif (
                exam["objective_adapter"] == "oracle-learning-path"
                and urlparse(exam["study_guide_url"]).hostname
                == "mylearn.oracle.com"
            ):
                page_html = fetch_oracle_mylearn_payload(exam["study_guide_url"])
            else:
                page_html = fetch(exam["study_guide_url"])
            if (
                exam["objective_adapter"] == "oracle-learning-path"
                and urlparse(exam["study_guide_url"]).hostname
                != "mylearn.oracle.com"
            ):
                data_file = re.search(
                    r"src=['\"]([^'\"]+/datafiles/lp_[^'\"]+\.js)['\"]",
                    page_html,
                    re.IGNORECASE,
                )
                if data_file is None:
                    raise ValueError("Could not find Oracle learning-path data file")
                page_html += "\n" + fetch(
                    urljoin(exam["study_guide_url"], data_file.group(1))
                )
            extract_objectives, extract_status = OBJECTIVE_ADAPTERS[
                exam["objective_adapter"]
            ]
            current = extract_objectives(page_html)
            current_status = extract_status(page_html)
            current_status_text = (
                json.dumps(current_status, indent=2, ensure_ascii=False, sort_keys=True)
                + "\n"
            )
            previous = path.read_text(encoding="utf-8") if path.exists() else None
            previous_status = (
                status_path.read_text(encoding="utf-8")
                if status_path.exists()
                else None
            )
            result["previous_sha256"] = digest(previous) if previous is not None else None
            result["current_sha256"] = digest(current)
            result["previous_status_sha256"] = (
                digest(previous_status) if previous_status is not None else None
            )
            result["current_status_sha256"] = digest(current_status_text)
            result["official_status"] = current_status
            result["objectives_changed"] = previous != current
            result["status_changed"] = previous_status != current_status_text
            result["changed"] = bool(
                result["objectives_changed"] or result["status_changed"]
            )
            result["status"] = "changed" if result["changed"] else "unchanged"
            if write and result["objectives_changed"]:
                path.write_text(current, encoding="utf-8", newline="\n")
                result["objectives_written"] = True
            if write and result["status_changed"]:
                status_path.write_text(
                    current_status_text, encoding="utf-8", newline="\n"
                )
                result["status_written"] = True
            if write and result["changed"]:
                result["written"] = True
        except (*REQUEST_ERRORS, ValueError) as exc:
            error = f"{type(exc).__name__}: {exc}"
            limitation = limitations.get(code)
            expected_manual_review = bool(
                limitation and error == limitation["expected_error"]
            )
            result["status"] = "manual-review" if expected_manual_review else "error"
            result["changed"] = False
            result["error"] = error
            if expected_manual_review and limitation is not None:
                result["manual_review_reason"] = limitation["reason"]
                result["review_route"] = limitation["review_route"]
        results.append(result)
    return {
        "changed": [item["code"] for item in results if item["status"] == "changed"],
        "errors": [item["code"] for item in results if item["status"] == "error"],
        "manual_review": [
            item["code"] for item in results if item["status"] == "manual-review"
        ],
        "results": results,
    }


def write_github_outputs(report: dict[str, object], path: Path) -> None:
    changed = report["changed"]
    errors = report["errors"]
    manual_review = report["manual_review"]
    with path.open("a", encoding="utf-8") as output:
        output.write(f"changed={'true' if changed else 'false'}\n")
        output.write(f"changed_exams={','.join(changed)}\n")
        output.write(f"errors={'true' if errors else 'false'}\n")
        output.write(f"error_exams={','.join(errors)}\n")
        output.write(f"manual_review={'true' if manual_review else 'false'}\n")
        output.write(f"manual_review_exams={','.join(manual_review)}\n")


def cohort_codes(exams: list[dict[str, object]], cohort: int) -> set[str]:
    """Assign active exams to one of four stable monthly monitor cohorts."""
    if cohort not in range(1, 5):
        raise ValueError("Objective monitor cohort must be between 1 and 4")
    return {
        exam["code"] for exam in exams
        if exam.get("status") != "retired"
        and int.from_bytes(
            hashlib.sha256(f"{exam['vendor_id']}/{exam['code']}".encode()).digest()[:4],
            "big",
        ) % 4 + 1 == cohort
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=Path("config/exams.json"))
    parser.add_argument(
        "--vendor-config", type=Path, default=Path("data/vendors.json")
    )
    parser.add_argument(
        "--snapshot-dir", type=Path, default=Path("data/objective-snapshots")
    )
    parser.add_argument("--report", type=Path, default=Path("objective-report.json"))
    parser.add_argument("--github-output", type=Path)
    parser.add_argument(
        "--limitations-config", type=Path, default=DEFAULT_LIMITATIONS_CONFIG
    )
    parser.add_argument("--write", action="store_true")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument(
        "--exam-code",
        action="append",
        dest="exam_codes",
        help="Limit monitoring to one exam code; repeat for multiple exams.",
    )
    scope.add_argument(
        "--cohort", type=int, choices=range(1, 5),
        help="Check one of four stable monthly exam cohorts.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    configured = load_config(args.config, args.vendor_config)
    active_codes = {exam["code"] for exam in configured if exam.get("status") != "retired"}
    if args.exam_codes:
        selected = set(args.exam_codes)
        unknown = selected - active_codes
        if unknown:
            raise SystemExit("Unknown or retired exam code(s): " + ", ".join(sorted(unknown)))
    elif args.cohort:
        selected = cohort_codes(configured, args.cohort)
    else:
        selected = None
    report = monitor(
        args.config,
        args.snapshot_dir,
        args.write,
        args.vendor_config,
        selected,
        args.limitations_config,
    )
    report["selection"] = {
        "cohort": args.cohort,
        "requested_exam_codes": sorted(args.exam_codes or []),
        "checked_exams": len(report["results"]),
    }
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.github_output:
        write_github_outputs(report, args.github_output)
    print(json.dumps(report, indent=2))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
