#!/usr/bin/env python3
"""Checks the 16:9 map plate builder. Run: python3 test_build_map_plate.py

The render and measure steps run only when a rasterizer or Chrome is present; the
report says which ran and which were skipped, so a pass never hides an untested path.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_map_plate as b  # noqa: E402
import render_plate  # noqa: E402


def spec(**extra) -> dict:
    s = {
        "map": "culture", "show_archetypes": True, "storyengine_material": False,
        "key": "Key: Student: from your notes · ◐ placed by this session, an inference",
        "cells": {"residual": ["◐ Written rules"], "dominant": ["Student: repair ritual"]},
        "status": {"disruptive": {"status": "not_addressed", "material": "your notes"},
                   "emergent": {"status": "open", "question": "Does the cart read Expressive?"}},
        "plate": {"title": "Who sets the terms?", "subtitle": "Synthetic test",
                  "notes": [{"head": "Note", "body": "Short body."}], "source": "Synthetic."},
    }
    s.update(extra)
    return s


def refused(s: dict) -> bool:
    try:
        b.build(s)
    except SystemExit:
        return True
    return False


def main() -> None:
    page = b.build(spec())
    # fixed canvas
    assert "width:1920px; height:1080px" in page, "plate must be a fixed 1920 x 1080 page"
    # canonical order and fixed colors come through from the table renderer
    order = [page.index(w) for w in ("RESIDUAL", "DOMINANT", "DISRUPTIVE", "EMERGENT")]
    assert order == sorted(order), "quadrants out of canonical order"
    for fill in ("#D6E4F5", "#F8D5CF", "#D3EBD5", "#E2D6F2"):
        assert fill in page, f"culture color {fill} missing"
    # archetypes in drawing order: each above its partner
    assert page.index("Everyman, Ruler, Caregiver") < page.index("Innocent, Lover, Hero") \
        < page.index("Rebel, Sage, Magician") < page.index("Explorer, Creator, Jester")
    # empty-cell statuses survive into the plate
    assert "Not addressed in your notes." in page
    assert "Left open: Does the cart read Expressive?" in page
    assert "Signal gap" not in page and "Searched:" not in page
    # key sits above the map
    assert page.index("Key:") < page.index("<table style=\"border-collapse:separate")
    # presentation size: items at least 20px
    assert "font:22px/1.4" in page
    # epistemic markers get a symbol face so the glyph renders
    assert "DejaVu Sans" in page and "◐" in page
    # no SVG in the plate
    assert "<svg" not in page

    # copy limits refuse rather than shrink
    long_title = spec()
    long_title["plate"] = dict(long_title["plate"], title="one two three four five six seven eight nine ten eleven")
    assert refused(long_title), "title over 10 words must be refused"
    many = spec()
    many["plate"] = dict(many["plate"], notes=[{"head": "h", "body": "b"}] * 5)
    assert refused(many), "more than four notes must be refused"
    wordy = spec()
    wordy["plate"] = dict(wordy["plate"], notes=[{"head": "h", "body": "word " * 130}])
    assert refused(wordy), "notes over 120 words must be refused"
    assert refused(spec(plate={"notes": []})), "a plate needs a title"
    # provenance and geometry guards still apply
    assert refused(spec(cells={"residual": ["StoryEngine: rules"]})), "undeclared StoryEngine label must be refused"
    assert refused(spec(y_top="Progressive")), "inverted axis must be refused"

    # render, check and measure when the tools exist
    tool = render_plate.find_rasterizer()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        html = tmp / "plate.html"
        html.write_text(page, encoding="utf-8")
        if tool is None:
            print("RENDER STEP: SKIPPED (no rasterizer in this environment)")
        else:
            png = tmp / "plate.png"
            render_plate.rasterize(tool, html, png, 1920, 1080)
            rc = subprocess.run([sys.executable, str(HERE / "check_plate.py"), str(png)],
                                capture_output=True, text=True).returncode
            assert rc == 0, "rendered test plate must pass check_plate.py"
            print(f"RENDER STEP: PASS via {tool[0]}")
    result = b.measure(b.build(spec(), measure=True))
    if "NOT RUN" in result:
        print(f"MEASURE STEP: SKIPPED ({result})")
    else:
        assert "PASS" in result, result
        print(f"MEASURE STEP: {result}")

    print("PLATE BUILDER TESTS: PASS")


if __name__ == "__main__":
    main()
