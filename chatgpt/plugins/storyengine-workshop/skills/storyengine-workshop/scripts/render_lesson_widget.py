#!/usr/bin/env python3
"""Render a lesson's summary card and its map as ONE inline visual for the chat.

Usage:
  python3 render_lesson_widget.py lesson.json

lesson.json:
  {
    "card": {
      "question": "is the manosphere dead, in the context of ...",
      "step": 2,                        # current step: 0 Signal, 1 Structure, 2 Evidence, 3 Meaning, 4 Next run
      "see": "...", "see_note": "...",
      "result": "Split",               # Preserved, Sharpened, Split, Localized, Challenged, Unchanged
      "revealed": "...", "revealed_note": "...",
      "test_1": "...", "test_2": "...",
      "se_did": "...", "claude_did": "...", "you_decide": "..."
    },
    "map": { ... the same content as render_map_table.py takes ... },  # optional
    "record": { ... see render_record.py ... },                       # optional: the research record
    "options": { ... see render_options.py ... }                       # optional: the option cards
  }

The card follows the fixed template in references/visual-templates.md; the map comes
from render_map_table.render_widget, so geometry, fills and statuses stay locked in code.
One widget instead of two saves a tool call and the extra message that kept them in order.
Pass the output to the Visualizer unchanged.
"""

from __future__ import annotations

import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_map_table as maps  # noqa: E402
import render_options  # noqa: E402
import render_record  # noqa: E402

STEPS = [("Signal", "you"), ("Structure", "StoryEngine"), ("Evidence", "Claude and you"),
         ("Meaning", "you, with Claude"), ("Next run", "")]
RESULTS = {"Preserved", "Sharpened", "Split", "Localized", "Challenged", "Unchanged"}
SLOTS = ("question", "see", "see_note", "result", "revealed", "revealed_note",
         "test_1", "test_2", "se_did", "claude_did", "you_decide")

CARD_CSS = (
    ".p{display:flex;flex-wrap:wrap;gap:4px 8px;font-size:13px;color:var(--text-secondary);margin:0 0 12px}"
    ".p b{font-weight:500;color:var(--text-primary)}.p .now,.p .now b{color:#D85A30}"
    ".g{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}"
    ".c{background:var(--bg-neutral);border-radius:12px;padding:14px 16px}.c.f{border:1px solid #D85A30}"
    ".k{font-size:12px;color:var(--text-secondary);margin:0 0 6px}.c.f .k{color:#D85A30}"
    ".t{font-size:16px;line-height:1.45;margin:0 0 6px;color:var(--text-primary)}"
    ".d{font-size:13px;line-height:1.5;margin:0;color:var(--text-secondary)}"
    ".r{border-top:3px solid;padding-top:8px;font-size:13px;line-height:1.5;color:var(--text-secondary)}"
    ".r b{display:block;font-weight:500;color:var(--text-primary)}"
)


def esc(s) -> str:
    return html.escape(str(s or ""), quote=True)


def strip(step: int) -> str:
    parts = []
    for i, (name, who) in enumerate(STEPS):
        who_txt = f" {esc(who)}" if who else ""
        if i < step:
            parts.append(f"<span><b>{name}</b>{who_txt} ✓</span>")
        elif i == step:
            parts.append(f'<span class="now">▸ <b>{name}</b>{who_txt}</span>')
        else:
            parts.append(f"<span><b>{name}</b>{who_txt}</span>")
    return "<span>→</span>".join(parts)


def render_card(card: dict) -> str:
    missing = [k for k in SLOTS if not str(card.get(k, "")).strip()]
    if missing:
        raise SystemExit(f"card is missing: {', '.join(missing)}")
    if card["result"] not in RESULTS:
        raise SystemExit(f"result must be one of: {', '.join(sorted(RESULTS))}")
    if "?" in card["you_decide"]:
        raise SystemExit("you_decide states the decision; the only question goes in Your turn")
    step = int(card.get("step", 2))
    if not 0 <= step <= 4:
        raise SystemExit("step must be 0 to 4")
    c = {k: esc(card[k]) for k in SLOTS}
    return "\n".join([
        f'<h2 class="sr-only">Where this analysis stands: {c["question"]}</h2>',
        f"<style>{CARD_CSS}</style>",
        f'<div class="p">{strip(step)}</div>',
        '<div class="g">',
        f'<div class="c"><p class="k">What everyone sees</p><p class="t">{c["see"]}</p><p class="d">{c["see_note"]}</p></div>',
        f'<div class="c f"><p class="k">What the structure revealed</p><p class="t">{c["result"]}: {c["revealed"]}</p><p class="d">{c["revealed_note"]}</p></div>',
        f'<div class="c"><p class="k">What to test next</p><p class="t" style="font-size:15px">{c["test_1"]}</p><p class="d">{c["test_2"]}</p></div>',
        "</div>",
        '<div class="g" style="margin-top:12px">',
        f'<div class="r" style="border-color:#1D9E75"><b>StoryEngine did</b>{c["se_did"]}</div>',
        f'<div class="r" style="border-color:#D85A30"><b>Claude did</b>{c["claude_did"]}</div>',
        f'<div class="r" style="border-color:#BA7517"><b>You decide</b>{c["you_decide"]}</div>',
        "</div>",
    ])


def compact_map(spec: dict) -> tuple[str, str]:
    """The map widget without its own heading and style block, plus only the map CSS
    rules this map uses. Geometry, fills and statuses still come from render_map_table."""
    import re
    html_out = maps.render_widget(spec)
    body = "\n".join(line for line in html_out.splitlines()
                     if not line.startswith("<h2") and not line.startswith("<style>"))
    rules = re.findall(r"[^{}]+\{[^{}]*\}", maps.WIDGET_CSS)
    keep = []
    for rule in rules:
        sel = rule.split("{", 1)[0]
        for cls in (".a", ".o", ".e", ".s"):
            if sel.startswith(f".m {cls}") and f'class="{cls[1:]}"' not in body:
                break
        else:
            if sel.startswith(".m p") and "<p>" not in body:
                continue
            keep.append(rule)
    body = body.replace('<table class="m">', '<table class="m" style="margin-top:16px">', 1)
    return body, "".join(keep)


def render(spec: dict) -> str:
    """One widget: one heading, one style block, the card, then the map. About a third
    smaller than the card and map rendered separately, which is fewer tokens to write
    into the Visualizer call."""
    card = render_card(spec["card"])
    css = CARD_CSS
    parts = [card]
    if spec.get("map"):
        map_body, map_css = compact_map(spec["map"])
        css += map_css
        parts.append(map_body)
    if spec.get("record"):
        css += render_record.CSS
        parts.append(render_record.render(spec["record"]))
    if spec.get("options"):
        css += render_options.CSS
        opts = render_options.render(spec["options"])
        body = "\n".join(line for line in opts.splitlines() if not line.startswith("<style>"))
        heading = render_options.esc(spec["options"].get("heading") or "Where you can go next")
        body = body.replace(f'<h2 class="sr-only">{heading}</h2>',
                            f'<p class="k" style="margin:16px 0 8px;font-size:14px;font-weight:500;color:var(--text-primary,currentColor)">{heading}</p>', 1)
        parts.append(body)
    out = "\n".join(parts)
    return out.replace(f"<style>{CARD_CSS}</style>", f"<style>{css}</style>", 1)


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(render(spec))


if __name__ == "__main__":
    main()
