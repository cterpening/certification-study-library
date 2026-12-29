"""Build a portable, filterable inventory from the same reading estimates as the site."""
from collections import Counter
from datetime import date
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote

from prepare_site import ROOT, REVIEW_LABELS, active_reading_estimate, find_first_lab

FLOOR = "15 min–30 min"


def body_words(text):
    """Approximate visible text outside front matter, references and learning lists."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    parts = re.split(r"(?m)(?=^## )", text)
    text = "\n".join(p for p in parts if not re.match(
        r"## (Places to learn|.*references|.*sources\b|further reading|bibliography)", p, re.I))
    text = re.sub(r"<!--.*?-->|<[^>\n]+>|\]\([^)]+\)|https?://\S+", " ", text, flags=re.S)
    return len(re.findall(r"\b[\w'-]+\b", text))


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
    rows = []
    published = set()
    for exam in read("config/exams.json")["exams"]:
        published.add((exam["vendor_id"], exam["code"]))
        code = exam["code"]
        md = (root / exam["guide_path"]).read_text(encoding="utf-8")
        estimate = active_reading_estimate(md)
        words = body_words(md)
        figures = visuals[code] + len(list((root / "guides/diagrams" / code.lower()).glob("*.svg")))
        rows.append(dict(code=code, vendor=vendors[exam["vendor_id"]], title=exam["title"],
                         status=exam["status"], review=REVIEW_LABELS[exam["review_status"]],
                         checked=exam.get("blueprint_last_checked") or "Unknown",
                         reading=estimate, words=words, lab="Yes" if find_first_lab(md) else "—",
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
