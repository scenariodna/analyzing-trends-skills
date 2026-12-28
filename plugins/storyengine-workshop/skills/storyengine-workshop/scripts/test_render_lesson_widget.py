#!/usr/bin/env python3
"""Checks the one-widget lesson visual: card slots, step marking, map geometry kept.

Run: python3 test_render_lesson_widget.py
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_lesson_widget as w  # noqa: E402

CARD = {
    "question": "q", "step": 2, "see": "s", "see_note": "sn", "result": "Split",
    "revealed": "r", "revealed_note": "rn", "test_1": "t1", "test_2": "t2",
    "se_did": "se", "claude_did": "cd", "you_decide": "yd",
}


def refused(spec: dict) -> bool:
    try:
        w.render(spec)
    except SystemExit:
        return True
    return False


def main() -> None:
    out = w.render({"card": CARD})
    assert out.count('class="now"') == 1 and "▸ <b>Evidence</b>" in out, "current step must be marked once"
    assert out.count("✓") == 2, "Signal and Structure are ticked at step 2"
    assert "Split: r" in out and "<table" not in out, "card alone has no map"

    both = w.render({"card": CARD, "map": {"map": "culture", "cells": {"residual": ["◐ a"], "emergent": ["Open: b"]}}})
    assert both.index("What everyone sees") < both.index('<table class="m"'), "card comes before the map"
    tl, tr = both.index("Residual"), both.index("Dominant")
    bl, br = both.index("Disruptive"), both.index("Emergent")
    assert tl < tr < bl < br, "canonical order Residual, Dominant, Disruptive, Emergent"

    assert both.count("<style>") == 1 and both.count("<h2") == 1, "one style block and one heading"
    full = w.render({"card": CARD, "map": {"map": "culture", "cells": {k: ["◐ x"] for k in
                     ("residual", "dominant", "disruptive", "emergent")}}})
    assert ".m .e{" not in full and ".m .a{" not in full and ".m .o{" not in full, "unused map rules are dropped"
    empty = w.render({"card": CARD, "map": {"map": "culture", "cells": {"residual": ["x"]},
                                             "status": {"dominant": "not_analyzed"}}})
    assert ".m .e{" in empty and 'class="e"' in empty, "an empty cell keeps its status style"
    assert refused({"card": {**CARD, "result": "Confirmed"}}), "result words are fixed"
    assert refused({"card": {**CARD, "you_decide": "Which one?"}}), "You decide is never a question"
    assert refused({"card": {k: v for k, v in CARD.items() if k != "test_2"}}), "every slot is required"
    assert "&lt;b&gt;" in w.render({"card": {**CARD, "see": "<b>"}}), "slot text is escaped"

    rec = {"evidence": ["a", "b"], "hypotheses": [
        {"text": "prior", "prior": True, "marks": ["✕", "◐"]},
        {"text": "lead", "lead": True, "marks": ["●", "●"]}],
        "reading": "lead holds", "johari": {"self": "museums", "arena": "x", "facade": "y", "blind": "z", "unknown": "u"}}
    opts = {"cards": [
        {"title": "A", "suggested": True, "why": "weakest row", "items": [{"name": "n", "note": "t"}], "grows": "competing hypotheses"},
        {"title": "B", "items": [{"name": "n", "note": "t"}], "grows": "Culture Map"}]}
    allw = w.render({"card": CARD, "record": rec, "options": opts})
    assert allw.count("<style>") == 1, "record and cards share the one style block"
    assert allw.index("Your research record") < allw.index("Suggested"), "record before the cards"
    for spec, head in ((opts, "Where this can go"), ({**opts, "heading": "Next steps"}, "Next steps")):
        shown = w.render({"card": CARD, "record": rec, "options": spec})
        assert f'margin:28px 0 10px;font-size:14px;font-weight:500;color:var(--text-primary,currentColor)">{head}</p>' in shown, \
            "the option cards need their visible heading and the space above it"
        assert f'<h2 class="sr-only">{head}</h2>' not in shown, "the hidden heading is replaced, not kept"
    assert "(your prior)" in allw and "Self: museums" in allw and "Grows: Culture Map" in allw
    bad = dict(rec); bad["hypotheses"] = [dict(rec["hypotheses"][1]), dict(rec["hypotheses"][0])]
    try:
        w.render({"card": CARD, "record": bad}); raise AssertionError("prior must be the first row")
    except SystemExit:
        pass

    # The filled lesson.json in lesson-pack.md is the shape Claude copies: it must render as is.
    import json, re
    pack = (pathlib.Path(__file__).resolve().parent.parent / "references" / "lesson-pack.md").read_text(encoding="utf-8")
    block = re.search(r"\*\*The filled content\.\*\*.*?```json\n(.*?)```", pack, re.S)
    assert block, "lesson-pack.md keeps its filled lesson.json example"
    example = json.loads(block.group(1))
    drawn = w.render(example)
    assert drawn.count("<style>") == 1 and "Your research record" in drawn and "Suggested" in drawn, "the example draws every part"
    assert 4 <= len(example["record"]["hypotheses"]) <= 6, "the example follows the four-to-six rule"

    # The Johari example draws too, with the record showing only the hypotheses.
    joh = re.search(r"\*\*A Johari map\*\*.*?```json\n(.*?)```", pack, re.S)
    jo = {**example, **json.loads("{" + joh.group(1) + "}"), "record": {**example["record"], "show": ["hypotheses"]}}
    assert "Hidden / Facade" in w.render(jo), "the Johari example draws"

    # Slips that used to cost a second render are fixed, and every remaining problem is listed at once.
    slip = json.loads(json.dumps(example))
    slip["record"]["hypotheses"][1]["text"] = "2. " + slip["record"]["hypotheses"][1]["text"] + " (H2)"
    slip["map"]["cells"]["dominant"] = [{"text": "◐ object item"}]
    fixed = w.render(slip)
    assert "H2 StoryEngine: the visit holds" in fixed and "(H2)" not in fixed and "object item" in fixed and "{" not in fixed.split("</style>")[1]
    assert "H1 2030 is the year" in w.render({**example, "record": {**example["record"], "hypotheses": [
        {**example["record"]["hypotheses"][0], "text": "2030 is the year museums close"}] + example["record"]["hypotheses"][1:]}}), "a year is not a number label"
    broken = json.loads(json.dumps(example))
    del broken["card"]["test_2"]; del broken["map"]["storyengine_material"]; broken["record"]["hypotheses"][0]["marks"] = ["●"]
    try:
        w.render(broken); raise AssertionError("a broken file must be refused")
    except SystemExit as e:
        msg = str(e.code)
        assert "card:" in msg and "map:" in msg and "record:" in msg, "all problems are listed in one refusal"

    # The shorter style block keeps the drawing: the colour fallbacks are defined once on the wrapper.
    assert drawn.count('<div class="lw">') == 1 and "--q2:var(--text-secondary,color-mix(in srgb,currentColor 72%,transparent))" in drawn
    css = re.search(r"<style>(.*?)</style>", drawn, re.S).group(1)
    assert "color-mix(in srgb,currentColor 72%,transparent))" not in css.split("}", 1)[1], "long fallbacks are written once"
    print("render_lesson_widget: all checks passed")


if __name__ == "__main__":
    main()
