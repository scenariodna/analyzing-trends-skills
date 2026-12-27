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
    print("render_lesson_widget: all checks passed")


if __name__ == "__main__":
    main()
