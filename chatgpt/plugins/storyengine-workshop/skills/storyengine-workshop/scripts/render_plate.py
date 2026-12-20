#!/usr/bin/env python3
"""Rasterize a 16:9 plate from HTML (or SVG, when one was asked for) so it can go into a deck.

Usage:
  python3 render_plate.py --check                      # which rasterizer is available, if any
  python3 render_plate.py plate.html --out plate.png
  python3 render_plate.py plate.svg  --out plate.png --width 1920 --height 1080

An artifact renders in the conversation but cannot be dropped into Keynote or
PowerPoint. This produces the file. SVG is wrapped in a fixed-size HTML shell first.

Rasterizers, tried in order: wkhtmltoimage, then headless Chrome or Chromium. Do not
assume either exists: run --check first. When none is found, deliver the HTML and
say that no PNG was made. After a PNG is written, run check_plate.py on it and look
at the image itself before presenting it; a file that exists has not been checked.
"""

from __future__ import annotations

import argparse
import pathlib
import shutil
import subprocess
import sys
import tempfile

SHELL = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
  html, body {{ margin: 0; padding: 0; width: {w}px; height: {h}px; overflow: hidden; }}
  svg {{ display: block; width: {w}px; height: {h}px; }}
</style></head><body>{body}</body></html>"""

CHROMES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome")


def find_rasterizer() -> tuple[str, str] | None:
    """Return (kind, path) for the first available rasterizer, or None."""
    path = shutil.which("wkhtmltoimage")
    if path:
        return ("wkhtmltoimage", path)
    for name in CHROMES:
        path = shutil.which(name)
        if path:
            return ("chrome", path)
    return None


def _trim_bottom(dest: pathlib.Path) -> None:
    """Chrome renders a fixed window; drop trailing rows that match the bottom-left pixel."""
    try:
        from PIL import Image
    except Exception:
        return
    im = Image.open(dest).convert("RGB")
    w, h = im.size
    bg = im.getpixel((0, h - 1))
    px = im.load()
    last = h - 1
    while last > 0 and all(px[x, last] == bg for x in range(0, w, 4)):
        last -= 1
    if last < h - 1:
        im.crop((0, 0, w, min(h, last + 24))).save(dest)


def rasterize(tool: tuple[str, str], page: pathlib.Path, dest: pathlib.Path,
              width: int, height: int | None) -> None:
    """Render page to dest. height None means fit the content."""
    kind, exe = tool
    if kind == "wkhtmltoimage":
        cmd = [exe, "--width", str(width)]
        if height:
            cmd += ["--height", str(height)]
        cmd += ["--enable-local-file-access", "--quality", "94", str(page), str(dest)]
    else:
        cmd = [exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
               f"--window-size={width},{height or 2400}", f"--screenshot={dest}",
               page.resolve().as_uri()]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if proc.returncode != 0 or not dest.exists():
        sys.exit(proc.stderr.strip()[-800:] or "rasterize failed")
    if kind == "chrome" and not height:
        _trim_bottom(dest)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", nargs="?", help="path to an .html or .svg plate")
    ap.add_argument("--out", help="destination .png")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--check", action="store_true", help="report the available rasterizer and exit")
    args = ap.parse_args()

    tool = find_rasterizer()
    if args.check:
        if tool:
            print(f"rasterizer: {tool[0]} ({tool[1]})")
            return
        print("rasterizer: none. Deliver the HTML file; no PNG can be made here.")
        sys.exit(1)

    if not args.source or not args.out:
        ap.error("source and --out are required unless --check is given")
    if tool is None:
        sys.exit("No rasterizer found (wkhtmltoimage, Chrome or Chromium). "
                 "Deliver the HTML file and say that no PNG was made.")

    src = pathlib.Path(args.source)
    if not src.exists():
        sys.exit(f"no such file: {src}")
    dest = pathlib.Path(args.out)

    with tempfile.TemporaryDirectory() as tmp:
        if src.suffix.lower() == ".svg":
            page = pathlib.Path(tmp) / "plate.html"
            page.write_text(
                SHELL.format(w=args.width, h=args.height, body=src.read_text(encoding="utf-8")),
                encoding="utf-8",
            )
        else:
            page = src
        rasterize(tool, page, dest, args.width, args.height)

    try:
        from PIL import Image

        im = Image.open(dest)
        size = im.size
        im.convert("RGB").save(dest, optimize=True)
        print(f"{dest} {size[0]}x{size[1]} via {tool[0]}. Next: check_plate.py, then look at it.")
    except Exception:
        print(f"{dest} via {tool[0]}. Next: check_plate.py, then look at it.")


if __name__ == "__main__":
    main()
