"""Build a decision graphic and its accessible, audio-supported guide section."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import textwrap

INK = "#102b45"
BLUE = "#165bbc"
TEAL = "#006e64"
RED = "#ae421f"
MUTED = "#445d72"
LIGHT = "#e9f1fa"


def diagram(case):
    code = case["code"]
    rows = case["rows"]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 920" width="720" height="920" role="img" aria-labelledby="title desc">',
           f'<title id="title">{escape(case["title"])}</title>',
           f'<desc id="desc">{escape(" ".join(case["narration"]))}</desc>',
           '<g font-family="Arial, sans-serif">']

    def box(x, y, w, h, color, r=9):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')

    def word(x, y, value, size=24, color=INK, weight=600, align="start"):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-weight="{weight}" font-size="{size}" fill="{color}">{escape(str(value))}</text>')

    def para(y, value, width, size, color, weight):
        for i, line in enumerate(textwrap.wrap(value, width)):
            word(38, y+i*(size+7), line, size, color, weight)

    box(0, 0, 720, 920, "#f4f8fc", 0)
    box(0, 0, 720, 176, INK, 0)
    box(36, 26, 132, 40, "#87f0cf", 7)
    word(102, 54, code, 23, INK, 700, "middle")
    word(187, 53, case["subtitle"], 21, "white", 400)
    word(36, 135, case["title"], 43, "white", 700)
    word(38, 221, case["label"], 19, MUTED, 700)
    box(26, 242, 668, 268, "white")
    if code in ("GH-300", "AI-103"):
        for j, val in enumerate(rows[0]):
            color = ([TEAL, TEAL, BLUE, MUTED] if code == "GH-300" else [MUTED, MUTED, TEAL, TEAL])[j]
            box(44+160*j, 260, 151, 58, color)
            word(119+160*j, 297, val, 23, "white", 700, "middle")
        for j, (name, rule, result) in enumerate(rows[1:]):
            y = 375+j*83
            word(48, y, name)
            word(255, y, rule, 24, MUTED, 400)
            word(423, y, "→", 28, MUTED)
            word(652, y+2, result, 36, TEAL if j else RED, 700, "end")
    elif code in ("AB-900", "AZ-104"):
        azure = code == "AZ-104"
        headers = ["Time", "Src port", "Match", "Result"] if azure else ["Event", "Resource", "Policy", "Result"]
        xs = [42, 150, 310 if azure else 353, 527]
        for x, name in zip(xs, headers):
            word(x, 284, name, 20, MUTED)
        for j, row in enumerate(rows):
            y = 338+j*(68 if azure else 98)
            box(36, y-34, 648, 55, LIGHT if j != len(rows)-1 else "#ffede4")
            for k, (x, val) in enumerate(zip(xs, row)):
                word(x, y+2, val, 22, (RED if j == len(rows)-1 else TEAL) if k == 3 else INK)
    elif code == "DP-900":
        for j, (name, *values) in enumerate(rows):
            y = 290+j*69
            word(46, y+6, name)
            for k, val in enumerate(values):
                box(205+154*k, y-30, 142, 52, RED if k else TEAL)
                word(276+154*k, y+6, val, 27, "white", 700, "middle")
        word(48, 426, "Order grain", 20, MUTED)
        word(48, 482, "$60 + $40 = $100", 31, TEAL)
        word(375, 426, "After joining lines", 20, MUTED)
        word(375, 482, "3 × $60 + $40 = $220", 28, RED)
    elif code == "AI-500":
        for j, (name, a, b) in enumerate(rows):
            y = 257+j*43
            word(45, y+24, name, 21)
            box(152+a*79, y, (b-a)*79, 32, [BLUE, TEAL, TEAL, BLUE, RED][j], 5)
            word(152+(a+b)*39.5, y+23, f"{b-a:g}", 19, "white", 700, "middle")
        for j in range(7):
            word(152+j*79, 495, f"{j}s", 18, MUTED, 500, "middle")
        svg.append('<path d="M547 248V472" stroke="#63294a" stroke-width="3" stroke-dasharray="6 5"/>')
    elif code == "AB-100":
        for j, (name, values) in enumerate(rows):
            y = 262+j*61
            word(42, y+28, name, 21)
            x = 189
            for v in values:
                color = {4: MUTED, 6: BLUE, 5: TEAL, 2: "#7044ae"}[v]
                box(x, y, v*24-2, 40, color, 4)
                word(x+v*12, y+28, v, 22, "white", 700, "middle")
                x += v*24
            word(675, y+29, f"{sum(values)} s", 24, TEAL if sum(values)<=12 else RED, 700, "end")
        for x, label, color in zip([42,208,329,514], ["Warranty","Parts","Technician","Assembly"], [MUTED, BLUE, TEAL, "#7044ae"]):
            box(x, 463, 15, 15, color, 3)
            word(x+22, 478, label, 19, INK)
    else:
        raise ValueError(f"Supply a diagram for {code}")
    word(38, 550, case["caption"], 23, INK)
    word(38, 616, "TRY IT FIRST", 20, BLUE, 700)
    para(656, case["question"], 46, 25, INK, 600)
    box(0, 754, 720, 166, "#d9f5ee", 0)
    word(38, 798, case["answer"], 31, TEAL, 700)
    para(836, case["reason"], 59, 21, INK, 400)
    return "".join(svg) + "</g></svg>\n"


def stage_case(root, docs, exam, markdown, audio_codes):
    code = exam["code"]
    if not re.fullmatch(r"[A-Z]{2}-[0-9]{3}", code):
        return markdown
    if code in audio_codes:
        entry = f'<p><a href="../../case-lessons/{code.lower()}/">Listen and practice · {code}</a></p>'
        markdown = re.sub(r"(?m)^# .+$", lambda m: m.group() + "\n\n" + entry + "\n", markdown, count=1)
    folder = root / "data/case-lessons"
    source = folder / f"{code}.json"
    if not source.is_file():
        return markdown
    case = json.loads(source.read_text(encoding="utf-8"))
    heading = "## " + case["heading"] + "\n"
    if case["code"] != code or markdown.count(heading) != 1:
        raise ValueError(f"Check the exercise heading for {code}")
    recording = (folder / f"{code}.mp3").read_bytes()
    receipt = case["recording"]
    script = "\n".join(case["narration"]).encode()
    if (sha256(recording).hexdigest() != receipt["mp3_sha256"]
            or sha256(script).hexdigest() != receipt["script_sha256"]
            or sha256(diagram(case).encode()).hexdigest() != receipt["diagram_sha256"]):
        raise ValueError(f"Review the diagram, script and audio again for {code}")
    target = docs / "case-lessons"
    target.mkdir(exist_ok=True)
    (target / f"{code}.mp3").write_bytes(recording)
    (target / f"{code}.svg").write_text(diagram(case), encoding="utf-8")
    url = f"../../case-lessons/{code}"
    title = escape(case["title"])
    transcript = "".join(f"<p>{escape(line)}</p>" for line in case["narration"])
    minutes, seconds = divmod(round(receipt["seconds"]), 60)
    media = f"""
<div id="listen-and-practice">
<p><strong>Quick Practice · {title}</strong> · {minutes}:{seconds:02d}</p>
<p>{NOTICE}</p>
<audio controls preload="none" style="width:100%" aria-label="{code} practice" src="{url}.mp3"></audio>
<p><a href="{url}.mp3" download>Download MP3</a> · <a href="{url}.svg">Full-size infographic</a> · <a href="../../case-lessons/{code.lower()}/">All {code} audio</a></p>
<details><summary>Read the transcript</summary>{transcript}</details>
<a href="{url}.svg"><img src="{url}.svg" loading="lazy" width="720" height="920" style="max-width:100%;height:auto" alt="{title} {escape(case['caption'])} {escape(case['answer'])}"></a>
</div>

"""
    return markdown.replace(heading, heading + media)


NOTICE = ("AI generated these lessons, voices, diagrams and practice questions from public sources. "
          "They teach concepts through original examples. This is not an exam dump. "
          "We exclude recalled and leaked exam questions.")
REVIEW = ("> **Independent AI-assisted resource.** " + NOTICE +
          " These drafts have had AI review. Human review is pending. "
          "Check the official vendor guide for current exam requirements.")


def clock(seconds):
    minutes, remainder = divmod(round(seconds), 60)
    return f"{minutes}:{remainder:02d}"


def episode(root, code, item, approved):
    slug, kind, title, goal = item
    if not re.fullmatch(r"[a-z0-9-]+/part-\d+", slug):
        raise ValueError(f"Invalid recording path for {code}")
    series = slug.split("/")[0]
    directory = f"examples/podcasts/{slug}"
    pack = f"examples/study-packs/{series}"
    manifest = json.loads((root / pack / "manifest.json").read_text(encoding="utf-8"))
    record = json.loads((root / directory / "recording.json").read_text(encoding="utf-8"))
    mp3 = f"{directory}/{record['audio_file']}"
    transcript = f"{directory}/transcript.md"
    study = f"{pack}/study-guide.md"
    if manifest["exam_code"] != code or not {mp3, transcript, study} <= approved:
        raise ValueError(f"Wrong certification or unpublished material for {slug}")
    # HTML audio URLs resolve from the rendered directory. Markdown links
    # resolve from the source index and are rewritten by MkDocs.
    body = [
        f"### {kind} · {title}",
        goal,
        f'<audio controls preload="none" style="width:100%" aria-label="{escape(title)}" src="../../{mp3}"></audio>',
        f"[MP3 · {clock(record['duration_seconds'])}](../../{mp3}) · "
        f"[Transcript and sources](../../{transcript}) · [Visual study guide](../../{study})",
    ]
    chapters = record.get("chapters", [])
    if len(chapters) > 3:
        body.append("**Jump to a topic**\n\n" + "\n".join(
            f"- [{clock(int(ch['start_seconds']))} · {ch['title']}](../../{mp3}#t={int(ch['start_seconds'])})"
            for ch in chapters if ch["title"] not in {"Introduction", "Next steps"}
        ))
    return mp3, body


def write_index(root, docs, exams, public_documents):
    """Publish a directory and one listening page per exam with released media."""
    target = docs / "case-lessons"
    target.mkdir(exist_ok=True)
    order = json.loads((root / "data/listening-order.json").read_text(encoding="utf-8"))
    approved = set(public_documents)
    published = set()
    codes = set()
    directory = ["# Listen and practice",
                 "Choose a certification. Start with the written guide or audio lessons, then use Quick Practice to test one decision.",
                 REVIEW]
    for exam in sorted(exams, key=lambda e: e["code"]):
        code = exam["code"]
        if not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)*", code):
            continue
        source = root / "data/case-lessons" / (code + ".json")
        items = order.get(code, [])
        if not items and not source.is_file():
            continue
        codes.add(code)
        slug = code.lower()
        guide = exam["guide_path"]
        official = exam["study_guide_url"]
        title = f"{code} · {exam['title']}"
        page = [f"# {title}", "[All certifications with audio](../index.md) · "
                f"[Written study guide](../../{guide}) · [Official exam guide]({official})", REVIEW]
        labels = []
        if items:
            labels.extend(item[1] for item in items)
            page.append("## Listen in order")
            for item in items:
                path, section = episode(root, code, item, approved)
                if path in published:
                    raise ValueError(f"Duplicate episode {path}")
                published.add(path)
                page.extend(section)
        else:
            page.append(f"Start with the [written guide](../../{guide}). The audio below covers one example. "
                        "A full audio lesson is not yet available for this certification.")
        if source.is_file():
            labels.append("Quick Practice")
            case = json.loads(source.read_text(encoding="utf-8"))
            duration = clock(case["recording"]["seconds"])
            page.extend([
                "## Quick Practice", f"### {case['title']}", case["subtitle"],
                "Pause when you hear the question. Predict the outcome, then check the explanation.",
                f'<audio controls preload="none" style="width:100%" aria-label="{code} quick practice" src="../{code}.mp3"></audio>',
                f"[MP3 · {duration}](../{code}.mp3) · [Infographic](../{code}.svg) · "
                f"[Exercise and transcript](../../{guide}#listen-and-practice)",
            ])
        summary = " · ".join(dict.fromkeys(labels))
        directory.append(f"**[{title}]({slug}/index.md)**  \n{summary} · [Official guide]({official})")
        (target / slug).mkdir(exist_ok=True)
        (target / slug / "index.md").write_text("\n\n".join(page) + "\n", encoding="utf-8")
    expected = {p for p in approved if p.startswith("examples/podcasts/") and p.endswith(".mp3")}
    if published != expected or set(order) - codes:
        raise ValueError(f"Check listening order for missing recordings or exams: {expected - published}, {set(order) - codes}")
    (target / "index.md").write_text("\n\n".join(directory) + "\n", encoding="utf-8")
    return codes
