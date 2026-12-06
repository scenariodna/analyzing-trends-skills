#!/usr/bin/env python3
"""Mechanical checks on a rendered plate PNG. Run: python3 check_plate.py plate.png

Checks the canvas size (1920x1080 by default) and looks for ink touching the outer
edge band, which usually means copy or a module was clipped or overflowed the page.
Passing this is necessary, not sufficient: open the image and look at type size,
hierarchy and whether the composition carries the argument before presenting it.
"""

from __future__ import annotations

import argparse
import sys

from PIL import Image


def edge_ink(im: Image.Image, band: int, tolerance: int) -> dict[str, float]:
    """Share of sampled pixels in each edge band that differ from the page ground."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    corners = [px[1, 1], px[w - 2, 1], px[1, h - 2], px[w - 2, h - 2]]
    ground = max(set(corners), key=corners.count)  # the page ground is the commonest corner

    def off(p):
        return max(abs(p[i] - ground[i]) for i in range(3)) > tolerance

    def share(coords):
        coords = list(coords)
        return sum(1 for c in coords if off(px[c])) / max(1, len(coords))

    step = 3
    return {
        "top": share((x, y) for x in range(0, w, step) for y in range(band)),
        "bottom": share((x, y) for x in range(0, w, step) for y in range(h - band, h)),
        "left": share((x, y) for y in range(0, h, step) for x in range(band)),
        "right": share((x, y) for y in range(0, h, step) for x in range(w - band, w)),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("png")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--band", type=int, default=8, help="edge band in px that should stay clear")
    ap.add_argument("--max-ink", type=float, default=0.02, help="allowed share of ink in a band")
    ap.add_argument("--tolerance", type=int, default=24)
    args = ap.parse_args()

    im = Image.open(args.png)
    problems = []
    if im.size != (args.width, args.height):
        problems.append(f"canvas is {im.size[0]}x{im.size[1]}, expected {args.width}x{args.height}")
    for side, share in edge_ink(im, args.band, args.tolerance).items():
        if share > args.max_ink:
            problems.append(f"ink touches the {side} edge ({share:.0%} of the band): likely clipping or overflow")

    if problems:
        print("PLATE CHECK: FAIL")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("PLATE CHECK: PASS (mechanical only; now open the image and look at it)")


if __name__ == "__main__":
    main()
