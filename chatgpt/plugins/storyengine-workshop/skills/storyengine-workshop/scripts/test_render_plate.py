#!/usr/bin/env python3
"""Checks the plate rasterizer and the plate checker. Run: python3 test_render_plate.py

The render step runs only when a rasterizer is present; the report says which, or that
it was skipped, so a pass never hides an untested path.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import render_plate  # noqa: E402


def check(png: pathlib.Path) -> int:
    return subprocess.run([sys.executable, str(HERE / "check_plate.py"), str(png)],
                          capture_output=True, text=True).returncode


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)

        clean = tmp / "clean.png"
        im = Image.new("RGB", (1920, 1080), "#F7F4EE")
        ImageDraw.Draw(im).rectangle((200, 200, 1700, 900), fill="#111111")
        im.save(clean)
        assert check(clean) == 0, "a plate with clear margins must pass"

        clipped = tmp / "clipped.png"
        im = Image.new("RGB", (1920, 1080), "#F7F4EE")
        ImageDraw.Draw(im).rectangle((200, 900, 1700, 1079), fill="#111111")
        im.save(clipped)
        assert check(clipped) == 1, "ink running off the bottom edge must fail"

        small = tmp / "small.png"
        Image.new("RGB", (1280, 720), "#F7F4EE").save(small)
        assert check(small) == 1, "a canvas that is not 1920x1080 must fail"

        tool = render_plate.find_rasterizer()
        if tool is None:
            print("RENDER STEP: SKIPPED (no rasterizer in this environment)")
        else:
            page = tmp / "plate.html"
            page.write_text('<!DOCTYPE html><html><body style="margin:0;width:1920px;height:1080px;'
                            'background:#F7F4EE;"><h1 style="margin:200px;font:64px sans-serif;">'
                            'Test plate</h1></body></html>', encoding="utf-8")
            out = tmp / "plate.png"
            render_plate.rasterize(tool, page, out, 1920, 1080)
            assert Image.open(out).size == (1920, 1080), "rendered plate must be 1920x1080"
            assert check(out) == 0, "rendered test plate must pass the checker"
            print(f"RENDER STEP: PASS via {tool[0]}")

    print("PLATE TESTS: PASS")


if __name__ == "__main__":
    main()
