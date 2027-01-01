"""Build a portable, filterable inventory from the same reading estimates as the site."""
from collections import Counter, defaultdict
from datetime import date
import json
from html import escape
from pathlib import Path
import re
import sys
from urllib.parse import quote

from prepare_site import ROOT, REVIEW_LABELS, active_reading_estimate

FLOOR = "15 min–30 min"


def body_words(text):
    """Approximate visible text outside front matter, references and learning lists."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    parts = re.split(r"(?m)(?=^## )", text)
    text = "\n".join(p for p in parts if not re.match(
        r"## (Places to learn|.*references|.*sources\b|further reading|bibliography)", p, re.I))
    text = re.sub(r"<!--.*?-->|<[^>\n]+>|\]\([^)]+\)|https?://\S+", " ", text, flags=re.S)
    return len(re.findall(r"\b[\w'-]+\b", text))


def signals(md):
    """Inventory visible headings, never infer objective mastery from length."""
    titles = re.findall(r"^#{2,5} (.+)$", md, re.M)
    patterns = {
        "Map": r"objectives?|skills measured|domains? map",
        "Terms": r"key terms|glossary|vocabulary",
        "Example": r"scenarios?|worked examples?|case stud(?:y|ies)|walkthroughs?",
        "Practice": r"practice|knowledge checks?|self[- ]checks?|drills?|quizzes|quiz",
        "Lab": r"labs?|exercises?|hands[- ]on",
        "Review": r"readiness|checklists?|answers?|reasoning",
    }
    return [label for label, pattern in patterns.items()
            if any(re.search(r"\b(?:" + pattern + r")\b", title, re.I) for title in titles)]


def next_step(status, review, flags, reading, public, scheduled):
    if status in ("retired", "legacy"):
        return "Check replacement"
    if status in ("availability-unverified", "announced"):
        return "Confirm availability"
    if review == "No guide":
        return "Find published objectives"
    if scheduled or status == "changing":
        return "Compare exam versions"
    if not public:
        return "Check public evidence"
    if reading == FLOOR:
        return "Check depth against objectives"
    if "Example" not in flags:
        return "Find a worked example"
    if "Practice" not in flags:
        return "Check for practice and feedback"
    if "Lab" not in flags:
        return "Try a practical exercise"
    return "Test recall with a scenario"


def inventory(root=ROOT):
    def read(path):
        return json.loads((root / path).read_text(encoding="utf-8"))

    vendors = {v["id"]: v["name"] for v in read("data/vendors.json")["vendors"]}
    audio, visuals = Counter(), Counter()
    for path in (root / "examples/podcasts").glob("*/part*/recording.json"):
        record = read(path)
        if (path.parent / record["audio_file"]).is_file():
            audio[read(path.with_name("script.json"))["exam_code"]] += record["duration_seconds"]
    for path in (root / "examples/study-packs").glob("*/units.json"):
        visuals[read(path)["exam_code"]] += len(list((path.parent / "visuals").glob("*.svg")))
    access = defaultdict(Counter)
    for source in read("data/sources.json")["sources"]:
        for code in set(source["supported_exams"]):
            access[code][source["access_model"]] += 1
    reviews = {}
    for record in read("data/deep-reviews.json")["reviews"]:
        code = record["exam_code"]
        if code not in reviews or record["reviewed_on"] > reviews[code]["reviewed_on"]:
            reviews[code] = record
    rows = []
    published = set()
    for exam in read("config/exams.json")["exams"]:
        published.add((exam["vendor_id"], exam["code"]))
        code = exam["code"]
        md = (root / exam["guide_path"]).read_text(encoding="utf-8")
        estimate = active_reading_estimate(md)
        words = body_words(md)
        figures = visuals[code] + len(list((root / "guides/diagrams" / code.lower()).glob("*.svg")))
        flags = signals(md)
        rows.append(dict(flags=flags, scheduled=exam.get("upcoming_change_status") == "scheduled",
                         code=code, vendor=vendors[exam["vendor_id"]], title=exam["title"],
                         status=exam["status"], review=REVIEW_LABELS[exam["review_status"]],
                         checked=exam.get("blueprint_last_checked") or "Unknown",
                         reading=estimate, words=words, lab="Yes" if "Lab" in flags else "—",
                         figures=figures, audio=round(audio[code] / 60, 1),
                         url="https://cterpening.github.io/certification-study-library/" +
                         quote(exam["guide_path"].removesuffix(".md")) + "/"))
    for item in read("config/certification-seeds.json")["certifications"]:
        vendor, code = item["vendor_id"], item["exam_code"]
        if (vendor, code) in published:
            continue
        rows.append(dict(code=code, vendor=vendors.get(vendor, vendor.title()), title=item["title"],
                         status=item["status"], review="No guide", checked="—", reading="—",
                         words=0, lab="—", figures=0, audio=0, url=item["official_url"]))
    for row in rows:
        code = row["code"]
        counts = access[code]
        flags = row.pop("flags", [])
        latest = reviews.get(code, {})
        row.update(public=counts["public"], account=counts["free-account"],
                   paid=counts["paid"], partner=counts["partner-restricted"],
                   sections=", ".join(flags) or "—",
                   deep=latest.get("reviewed_on", "—"),
                   objectives=latest.get("objective_count", "—"),
                   action=next_step(row["status"], row["review"], flags, row["reading"],
                                    counts["public"], row.pop("scheduled", False)))
    return sorted(rows, key=lambda r: (r["status"] != "active", r["reading"] != FLOOR, r["words"], r["code"]))



DEPTH_STATES = {
    "pending": "Pending",
    "expanded": "Expanded",
    "concise": "Assessed — concise scope",
    "limited": "Source/identity limitation",
    "retirement": "Retirement / closure",
}


def depth_progress(root=ROOT):
    """Track a fixed editorial queue separately from reading time and review gates."""
    ledger_path = root / "data/short-guide-depth-progress.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    exams = {(e["vendor_id"], e["code"]): e["guide_path"]
             for e in json.loads((root / "config/exams.json").read_text())["exams"]}
    vendors = {v["id"]: v["name"] for v in json.loads(
        (root / "data/vendors.json").read_text())["vendors"]}
    for field in ("initial_guides_updated", "initial_original_questions_authored"):
        if type(ledger[field]) is not int or ledger[field] < 0:
            raise ValueError(f"Invalid depth progress total: {field}")
    date.fromisoformat(ledger["baseline_date"])
    date.fromisoformat(ledger["updated_on"])
    if not re.fullmatch(r"[0-9a-f]{40}", ledger["baseline_commit"]):
        raise ValueError("Invalid depth progress baseline")
    counts = Counter()
    total_questions = 0
    rows = []
    seen = set()
    for entry in ledger["entries"]:
        key = entry["vendor_id"], entry["code"]
        state = entry["disposition"]
        questions = entry["questions_authored"]
        if (key in seen or state not in DEPTH_STATES or type(questions) is not int or questions < 0
                or (state != "expanded" and questions)
                or (state != "pending" and not entry["note"].strip())):
            raise ValueError(f"Invalid depth progress entry: {key}")
        seen.add(key)
        counts[state] += 1
        total_questions += questions
        # Resolve a current path if still listed; a removed/rekeyed credential retains
        # a link to the immutable baseline instead of breaking the portable tracker.
        current = exams.get(key)
        href = ("https://cterpening.github.io/certification-study-library/" +
                quote(current.removesuffix(".md")) + "/" if current else
                "https://github.com/cterpening/certification-study-library/blob/" +
                quote(ledger["baseline_commit"], safe="") + "/" + quote(entry["guide_path"]))
        cells = [f'<a href="{escape(href, quote=True)}">{escape(entry["code"])}</a>',
                 escape(vendors.get(key[0], key[0])), escape(DEPTH_STATES[state]), str(questions),
                 escape(entry["note"]) or "—"]
        rows.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
    total = len(seen)
    assessed = total - counts["pending"]
    return (
        '<section class="depth-progress" aria-label="Short-guide depth refresh">'
        '<div><h2>Short-guide depth refresh</h2>'
        f'<p><strong>{assessed} of {total} candidates assessed</strong> · '
        f'{counts["expanded"]} expanded · {counts["concise"]} concise · '
        f'{counts["limited"]} source-limited · {counts["retirement"]} retirement/closure · {counts["pending"]} pending · '
        f'{total_questions} original checks authored in this continuation.</p>'
        f'<p>Baseline: {escape(ledger["baseline_date"])}. Updated: {escape(ledger["updated_on"])}. '
        f'Before this queue, {ledger["initial_guides_updated"]} guides were updated and '
        f'{ledger["initial_original_questions_authored"]} original questions authored (including replacements). '
        'The fixed queue flagged active/beta, non-retiring guides with fewer than 900 whitespace-separated words before Key terms and neither the exact level-three Knowledge checks nor level-two Scenario checks and exam distinctions heading. Other practice formats may already exist. '
        'It is not a completeness score, and the reading estimate may remain at its minimum. '
        'A source-limited or expanded item does not imply a passed formal review or executed lab.</p>'
        '<details><summary>See candidate-by-candidate progress</summary>'
        '<aside><table aria-label="Depth refresh candidate progress"><thead><tr>'
        '<th scope="col">Exam</th><th scope="col">Vendor</th><th scope="col">Disposition</th>'
        '<th scope="col">Original checks</th><th scope="col">Notes</th></tr></thead><tbody>'
        + "".join(rows) + '</tbody></table></aside></details></div></section>'
    )


def build(path, root=ROOT):
    rows = inventory(root)
    template = (root / "templates/guide-inventory.html").read_text(encoding="utf-8")
    page = (template.replace("@DATE@", date.today().isoformat()).replace("@FLOOR@", FLOOR)
            .replace("@DEPTH_PROGRESS@", depth_progress(root)))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page.replace("@DATA@", json.dumps(rows).replace("<", r"\u003c")), encoding="utf-8")
    print(len(rows), "entries,", sum(r["reading"] == FLOOR for r in rows), "in the minimum band")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / ".learning-output/guide-inventory.html")
