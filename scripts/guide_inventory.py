"""Build a portable, filterable inventory from the same reading estimates as the site."""
from collections import Counter, defaultdict
from datetime import date
import json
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


def build(path, root=ROOT):
    rows = inventory(root)
    template = (root / "templates/guide-inventory.html").read_text(encoding="utf-8")
    page = template.replace("@DATE@", date.today().isoformat()).replace("@FLOOR@", FLOOR)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page.replace("@DATA@", json.dumps(rows).replace("<", r"\u003c")), encoding="utf-8")
    print(len(rows), "entries,", sum(r["reading"] == FLOOR for r in rows), "in the minimum band")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / ".learning-output/guide-inventory.html")
