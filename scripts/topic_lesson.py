"""Make a narrated lesson and visual recap from an existing chaptered study pack."""
import argparse
import base64
from hashlib import sha256
from html import escape
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from check_study_production import check_recorded_series
from study_material import ROOT, SLUG, NOTICE, exam_context, read_json, validate_content


def verify(plan, unit, recording, duration):
    digest = sha256(json.dumps(unit, sort_keys=True).encode()).hexdigest()
    if digest != plan["unit_sha256"] or plan["audio_sha256"] != recording["mp3_sha256"]:
        raise ValueError(f"Review the lesson, visuals and cues against unit {digest} and audio {recording['mp3_sha256']}")
    times = plan["cue_seconds"]
    scenes = plan["scenes"]
    if (not times or times[0] != 0 or len(times) != len(scenes)
            or any(not math.isfinite(t) for t in times)
            or any(a >= b for a, b in zip(times, times[1:] + [duration]))):
        raise ValueError("Use increasing chapter-relative cues from zero, one per scene")
    if len(plan["poster_scenes"]) != 3 or any(not 0 <= i < len(scenes) for i in reversed(plan["poster_scenes"])):
        raise ValueError("Choose three valid recap scenes")
    for scene in scenes:
        if (len(scene) != 5 or any(not isinstance(pair, list) or len(pair) != 2 for pair in scene[2:])
                or not all(isinstance(t, str) and t.strip() for t in [*scene[:2], *sum(scene[2:], [])])):
            raise ValueError("Each scene needs a heading, takeaway and three label/explanation pairs")


def load(plan):
    slug = plan["series"]
    if not SLUG.fullmatch(slug):
        raise ValueError("Invalid series slug")
    check_recorded_series(slug)
    content = read_json(ROOT / "data/study-content" / (slug + ".json"))
    ctx = exam_context(content["exam_code"])
    validate_content(content, ctx)
    unit, = [u for u in content["units"] if u["id"] == plan["unit"]]
    folder = ROOT / "examples/podcasts" / slug
    series = read_json(folder / "series.json")
    if series["format"] != "audio-study-guide":
        raise ValueError("A chaptered audio study guide is required")
    episode, = [e for e in series["episodes"] if unit["id"] in e["unit_ids"]]
    part = folder / episode["path"]
    rec = read_json(part / "recording.json")
    sections = read_json(part / "script.json")["sections"]
    index, = [i for i, s in enumerate(sections) if s["unit_id"] == unit["id"]]
    starts = [ch["start_seconds"] for ch in rec["chapters"]] + [rec["duration_seconds"]]
    start = starts[index]
    duration = starts[index + 1] - start
    verify(plan, unit, rec, duration)
    return ctx, unit, part / rec["audio_file"], start, duration, sections[index]["turns"]


def cards(scene):
    return '<div class="grid">' + ''.join(
        f'<article><strong>{escape(title)}</strong>{escape(body)}</article>'
        for title, body in scene[2:]) + '</div>'


def build(plan, output, browser_path=None):
    from playwright.sync_api import sync_playwright
    ctx, unit, audio, start, duration, turns = load(plan)
    picture = ""
    if plan.get("illustration"):
        if not SLUG.fullmatch(plan["illustration"]):
            raise ValueError("Invalid illustration slug")
        png = (ROOT / "data/lessons" / (plan["illustration"] + ".png")).read_bytes()
        picture = f'<img alt="{escape(plan["alt"])}" src="data:image/png;base64,{base64.b64encode(png).decode()}">'
    template = (ROOT / 'templates/topic-lesson.html').read_text(encoding='utf-8')
    code = escape(ctx['exam']['code'])
    title = escape(plan['question'])
    template = template.replace('@TITLE@', title)
    scenes = plan['scenes']
    cues = plan['cue_seconds'] + [duration]
    with TemporaryDirectory() as folder, sync_playwright() as pw:
        tmp = Path(folder)
        browser = pw.chromium.launch(executable_path=browser_path)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        frames = []
        for i, scene in enumerate(scenes):
            progress = ''.join('<i class="on"></i>' if j <= i else '<i></i>' for j in range(len(scenes)))
            body = f"""<div class="scene"><div><div class="label">{code} &nbsp; / &nbsp; {escape(unit['title'])}</div>
            <h1>{escape(scene[0])}</h1><p>{escape(scene[1])}</p></div>{cards(scene)}
            <footer>Independent draft · Synthetic voices · Review pending<div>{progress}</div></footer></div>"""
            if picture and i == len(scenes) - 1:
                body = body.replace('class="scene"', 'class="scene final"').replace(
                    '<div class="grid">', picture + '<div class="grid">')
            page.set_content(template.replace('@BODY@', body))
            page.evaluate("Promise.all([...document.images].map(i => i.decode()))")
            if page.evaluate("document.body.scrollWidth>1280 || document.body.scrollHeight>720"):
                raise ValueError(f"Shorten scene {i+1} to fit the slide")
            page.screenshot(path=tmp / f"{i}.png")
            frames.append(f"file '{i}.png'\nduration {cues[i+1]-cues[i]:.4f}\n")
        browser.close()
        (tmp / "frames.txt").write_text(''.join(frames) + f"file '{len(scenes)-1}.png'\n")
        subprocess.run(["ffmpeg","-loglevel","error","-f","concat","-i","frames.txt",
                        "-ss",str(start),"-t",str(duration),"-i",str(audio),"-t",str(duration),
                        "-map","0:v:0","-map","1:a:0","-map_metadata","-1","-map_chapters","-1",
                        "-vf","fps=5","-c:v","libx264","-threads","3","-pix_fmt","yuv420p",
                        "-c:a","aac","-movflags","+faststart","lesson.mp4"], cwd=tmp,check=True)
        video = (tmp / "lesson.mp4").read_bytes()
    poster = ''.join(f'<h3>{escape(scenes[i][0])}</h3>{cards(scenes[i])}' for i in reversed(plan["poster_scenes"]))
    points = ''.join(f'<li>{escape(t)}</li>' for t in unit["key_points"])
    transcript = ''.join(f'<p><b>{escape(t["speaker"].title())}</b> {escape(t["text"])}</p>' for t in turns)
    sources = [ctx["sources"][key] for key in unit["source_ids"]]
    links = ''.join(f'<li><a href="{escape(s["url"])}">{escape(s["title"])}</a></li>' for s in sources)
    body = f"""<main><div class="label">{code} / {escape(unit['title'])}</div><h1>{title}</h1>
    <p>{escape(unit['summary'])}</p><small>{escape(NOTICE)}</small>
    <section><h3>Read the decision rules</h3><ol>{points}</ol></section>
    <h2 class="watch">Watch the worked example</h2>
    <video controls playsinline preload="metadata" src="data:video/mp4;base64,{base64.b64encode(video).decode()}"></video>
    <details><summary>Read the transcript · Synthetic voices</summary>{transcript}</details>
    <h2>Try it yourself</h2><p>{escape(unit['scenario']['question'])}</p>
    <details><summary>Check your reasoning</summary>{escape(unit['scenario']['answer'])}</details>
    <div class="poster"><div class="label">{code} / Visual review</div><h2 style="margin:0">{title}</h2>{picture}{poster}</div>
    <h2>Check the sources</h2><ul>{links}</ul></main>"""
    output.mkdir(parents=True, exist_ok=False)
    (output / 'lesson.mp4').write_bytes(video)
    (output / 'lesson.html').write_text(template.replace('@BODY@', body), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('--output', type=Path, help='New directory. Omit for a validation-only run.')
    parser.add_argument('--browser', help='Optional Chromium executable')
    args = parser.parse_args()
    plan = read_json(args.plan)
    if args.output:
        build(plan, args.output, args.browser)
    else:
        load(plan)
