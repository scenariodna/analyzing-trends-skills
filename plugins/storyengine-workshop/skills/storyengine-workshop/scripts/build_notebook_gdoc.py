#!/usr/bin/env python3
"""Semester notebook in Google Docs: build the update_doc request batches.

The notebook is one Google Doc with seven tabs (Overview, Workshop Primer, Structured
Foresight, Language & Meaning, Narrative Systems, Speculative Futures, Final Project).
Every entry is inserted at the TOP of its tab, newest first, so no position read of the
document is ever needed: a full structural read of a semester notebook runs to hundreds
of thousands of characters, which a student plan cannot afford.

Commands (each prints the JSON array to pass as update_doc "requests"):

  setup-tabs
      Rename the first tab to Overview and add the six other tabs, in order.
      The update_doc reply carries each new tab's ID.

  setup-about --doc-url URL --ids ids.json
      The About block for the bottom of Overview: what the notebook is, the markers,
      the notebook link and the tab IDs (so any chat in the project can find them).
      ids.json: {"Workshop Primer": "t.abc", ...} from the setup-tabs reply.

  add spec.json [--check]
      Requests for one update across one or more tabs. --check validates the spec and
      prints its size instead. spec.json:
        {"tab_ids": {"Overview": "t.0", "Structured Foresight": "t.x", ...},
         "tabs": [{"tab": "Structured Foresight", "blocks": [...]}, ...]}
      Blocks:
        {"h": 1|2|3, "text": "..."}
        {"meta": "..."}                          small italic grey line
        {"p": "...", "label": "Question"}        label in bold with a colon; label optional
        {"table": [[header...], [row...], ...], "widths": [pt, ...]}   at most 5 columns
        {"map": {...}}   the same map spec as render_map_table.py (map, cells, status,
                         key, show_archetypes, storyengine_material); geometry, archetypes,
                         colors and empty-cell wording come from the locked scripts.
      A table or map must follow a text block in the same tab.

  verify spec.json notebook.md
      After writing: checks the Drive text read of the notebook (read_file_content output,
      saved to a file) for each tab's new entry at the top and every map's labels and items.

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_map import ARCHETYPES, check_axes  # noqa: E402
from render_map_table import GREIMAS_NOTE, PALETTE, empty_text, filled, load, row_heads  # noqa: E402

TABS = ["Overview", "Workshop Primer", "Structured Foresight", "Language & Meaning",
        "Narrative Systems", "Speculative Futures", "Final Project"]
MUTED = "#6B665E"
HEADER_FILL = "#EFECE6"
MAX_COLS = 5
CONTENT_PT = 468  # US Letter, 1-inch margins
MARKERS = "●◐○"
SYMBOL_FONT = "Noto Sans Symbols 2"  # carries ● ◐ ○; Arial draws ◐ from a fallback at a smaller size
DOC_ARROWS = {"▲": "↑", "▼": "↓", "◀": "←", "▶": "→"}
COLOR_WORDS = {"#D6E4F5": "blue", "#F8D5CF": "red", "#D3EBD5": "green", "#E2D6F2": "purple",
               "#F8EAB5": "yellow", "#F9DCBC": "orange", "#E6E3DD": "grey"}
MARKER_KEY = "● sourced. ◐ placed this session, not yet sourced."


def u(s: str) -> int:
    """Length in UTF-16 code units, the unit Docs indexes use."""
    return len(s.encode("utf-16-le")) // 2


def rgb(h: str) -> dict:
    h = h.lstrip("#")
    return {k: round(int(h[i:i + 2], 16) / 255, 3) for k, i in (("red", 0), ("green", 2), ("blue", 4))}


def arrows(text: str) -> str:
    for a, b in DOC_ARROWS.items():
        text = text.replace(a, b)
    return text


def default_key(kind: str, m: dict) -> str:
    parts = [f"{label.split(' /')[0]} {COLOR_WORDS[PALETTE[kind][ckey][1]]}" for _, ckey, label in m["quadrants"]]
    return "Key: " + ", ".join(parts) + ". " + MARKER_KEY


class Tab:
    """Builds the requests for one tab, inserting forward from index 1 (the top)."""

    def __init__(self, tab_id: str):
        self.tab, self.cur, self.req, self.buf, self.last = tab_id, 1, [], [], None

    def r(self, a: int, b: int) -> dict:
        return {"startIndex": a, "endIndex": b, "tabId": self.tab}

    def style(self, a: int, b: int, **ts):
        fields = ",".join(ts)
        if "foregroundColor" in ts:
            ts["foregroundColor"] = {"color": {"rgbColor": rgb(ts["foregroundColor"])}}
        if "fontSize" in ts:
            ts["fontSize"] = {"magnitude": ts["fontSize"], "unit": "PT"}
        self.req.append({"updateTextStyle": {"range": self.r(a, b), "textStyle": ts, "fields": fields}})

    def markers(self, a: int, text: str):
        for i, ch in enumerate(text):
            if ch in MARKERS:
                p = a + u(text[:i])
                self.req.append({"updateTextStyle": {"range": self.r(p, p + 1), "textStyle": {
                    "weightedFontFamily": {"fontFamily": SYMBOL_FONT, "weight": 400}}, "fields": "weightedFontFamily"}})

    # paragraphs ---------------------------------------------------------------
    def para(self, text: str, style: str = "NORMAL_TEXT", label: str | None = None, meta: bool = False):
        self.buf.append(((f"{label}: " if label else "") + text + "\n", style, label, meta))

    def flush(self):
        """One insert for a run of paragraphs, then as few style requests as possible."""
        if not self.buf:
            return
        run = "".join(t for t, *_ in self.buf)
        a0, b0 = self.cur, self.cur + u(run)
        self.req.append({"insertText": {"location": {"index": a0, "tabId": self.tab}, "text": run}})
        self.req.append({"updateParagraphStyle": {"range": self.r(a0, b0), "paragraphStyle": {
            "namedStyleType": "NORMAL_TEXT", "spaceBelow": {"magnitude": 6, "unit": "PT"}},
            "fields": "namedStyleType,spaceBelow"}})
        self.req.append({"updateTextStyle": {"range": self.r(a0, b0 - 1), "textStyle": {},
                                             "fields": "bold,italic,foregroundColor,fontSize,weightedFontFamily"}})
        a = a0
        for t, style, label, meta in self.buf:
            b = a + u(t)
            if style != "NORMAL_TEXT":
                self.req.append({"updateParagraphStyle": {"range": self.r(a, b), "paragraphStyle": {
                    "namedStyleType": style}, "fields": "namedStyleType"}})
            if label:
                self.style(a, a + u(label + ":"), bold=True)
            if meta:
                self.style(a, b - 1, italic=True, fontSize=9, foregroundColor=MUTED)
            self.markers(a, t)
            self.last = (a, b, style)
            a = b
        self.cur, self.buf = b0, []

    # tables -------------------------------------------------------------------
    def table(self, cells, widths=None, fills=None, pin_header=True):
        """cells: rows of cells; each cell is a list of (line, style dict) pairs."""
        self.flush()
        if self.last is None:
            raise SystemExit("a table or map must follow a text block in the same tab")
        R, C = len(cells), len(cells[0])
        i, W = self.cur - 1, 2 * len(cells[0]) + 1  # insert before the newline of the paragraph above
        self.req.append({"insertTable": {"rows": R, "columns": C, "location": {"index": i, "tabId": self.tab}}})
        e0 = i + 3 + R * W  # the empty paragraph Google leaves after the table, before any fill
        self.req.append({"updateParagraphStyle": {"range": self.r(e0, e0 + 1), "paragraphStyle": {
            "namedStyleType": "NORMAL_TEXT"}, "fields": "namedStyleType"}})
        # The table's new newline now ends the paragraph above it, unstyled: restyle that
        # paragraph. Setting a named style clears the paragraph's text formatting, so a body
        # paragraph (the map key, say) gets only its spacing back, never its named style.
        la, lb, ls = self.last
        if ls == "NORMAL_TEXT":
            ps, f = {"spaceBelow": {"magnitude": 6, "unit": "PT"}}, "spaceBelow"
        else:
            ps, f = {"namedStyleType": ls}, "namedStyleType"
        self.req.append({"updateParagraphStyle": {"range": self.r(la, lb), "paragraphStyle": ps, "fields": f}})
        order = [(r, c) for r in range(R) for c in range(C)]
        texts = {(r, c): "\n".join(line for line, _ in cells[r][c]) for r, c in order}
        for r, c in reversed(order):  # last cell first, so earlier insert points stay put
            if texts[(r, c)]:
                self.req.append({"insertText": {"location": {"index": i + 4 + r * W + 2 * c, "tabId": self.tab},
                                                "text": texts[(r, c)]}})
        total = sum(u(t) for t in texts.values())
        tend = e0 + total
        # Ranges start inside the first cell: a range starting at the table's own index also
        # restyles the paragraph above the table.
        self.req.append({"updateParagraphStyle": {"range": self.r(i + 4, tend), "paragraphStyle": {
            "namedStyleType": "NORMAL_TEXT", "spaceBelow": {"magnitude": 0, "unit": "PT"}},
            "fields": "namedStyleType,spaceBelow"}})
        self.req.append({"updateTextStyle": {"range": self.r(i + 4, tend), "textStyle": {
            "fontSize": {"magnitude": 9.5, "unit": "PT"}},
            "fields": "bold,italic,foregroundColor,fontSize,weightedFontFamily"}})
        shift, tstart = 0, {"index": i + 1, "tabId": self.tab}
        for r, c in order:
            a = i + 4 + r * W + 2 * c + shift
            for line, st in cells[r][c]:
                if st and line:
                    self.style(a, a + u(line), **st)
                self.markers(a, line)
                a += u(line) + 1
            shift += u(texts[(r, c)])
            fill = (fills or {}).get((r, c))
            if fill:
                self.req.append({"updateTableCellStyle": {"tableRange": {"tableCellLocation": {
                    "tableStartLocation": tstart, "rowIndex": r, "columnIndex": c}, "rowSpan": 1, "columnSpan": 1},
                    "tableCellStyle": {"backgroundColor": {"color": {"rgbColor": rgb(fill)}}},
                    "fields": "backgroundColor"}})
        for c, w in enumerate(widths or []):
            self.req.append({"updateTableColumnProperties": {"tableStartLocation": tstart, "columnIndices": [c],
                             "tableColumnProperties": {"widthType": "FIXED_WIDTH", "width": {"magnitude": w, "unit": "PT"}},
                             "fields": "widthType,width"}})
        if pin_header:
            self.req.append({"pinTableHeaderRows": {"tableStartLocation": tstart, "pinnedHeaderRowsCount": 1}})
        self.cur, self.last = e0 + total + 1, (e0 + total, e0 + total + 1, "NORMAL_TEXT")

    def data_table(self, rows, widths=None):
        cells = [[[(str(x), {"bold": True} if r == 0 else {})] for x in row] for r, row in enumerate(rows)]
        fills = {(0, c): HEADER_FILL for c in range(len(rows[0]))}
        self.table(cells, widths, fills)

    def map(self, spec: dict):
        kind, m, cells_in, by_coord = load(spec)
        status = spec.get("status", {}) or {}
        self.para(spec.get("key") or default_key(kind, m), meta=True)
        top, bottom = row_heads(kind, m)
        axis = {"bold": True, "foregroundColor": MUTED}

        def quadrant(coord):
            _, ckey, label = by_coord[coord]
            lines = [(label.upper(), {"bold": True, "foregroundColor": PALETTE[kind][ckey][2]})]
            if kind == "culture" and spec.get("show_archetypes"):
                lines.append((", ".join(ARCHETYPES[ckey]), {"italic": True, "foregroundColor": MUTED}))
            items = filled(ckey, cells_in)
            lines += [(x, {}) for x in items] or [(empty_text(ckey, cells_in, status), {"italic": True, "foregroundColor": MUTED})]
            return lines

        left = arrows(f"◀ {m['x_left']}").upper() if m["x_left"] else ""
        right = arrows(f"{m['x_right']} ▶").upper() if m["x_right"] else ""
        grid = [[[("", {})], [(left, axis)], [(right, axis)]],
                [[(arrows(top).upper(), axis)], quadrant("TL"), quadrant("TR")],
                [[(arrows(bottom).upper(), axis)], quadrant("BL"), quadrant("BR")]]
        fills = {(r, c): PALETTE[kind][by_coord[co][1]][1]
                 for (r, c), co in {(1, 1): "TL", (1, 2): "TR", (2, 1): "BL", (2, 2): "BR"}.items()}
        fills.update({(0, 0): HEADER_FILL, (0, 1): HEADER_FILL, (0, 2): HEADER_FILL, (1, 0): HEADER_FILL, (2, 0): HEADER_FILL})
        self.table(grid, [96, 186, 186], fills, pin_header=False)
        if kind == "greimas":
            self.para(GREIMAS_NOTE, meta=True)

    def build(self, blocks):
        for b in blocks:
            if "h" in b:
                self.para(b["text"], style=f"HEADING_{b['h']}")
            elif "meta" in b:
                self.para(b["meta"], meta=True)
            elif "p" in b:
                self.para(b["p"], label=b.get("label"))
            elif "table" in b:
                self.data_table(b["table"], b.get("widths"))
            elif "map" in b:
                self.map(b["map"])
        self.flush()
        return self.req


# ------------------------------------------------------------------ spec checks
def resolve(spec: dict) -> list[tuple[str, str, list]]:
    ids = spec.get("tab_ids") or {}
    out = []
    for t in spec.get("tabs") or []:
        name = t.get("tab")
        tid = t.get("tabId") or ids.get(name)
        if not tid:
            raise SystemExit(f"no tab ID for '{name}': give tabId, or list it in tab_ids")
        out.append((name or tid, tid, t.get("blocks") or []))
    return out


def validate(spec: dict) -> list[str]:
    errs = []
    tabs = spec.get("tabs") or []
    if not tabs:
        return ["the spec has no tabs"]
    seen = set()
    for n, t in enumerate(tabs, 1):
        name = t.get("tab") or t.get("tabId") or f"tab {n}"
        if t.get("tab") and t["tab"] not in TABS:
            errs.append(f"{name}: not a notebook tab; use one of {', '.join(TABS)}")
        if not (t.get("tabId") or (spec.get("tab_ids") or {}).get(t.get("tab"))):
            errs.append(f"{name}: no tab ID")
        if name in seen:
            errs.append(f"{name}: appears twice; put all of a tab's blocks in one entry")
        seen.add(name)
        blocks = t.get("blocks") or []
        if not blocks:
            errs.append(f"{name}: no blocks")
        text_before = False
        for j, b in enumerate(blocks, 1):
            where = f"{name} block {j}"
            kinds = [k for k in ("h", "meta", "p", "table", "map") if k in b]
            if len(kinds) != 1:
                errs.append(f"{where}: needs exactly one of h, meta, p, table, map")
                continue
            k = kinds[0]
            if k == "h" and b["h"] not in (1, 2, 3):
                errs.append(f"{where}: heading level must be 1, 2 or 3")
            if k in ("h", "meta", "p") and not str(b.get("text", b.get(k, ""))).strip():
                errs.append(f"{where}: no text")
            if k == "table":
                rows = b["table"]
                if not rows or not rows[0]:
                    errs.append(f"{where}: empty table")
                    continue
                if len(rows) < 2:
                    errs.append(f"{where}: a table needs a header row and at least one row")
                if len(rows[0]) > MAX_COLS:
                    errs.append(f"{where}: {len(rows[0])} columns; split into linked tables of at most {MAX_COLS}")
                for rn, row in enumerate(rows, 1):
                    if len(row) != len(rows[0]):
                        errs.append(f"{where}: row {rn} has {len(row)} cells for {len(rows[0])} columns")
                w = b.get("widths")
                if w and (len(w) != len(rows[0]) or sum(w) > CONTENT_PT):
                    errs.append(f"{where}: widths must give one value per column and total at most {CONTENT_PT} pt")
            if k == "table" and not text_before:
                errs.append(f"{where}: a table must follow a text block in the same tab")
            if k == "map":
                try:
                    check_axes(b["map"])
                    load(b["map"])
                except SystemExit as e:
                    errs.append(f"{where}: {e}")
            text_before = True  # every block leaves a paragraph a table can follow
    return errs


def add_requests(spec: dict) -> list:
    errs = validate(spec)
    if errs:
        raise SystemExit("spec problems:\n- " + "\n- ".join(errs))
    req = []
    for _, tid, blocks in resolve(spec):
        req += Tab(tid).build(blocks)
    return req


# ------------------------------------------------------------------ setup
def setup_tabs() -> list:
    req = [{"updateDocumentTabProperties": {"tabProperties": {"tabId": "t.0", "title": TABS[0]}, "fields": "title"}}]
    req += [{"addDocumentTab": {"tabProperties": {"title": t}}} for t in TABS[1:]]
    return req


def setup_about(doc_url: str, ids: dict) -> list:
    missing = [t for t in TABS[1:] if t not in ids]
    if missing:
        raise SystemExit("ids.json is missing: " + ", ".join(missing))
    tab = Tab("t.0")
    tab.build([
        {"h": 2, "text": "About this notebook"},
        {"p": "One Google Doc for the whole semester. Each tab holds dated entries, newest first, and the "
              "Overview tab holds a short status line for each update. In any chat inside your Analyzing "
              "Trends project, say \"add this to my notebook\" and Claude adds the entry to the right tab. "
              "You can write in any tab yourself, and Claude leaves your text alone."},
        {"p": "StoryEngine: means StoryEngine structured it. Student: means your own note. ● means sourced "
              "evidence. ◐ means placed this session, not yet sourced.", "label": "Markers"},
        {"p": doc_url, "label": "Notebook link"},
        {"meta": "Tab IDs for Claude: " + " · ".join(f"{t} {ids[t]}" for t in TABS[1:]) + " · Overview t.0"},
    ])
    return tab.req


# ------------------------------------------------------------------ verify
def tab_sections(text: str) -> dict:
    """Split the Drive Markdown read into tabs: each tab starts with '# <tab title>'."""
    if text.lstrip().startswith("{"):
        try:
            text = json.loads(text).get("fileContent", text)
        except json.JSONDecodeError:
            pass
    out, cur = {}, None
    for line in text.splitlines():
        title = line[2:].strip() if line.startswith("# ") else None
        if title in TABS:
            cur = title
            out[cur] = []
            continue
        if cur:
            out[cur].append(line)
    return out


def plain(s: str) -> str:
    s = re.sub(r"[*_\\]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def verify(spec: dict, text: str) -> list[str]:
    secs = tab_sections(text)
    probs = []
    for name, _, blocks in resolve(spec):
        if name not in secs:
            probs.append(f"{name}: tab not found in the text read")
            continue
        body = [plain(x) for x in secs[name] if plain(x)]
        first = next((b for b in blocks if "h" in b or "p" in b or "meta" in b), None)
        want = plain(first.get("text") or first.get("meta") or first.get("p")) if first else ""
        if not body or want not in body[0]:
            probs.append(f"{name}: the new entry is not at the top (found: {body[0][:60] if body else 'nothing'})")
        joined = " ".join(body)
        for b in blocks:
            if "map" in b:
                kind, m, cells, by_coord = load(b["map"])
                for _, ckey, label in m["quadrants"]:
                    if label.upper() not in joined:
                        probs.append(f"{name}: map label {label.upper()} missing")
                    for item in filled(ckey, cells):
                        if plain(item) not in joined:
                            probs.append(f"{name}: map item missing: {item[:50]}")
            if "table" in b:
                for h in b["table"][0]:
                    if plain(str(h)) not in joined:
                        probs.append(f"{name}: table heading missing: {h}")
    return probs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("setup-tabs")
    a = sub.add_parser("setup-about")
    a.add_argument("--doc-url", required=True)
    a.add_argument("--ids", required=True)
    d = sub.add_parser("add")
    d.add_argument("spec")
    d.add_argument("--check", action="store_true")
    v = sub.add_parser("verify")
    v.add_argument("spec")
    v.add_argument("text")
    args = ap.parse_args()
    if args.cmd == "setup-tabs":
        out = setup_tabs()
    elif args.cmd == "setup-about":
        out = setup_about(args.doc_url, json.loads(pathlib.Path(args.ids).read_text(encoding="utf-8")))
    elif args.cmd == "add":
        spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
        if args.check:
            errs = validate(spec)
            if errs:
                print("SPEC: FAIL\n- " + "\n- ".join(errs))
                sys.exit(1)
            req = add_requests(spec)
            size = len(json.dumps(req, ensure_ascii=False, separators=(",", ":")))
            print(f"SPEC: PASS ({len(req)} requests, {size:,} characters)")
            return
        out = add_requests(spec)
    else:
        spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
        probs = verify(spec, pathlib.Path(args.text).read_text(encoding="utf-8"))
        print("VERIFY: PASS" if not probs else "VERIFY: FAIL\n- " + "\n- ".join(probs))
        sys.exit(1 if probs else 0)
    json.dump(out, sys.stdout, ensure_ascii=False, separators=(",", ":"))
    print()


if __name__ == "__main__":
    main()
