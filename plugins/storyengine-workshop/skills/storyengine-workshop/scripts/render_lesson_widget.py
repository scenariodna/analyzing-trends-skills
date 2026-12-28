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
import re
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


HYPO_NUMBER = re.compile(r"^\s*H?\d{1,2}\s*[.:)]\s+")
HYPO_TAIL = re.compile(r"\s*\((?:H\s*\d+)\)\s*$", re.I)


def normalize(spec: dict) -> dict:
    """Fix the slips that used to cost a second render: numbered hypothesis text (the
    record numbers rows itself, H1 being the prior), map items given as objects, and a
    cell given as one string. Nothing else is changed."""
    spec = json.loads(json.dumps(spec))
    m = spec.get("map")
    if isinstance(m, dict) and isinstance(m.get("cells"), dict):
        for k, items in list(m["cells"].items()):
            if isinstance(items, str):
                items = [items]
            if isinstance(items, list):
                items = [x.get("text", "") if isinstance(x, dict) else x for x in items]
            m["cells"][k] = items
    rec = spec.get("record")
    if isinstance(rec, dict) and isinstance(rec.get("hypotheses"), list):
        for h in rec["hypotheses"]:
            if isinstance(h, dict) and isinstance(h.get("text"), str):
                h["text"] = HYPO_TAIL.sub("", HYPO_NUMBER.sub("", h["text"], count=1))
    return spec


def problems(spec: dict) -> list[str]:
    """Every problem in lesson.json at once, so one corrected file renders on the next try."""
    found = []
    checks = [("card", lambda: render_card(spec["card"]) if isinstance(spec.get("card"), dict)
               else (_ for _ in ()).throw(SystemExit("give the card slots (see lesson-pack.md)")))]
    if spec.get("map"):
        checks.append(("map", lambda: maps.load(spec["map"])))
    if spec.get("record"):
        checks.append(("record", lambda: render_record.check(spec["record"])))
    if spec.get("options"):
        checks.append(("options", lambda: render_options.check(spec["options"])))
    for name, fn in checks:
        try:
            fn()
        except SystemExit as e:
            found.append(f"{name}: {e.code}")
        except (KeyError, TypeError, AttributeError, ValueError) as e:
            found.append(f"{name}: wrong shape ({e.__class__.__name__}: {e}); copy the example in lesson-pack.md")
    return found


# Repeated colour fallbacks, written once as custom properties on a wrapper. Custom properties
# are substituted where they are used, so currentColor still resolves per element: the drawing
# is unchanged and the widget is shorter to write into the Visualizer call.
SHORT = (("var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))", "var(--q2)"),
         ("var(--text-primary,currentColor)", "var(--q1)"),
         ("color-mix(in srgb,currentColor 14%,transparent)", "var(--q3)"),
         ("color-mix(in srgb,currentColor 6%,transparent)", "var(--q4)"))
WRAP_CSS = ".lw{" + ";".join(f"{short[4:-1]}:{long}" for long, short in SHORT) + "}"


def compact_css(css: str) -> str:
    for long, short in SHORT:
        css = css.replace(long, short)
    return WRAP_CSS + css


def render(spec: dict) -> str:
    """One widget: one heading, one style block, the card, then the map. About a third
    smaller than the card and map rendered separately, which is fewer tokens to write
    into the Visualizer call."""
    spec = normalize(spec)
    found = problems(spec)
    if found:
        raise SystemExit("lesson.json needs these fixes (all listed; fix them together and render once more):\n"
                         + "\n".join(f"- {x}" for x in found))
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
        heading = render_options.esc(spec["options"].get("heading") or "Where this can go")
        body = body.replace(f'<h2 class="sr-only">{heading}</h2>',
                            f'<p class="k" style="margin:28px 0 10px;font-size:14px;font-weight:500;color:var(--text-primary,currentColor)">{heading}</p>', 1)
        parts.append(body)
    out = "\n".join(parts)
    out = out.replace(f"<style>{CARD_CSS}</style>", f"<style>{compact_css(css)}</style>", 1)
    head, _, rest = out.partition("\n")
    return f'{head}\n<div class="lw">\n{rest}\n</div>'



def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(render(spec))


if __name__ == "__main__":
    main()
