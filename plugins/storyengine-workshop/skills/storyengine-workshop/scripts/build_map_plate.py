#!/usr/bin/env python3
"""Build a 16:9 (1920 x 1080) HTML plate around one named map, with geometry locked in code.

Usage:
  python3 build_map_plate.py plate.json --out plate.html
  python3 build_map_plate.py plate.json --out plate.html --measure   # layout fit check (needs Chrome)
  python3 render_plate.py plate.html --out plate.png                 # rasterize
  python3 check_plate.py plate.png                                   # size and edge clipping

The map itself comes from render_map_table.render_fragment(..., "presentation"), so the
canonical coordinates, the fixed Culture Map colors, the archetype drawing order and
every empty cell's status come from the same code as the chat table. This script only
adds the plate frame: a title of at most 10 words, an optional subtitle, the map's key
directly above the map, up to four short reading notes beside it, and a source line.

plate.json is a render_map_table content file with one extra object:

{
  "map": "culture",
  "show_archetypes": true,
  "storyengine_material": false,
  "key": "Key: Student: from your notes · ◐ placed by this session, an inference",
  "cells": {...},
  "status": {...},
  "plate": {
    "title": "Who governs the repair service?",
    "subtitle": "Culture Map, template page 7 (synthetic test material)",
    "notes": [{"head": "Across the X axis", "body": "..."}],
    "source": "Synthetic notes supplied for testing. Not real-world evidence."
  }
}

Copy limits keep the plate readable at presentation size: title 10 words or fewer,
at most four notes, and at most 120 words across the notes. The script refuses a
plate over those limits rather than shrinking the type.

--measure loads the page in headless Chrome or Chromium and reports whether the map
column or the notes column runs into the source line or past the 1080 px canvas.
Without Chrome it says the measure was not run. Passing it, and passing
check_plate.py, is necessary but not sufficient: open the PNG and look at it.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_map import check_axes  # noqa: E402
from render_map_table import FONT, GROUND, INK, MUTED, esc, esc_item, load, render_fragment  # noqa: E402

W, H = 1920, 1080
MAX_TITLE_WORDS = 10
MAX_NOTES = 4
MAX_NOTE_WORDS = 120

CHROMES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome")


def words(s: str) -> int:
    return len(re.findall(r"\S+", str(s)))


def validate(spec: dict) -> dict:
    plate = spec.get("plate") or {}
    title = str(plate.get("title", "")).strip()
    if not title:
        raise SystemExit('plate.title is required')
    if words(title) > MAX_TITLE_WORDS:
        raise SystemExit(f"plate.title has {words(title)} words; keep it to {MAX_TITLE_WORDS} or fewer")
    notes = plate.get("notes") or []
    if len(notes) > MAX_NOTES:
        raise SystemExit(f"{len(notes)} notes; a plate holds at most {MAX_NOTES}")
    total = sum(words(n.get("head", "")) + words(n.get("body", "")) for n in notes)
    if total > MAX_NOTE_WORDS:
        raise SystemExit(f"notes run to {total} words; keep them to {MAX_NOTE_WORDS} or fewer "
                         "(cut copy rather than shrinking type)")
    return plate


MEASURE_JS = """
<script>
window.addEventListener('load', function () {
  var foot = document.getElementById('plate-foot').getBoundingClientRect().top;
  var cols = document.querySelectorAll('.plate-col');
  var worst = 0;
  for (var i = 0; i < cols.length; i++) {
    var b = cols[i].getBoundingClientRect().bottom;
    if (b > worst) { worst = b; }
  }
  var page = document.documentElement.scrollHeight;
  document.title = 'FIT ' + (worst <= foot - 12 && page <= %d ? 'PASS' : 'FAIL') +
    ' content_bottom=' + Math.round(worst) + ' footer_top=' + Math.round(foot) +
    ' page_height=' + page;
});
</script>
""" % H


def build(spec: dict, measure: bool = False) -> str:
    check_axes(spec)
    load(spec)  # validates cell keys, statuses and provenance before any layout
    plate = validate(spec)
    fragment = render_fragment(spec, "presentation")

    sub = (f'<div style="font:24px/1.3 {FONT};color:{MUTED};margin-top:8px;">{esc(plate["subtitle"])}</div>'
           if plate.get("subtitle") else "")
    notes_html = []
    for n in plate.get("notes") or []:
        notes_html.append(
            f'<div style="margin:0 0 26px 0;">'
            f'<div style="font:700 24px/1.25 {FONT};color:{INK};margin-bottom:6px;">{esc(n.get("head", ""))}</div>'
            f'<div style="font:21px/1.4 {FONT};color:{INK};">{esc_item(n.get("body", ""))}</div></div>'
        )
    source = (f'<div id="plate-foot" style="position:absolute;left:80px;right:80px;bottom:40px;'
              f'border-top:1px solid {MUTED};padding-top:12px;font:18px/1.35 {FONT};color:{MUTED};">'
              f'{esc(plate.get("source", ""))}</div>')
    title = esc(plate["title"])
    return (
        "<!DOCTYPE html>\n<html><head><meta charset=\"utf-8\">"
        f"<title>{title}</title>\n"
        f"<style>html, body {{ margin:0; padding:0; width:{W}px; height:{H}px; overflow:hidden; "
        f"background:{GROUND}; }}</style>\n"
        f"{MEASURE_JS if measure else ''}</head>\n"
        f'<body><div style="position:relative;width:{W}px;height:{H}px;">\n'
        f'<div style="position:absolute;left:80px;right:80px;top:52px;">\n'
        f'<div style="font:700 54px/1.1 {FONT};color:{INK};letter-spacing:-0.5px;">{title}</div>{sub}\n'
        f'<div style="height:3px;background:{INK};margin:20px 0 22px;"></div>\n'
        f'<table style="width:100%;border-collapse:collapse;table-layout:fixed;"><tr>'
        f'<td class="plate-col" style="width:1150px;vertical-align:top;padding:0;">{fragment}</td>'
        f'<td style="width:80px;"></td>'
        f'<td class="plate-col" style="vertical-align:top;padding:46px 0 0 0;">{"".join(notes_html)}</td>'
        f"</tr></table>\n</div>\n{source}\n</div></body></html>\n"
    )


def find_chrome() -> str | None:
    for name in CHROMES:
        path = shutil.which(name)
        if path:
            return path
    return None


def measure(html_text: str) -> str:
    chrome = find_chrome()
    if chrome is None:
        return "FIT NOT RUN (no Chrome or Chromium for the layout measure)"
    with tempfile.TemporaryDirectory() as tmp:
        page = pathlib.Path(tmp) / "plate.html"
        page.write_text(html_text, encoding="utf-8")
        proc = subprocess.run(
            [chrome, "--headless=new", "--no-sandbox", "--disable-gpu", f"--window-size={W},{H}",
             "--virtual-time-budget=3000", "--dump-dom", page.resolve().as_uri()],
            capture_output=True, text=True, timeout=120)
    m = re.search(r"<title>(FIT [^<]*)</title>", proc.stdout)
    return m.group(1) if m else "FIT NOT RUN (Chrome did not report a measurement)"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", help="plate JSON (a render_map_table content file with a 'plate' object)")
    ap.add_argument("--out", required=True, help="destination .html")
    ap.add_argument("--measure", action="store_true", help="run the Chrome layout fit check")
    args = ap.parse_args()

    spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
    html_text = build(spec)
    pathlib.Path(args.out).write_text(html_text, encoding="utf-8")
    print(f"{args.out} written (1920 x 1080 HTML plate).")
    if args.measure:
        result = measure(build(spec, measure=True))
        print(result)
        if "FAIL" in result:
            sys.exit(1)


if __name__ == "__main__":
    main()
