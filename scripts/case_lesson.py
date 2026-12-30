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


def stage_case(root, docs, exam, markdown):
    code = exam["code"]
    if not re.fullmatch(r"[A-Z]{2}-[0-9]{3}", code):
        return markdown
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
<p><strong>{title}</strong> · {minutes}:{seconds:02d} · AI narration</p>
<audio controls preload="none" style="width:100%" aria-label="{code} practice" src="{url}.mp3"></audio>
<p><a href="{url}.mp3" download>Download MP3</a> · <a href="{url}.svg">Full-size infographic</a> · <a href="../../case-lessons/">All audio exercises</a></p>
<details><summary>Read the transcript</summary>{transcript}</details>
<a href="{url}.svg"><img src="{url}.svg" loading="lazy" width="720" height="920" style="max-width:100%;height:auto" alt="{title} {escape(case['caption'])} {escape(case['answer'])}"></a>
</div>

"""
    entry = f'<p><a href="#listen-and-practice">Listen and practice · {title}</a></p>\n\n'
    rendered = markdown.replace(heading, heading + media)
    return re.sub(r"(?m)^# .+$", lambda m: m.group() + "\n\n" + entry, rendered, count=1)


def write_index(root, docs, exams):
    sections = ["# Listen and practice",
                "> **Independent AI-assisted resource.** These drafts have had AI review. Human review is pending. The linked official vendor guides are authoritative for exam scope.",
                "Try one scenario at a time. Pause to predict the outcome, then open the diagram to check your reasoning. Each guide includes a transcript, a worked example and sources. All examples use fictional data and AI narration."]
    for exam in sorted(exams, key=lambda e: e["code"]):
        code = exam["code"]
        if not re.fullmatch(r"[A-Z]{2}-[0-9]{3}", code):
            continue
        source = root / "data/case-lessons" / (code + ".json")
        if not source.is_file():
            continue
        case = json.loads(source.read_text(encoding="utf-8"))
        minutes, seconds = divmod(round(case["recording"]["seconds"]), 60)
        sections.extend([
            f"## {code} · {case['title']}",
            case["subtitle"],
            f'<audio controls preload="none" style="width:100%" aria-label="{code} audio" src="{code}.mp3"></audio>',
            f"[MP3 · {minutes}:{seconds:02d}]({code}.mp3) · [Infographic]({code}.svg) · [Exercise and transcript](../{exam['guide_path']}#listen-and-practice) · [Official guide]({exam['study_guide_url']})",
        ])
    target = docs / "case-lessons"
    target.mkdir(exist_ok=True)
    (target / "index.md").write_text("\n\n".join(sections) + "\n", encoding="utf-8")
