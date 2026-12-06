#!/usr/bin/env python3
"""Build an editable research notebook (.docx) or its copy-ready markdown from a JSON spec.

Usage:
  python3 build_notebook_docx.py notebook.json --out notebook.docx
  python3 build_notebook_docx.py notebook.json --markdown            # copy-ready chat version
  python3 build_notebook_docx.py notebook.json --check               # validate the spec only

Python standard library only. The .docx is native Word: real headings, paragraph
styles, list numbering and editable tables (no images of text). It opens in Word,
LibreOffice and Google Docs. Named maps are built from render_map_table.py in this
folder, so the canonical coordinates, the fixed Culture Map colors, the archetype
drawing order and each empty cell's status match the chat table exactly.

Spec:
{
  "title": "Research notebook: ...",           required
  "scope": "one line on what this covers",      required
  "as_of": "22 November 2026",                  required
  "author": "optional student name",            optional; never required
  "status_note": "optional line, e.g. working document, synthetic material",
  "sections": [
    {"heading": "Synthesis", "level": 1, "blocks": [ ... ]}
  ]
}

Blocks:
  {"type": "paragraph", "text": "...", "label": "optional bold lead-in"}
  {"type": "bullets", "items": ["...", "..."]}
  {"type": "numbered", "items": ["...", "..."]}
  {"type": "key", "text": "Key: ..."}                       sits directly above what it explains
  {"type": "table", "columns": [...], "rows": [[...]], "widths": [optional relative widths],
   "key": "optional key line printed directly above"}
      at most five columns; a cell may be {"text": "...", "space": "residual"} to shade it
      with that story space's fill (the cell keeps its words; color never replaces text)
  {"type": "map", "spec": {render_map_table content file}}
  {"type": "labeled", "items": [["Structural result", "Split: ..."], ["Falsifier", "..."]]}

Layout rules built in: US Letter, 1 inch margins, Arial, headings kept with the next
paragraph, key lines kept with their table, table header rows repeated on each page,
table rows never split across pages, marker glyphs (● ◐ ○) set in a symbol face.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import html
import json
import pathlib
import re
import sys
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_map import ARCHETYPES, check_axes  # noqa: E402
from render_map_table import PALETTE, GREIMAS_NOTE, empty_text, filled, load, render_md, row_heads  # noqa: E402

MAX_COLS = 5
KEEP_TOGETHER_ROWS = 8  # tables this short are kept on one page
PAGE_W, PAGE_H, MARGIN = 12240, 15840, 1440
CONTENT_W = PAGE_W - 2 * MARGIN  # 9360 DXA
FONT = "Arial"
SYMBOL_FONT = "Segoe UI Symbol"
INK, MUTED, RULE, HEAD_FILL = "1F1E1C", "6B665E", "D9D5CC", "F0EDE6"
MARKERS = "●◐○"
BLOCK_TYPES = {"paragraph", "bullets", "numbered", "key", "table", "map", "labeled"}


# ---------------------------------------------------------------- validation

def cell_text(c) -> str:
    return str(c.get("text", "")) if isinstance(c, dict) else str(c)


def validate(spec: dict) -> list[str]:
    errs = []
    for f in ("title", "scope", "as_of"):
        if not str(spec.get(f, "")).strip():
            errs.append(f"'{f}' is required")
    secs = spec.get("sections") or []
    if not secs:
        errs.append("a notebook needs at least one section")
    for i, s in enumerate(secs, 1):
        if not str(s.get("heading", "")).strip():
            errs.append(f"section {i} has no heading")
        blocks = s.get("blocks") or []
        if not blocks:
            errs.append(f"section {i} ('{s.get('heading', '')}') is empty: leave it out rather than pad it")
        for j, b in enumerate(blocks, 1):
            where = f"section {i} block {j}"
            t = b.get("type")
            if t not in BLOCK_TYPES:
                errs.append(f"{where}: unknown block type '{t}'")
                continue
            if t == "table":
                cols = b.get("columns") or []
                if not cols:
                    errs.append(f"{where}: table has no columns")
                if len(cols) > MAX_COLS:
                    errs.append(f"{where}: table has {len(cols)} columns; split it into linked tables of at most {MAX_COLS}")
                for k, row in enumerate(b.get("rows") or [], 1):
                    if len(row) != len(cols):
                        errs.append(f"{where}: row {k} has {len(row)} cells for {len(cols)} columns")
                    for c in row:
                        if isinstance(c, dict) and c.get("space") and c["space"] not in PALETTE["culture"]:
                            errs.append(f"{where}: unknown story space '{c['space']}'")
                w = b.get("widths")
                if w and len(w) != len(cols):
                    errs.append(f"{where}: widths has {len(w)} values for {len(cols)} columns")
            elif t == "map":
                try:
                    check_axes(b.get("spec") or {})
                    load(b.get("spec") or {})
                except SystemExit as e:
                    errs.append(f"{where}: {e}")
            elif t in ("bullets", "numbered", "labeled") and not b.get("items"):
                errs.append(f"{where}: no items")
            elif t in ("paragraph", "key") and not str(b.get("text", "")).strip():
                errs.append(f"{where}: no text")
    return errs


# ---------------------------------------------------------------- XML helpers

def x(s) -> str:
    return html.escape(str(s), quote=True)


def runs(text: str, bold=False, italic=False, color=None, size=None) -> str:
    """Runs for text, with marker glyphs set in a symbol face so they always draw."""
    out = []
    for part in re.split(f"([{MARKERS}])", str(text)):
        if not part:
            continue
        props = []
        if part in MARKERS:
            props.append(f'<w:rFonts w:ascii="{SYMBOL_FONT}" w:hAnsi="{SYMBOL_FONT}" w:cs="{SYMBOL_FONT}"/>')
        if bold:
            props.append("<w:b/>")
        if italic:
            props.append("<w:i/>")
        if color:
            props.append(f'<w:color w:val="{color}"/>')
        if size:
            props.append(f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>')
        rpr = f"<w:rPr>{''.join(props)}</w:rPr>" if props else ""
        out.append(f'<w:r>{rpr}<w:t xml:space="preserve">{x(part)}</w:t></w:r>')
    return "".join(out)


def para(content: str, style: str | None = None, extra_ppr: str = "") -> str:
    ppr = (f'<w:pStyle w:val="{style}"/>' if style else "") + extra_ppr
    return f"<w:p>{'<w:pPr>' + ppr + '</w:pPr>' if ppr else ''}{content}</w:p>"


def keep(xml: str) -> str:
    """Add keepNext to every paragraph in a row so a short table stays on one page."""
    return xml.replace("<w:p><w:pPr>", "<w:p><w:pPr><w:keepNext/>").replace("<w:p><w:r>", "<w:p><w:pPr><w:keepNext/></w:pPr><w:r>")


def fix_keep_order(xml: str) -> str:
    # keepNext must follow pStyle inside pPr
    return re.sub(r'<w:pPr><w:keepNext/>(<w:pStyle w:val="[^"]+"/>)', r'<w:pPr>\1<w:keepNext/>', xml)


# Axis arrows that every text face carries (◀ ▶ ▲ ▼ fall back to emoji faces in some renderers)
DOC_ARROWS = {"▲": "↑", "▼": "↓", "◀": "←", "▶": "→"}


def doc_arrows(text: str) -> str:
    for a, b in DOC_ARROWS.items():
        text = text.replace(a, b)
    return text


def list_para(text: str, num_id: int, style: str = "ListParagraph", keep_next=False) -> str:
    extra = '<w:keepNext/>' if keep_next else ''
    return para(runs(text), style, f'{extra}<w:numPr><w:ilvl w:val="0"/><w:numId w:val="{num_id}"/></w:numPr>')


# ---------------------------------------------------------------- builder

class Doc:
    def __init__(self):
        self.body: list[str] = []
        self.num_ids: list[int] = [1]  # 1 = bullets; numbered lists get fresh ids

    def new_numbered(self) -> int:
        nid = max(self.num_ids) + 1
        self.num_ids.append(nid)
        return nid

    # tables -------------------------------------------------------------
    def table(self, columns, rows, widths=None, key=None):
        n = len(columns)
        rel = widths or [1] * n
        total = sum(rel)
        dxa = [int(CONTENT_W * r / total) for r in rel]
        dxa[-1] += CONTENT_W - sum(dxa)
        if key:
            self.body.append(para(runs(key), "Key"))
        grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in dxa)

        def tc(content, w, fill=None):
            shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ""
            return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shd}</w:tcPr>{content}</w:tc>'

        head = "".join(tc(para(runs(c, bold=True), "TableText"), dxa[i], HEAD_FILL) for i, c in enumerate(columns))
        out = [f'<w:tbl><w:tblPr><w:tblStyle w:val="NotebookTable"/><w:tblW w:w="{CONTENT_W}" w:type="dxa"/>'
               f'<w:tblLayout w:type="fixed"/><w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" '
               f'w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr><w:tblGrid>{grid}</w:tblGrid>',
               fix_keep_order(keep(f'<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>{head}</w:tr>'))]
        keep_together = len(rows) <= KEEP_TOGETHER_ROWS
        for r_i, row in enumerate(rows):
            cells = []
            for i, c in enumerate(row):
                fill = None
                if isinstance(c, dict) and c.get("space"):
                    fill = PALETTE["culture"][c["space"]][1].lstrip("#")
                cells.append(tc(para(runs(cell_text(c)), "TableText"), dxa[i], fill))
            tr = f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{"".join(cells)}</w:tr>'
            if keep_together and r_i < len(rows) - 1:
                tr = fix_keep_order(keep(tr))
            out.append(tr)
        out.append("</w:tbl>")
        self.body.append("".join(out))
        self.body.append(para("", "AfterTable"))

    def map(self, spec):
        key, m, cells, by_coord = load(spec)
        status = spec.get("status", {}) or {}
        if spec.get("key"):
            self.body.append(para(runs(spec["key"]), "Key"))
        widths = [1720, (CONTENT_W - 1720) // 2, CONTENT_W - 1720 - (CONTENT_W - 1720) // 2]
        grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
        top, bottom = row_heads(key, m)

        def tc(content, w, fill=None, valign="top"):
            shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>' if fill else ""
            return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shd}<w:vAlign w:val="{valign}"/></w:tcPr>'
                    f'{content}</w:tc>')

        def axis(text):
            parts = doc_arrows(str(text)).replace(" (", "\n(").split("\n")
            return "".join(para(runs(p.upper(), bold=True, color=MUTED, size=17), "MapAxis") for p in parts)

        def cell(coord):
            _, ckey, label = by_coord[coord]
            _, fill, headc = PALETTE[key][ckey]
            body = [para(runs(label.upper(), bold=True, color=headc.lstrip("#"), size=22), "MapLabel")]
            if key == "culture" and spec.get("show_archetypes"):
                body.append(para(runs(", ".join(ARCHETYPES[ckey]), italic=True, color=MUTED, size=18), "MapNote"))
            items = filled(ckey, cells)
            if items:
                body += [list_para(t, 1, "MapItem") for t in items]
            else:
                body.append(para(runs(empty_text(ckey, cells, status), italic=True, color=MUTED, size=18), "MapNote"))
            return tc("".join(body), widths[1], fill.lstrip("#"))

        left = f"◀ {m['x_left']}" if m["x_left"] else ""
        right = f"{m['x_right']} ▶" if m["x_right"] else ""
        rows = [
            f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(para("", "MapAxis"), widths[0])}'
            f'{tc(axis(left), widths[1], valign="bottom")}{tc(axis(right), widths[2], valign="bottom")}</w:tr>',
            f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(axis(top), widths[0], valign="center")}{cell("TL")}{cell("TR")}</w:tr>',
            f'<w:tr><w:trPr><w:cantSplit/></w:trPr>{tc(axis(bottom), widths[0], valign="center")}{cell("BL")}{cell("BR")}</w:tr>',
        ]
        rows = [fix_keep_order(keep(r)) for r in rows[:2]] + rows[2:]  # the map never splits
        borders = ('<w:tblBorders><w:insideH w:val="single" w:sz="18" w:space="0" w:color="FFFFFF"/>'
                   '<w:insideV w:val="single" w:sz="18" w:space="0" w:color="FFFFFF"/></w:tblBorders>')
        self.body.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="{CONTENT_W}" w:type="dxa"/>{borders}<w:tblLayout w:type="fixed"/>'
            f'<w:tblCellMar><w:top w:w="100" w:type="dxa"/><w:left w:w="140" w:type="dxa"/>'
            f'<w:bottom w:w="100" w:type="dxa"/><w:right w:w="140" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            f'<w:tblGrid>{grid}</w:tblGrid>{"".join(rows)}</w:tbl>')
        if key == "greimas":
            self.body.append(para(runs(GREIMAS_NOTE, italic=True, color=MUTED, size=18), "Key"))
        if spec.get("footer"):
            self.body.append(para(runs(spec["footer"], italic=True, color=MUTED, size=18), "Key"))
        self.body.append(para("", "AfterTable"))

    # blocks ---------------------------------------------------------------
    def block(self, b):
        t = b["type"]
        if t == "paragraph":
            lead = runs(b["label"] + ": ", bold=True) if b.get("label") else ""
            self.body.append(para(lead + runs(b["text"])))
        elif t == "key":
            self.body.append(para(runs(b["text"]), "Key"))
        elif t == "bullets":
            self.body += [list_para(i, 1) for i in b["items"]]
        elif t == "numbered":
            nid = self.new_numbered()
            self.body += [list_para(i, nid) for i in b["items"]]
        elif t == "labeled":
            for label, text in b["items"]:
                self.body.append(para(runs(f"{label}: ", bold=True) + runs(text), "Labeled"))
        elif t == "table":
            self.table(b["columns"], b.get("rows") or [], b.get("widths"), b.get("key"))
        elif t == "map":
            self.map(b["spec"])

    def build(self, spec):
        self.body.append(para(runs(spec["title"]), "Title"))
        meta = [spec["scope"], f"As of {spec['as_of']}"]
        if spec.get("author"):
            meta.append(f"Prepared by {spec['author']}")
        for line in meta:
            self.body.append(para(runs(line), "Subtitle"))
        if spec.get("status_note"):
            self.body.append(para(runs(spec["status_note"], italic=True), "Subtitle"))
        self.body.append(para("", "TitleRule"))
        for s in spec["sections"]:
            lvl = 2 if s.get("level") == 2 else 1
            self.body.append(para(runs(s["heading"]), f"Heading{lvl}"))
            for b in s["blocks"]:
                self.block(b)


# ---------------------------------------------------------------- package parts

def styles_xml() -> str:
    def st(sid, name, ppr="", rpr="", based="Normal", kind="paragraph", extra=""):
        b = f'<w:basedOn w:val="{based}"/>' if based else ""
        return (f'<w:style w:type="{kind}" w:customStyle="1" w:styleId="{sid}"><w:name w:val="{name}"/>{b}'
                f'{extra}<w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>')

    font = f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:eastAsia="{FONT}" w:cs="{FONT}"/>'
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f'<w:docDefaults><w:rPrDefault><w:rPr>{font}<w:color w:val="{INK}"/><w:sz w:val="22"/><w:szCs w:val="22"/>'
        '<w:lang w:val="en-US"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr>'
        '<w:spacing w:after="140" w:line="288" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
        f'<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
        f'<w:pPr><w:spacing w:after="140" w:line="288" w:lineRule="auto"/></w:pPr><w:rPr>{font}</w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/>'
        '<w:next w:val="Subtitle"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="120" w:line="240" w:lineRule="auto"/></w:pPr>'
        f'<w:rPr>{font}<w:b/><w:sz w:val="48"/><w:szCs w:val="48"/></w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/>'
        '<w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="40"/></w:pPr>'
        f'<w:rPr>{font}<w:color w:val="{MUTED}"/><w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/>'
        '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="420" w:after="140"/>'
        '<w:outlineLvl w:val="0"/></w:pPr>'
        f'<w:rPr>{font}<w:b/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr></w:style>'
        '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/>'
        '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="280" w:after="100"/>'
        '<w:outlineLvl w:val="1"/></w:pPr>'
        f'<w:rPr>{font}<w:b/><w:sz w:val="26"/><w:szCs w:val="26"/></w:rPr></w:style>'
        + st("TitleRule", "Title rule", f'<w:pBdr><w:bottom w:val="single" w:sz="12" w:space="1" w:color="{INK}"/></w:pBdr>'
             '<w:spacing w:before="120" w:after="240"/>', '<w:sz w:val="8"/>')
        + st("Key", "Key line", '<w:keepNext/><w:spacing w:before="60" w:after="80" w:line="240" w:lineRule="auto"/>',
             f'<w:i/><w:color w:val="{MUTED}"/><w:sz w:val="18"/><w:szCs w:val="18"/>')
        + st("TableText", "Table text", '<w:spacing w:before="0" w:after="0" w:line="252" w:lineRule="auto"/>',
             '<w:sz w:val="19"/><w:szCs w:val="19"/>')
        + st("AfterTable", "After table", '<w:spacing w:before="0" w:after="120" w:line="240" w:lineRule="auto"/>',
             '<w:sz w:val="12"/>')
        + st("ListParagraph", "List paragraph", '<w:spacing w:after="80"/><w:ind w:left="360" w:hanging="260"/>')
        + st("Labeled", "Labeled line", '<w:spacing w:after="80"/>')
        + st("MapAxis", "Map axis", '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/>',
             '<w:sz w:val="17"/>')
        + st("MapLabel", "Map label", '<w:keepNext/><w:spacing w:before="0" w:after="20"/>')
        + st("MapNote", "Map note", '<w:spacing w:before="0" w:after="40" w:line="252" w:lineRule="auto"/>',
             '<w:sz w:val="18"/>')
        + st("MapItem", "Map item", '<w:spacing w:before="0" w:after="40" w:line="252" w:lineRule="auto"/>'
             '<w:ind w:left="260" w:hanging="200"/>', '<w:sz w:val="19"/><w:szCs w:val="19"/>')
        + st("Footer", "footer", '<w:spacing w:after="0"/><w:jc w:val="left"/>',
             f'<w:color w:val="{MUTED}"/><w:sz w:val="16"/><w:szCs w:val="16"/>')
        + '<w:style w:type="table" w:customStyle="1" w:styleId="NotebookTable"><w:name w:val="Notebook table"/>'
        '<w:tblPr><w:tblBorders>'
        + "".join(f'<w:{e} w:val="single" w:sz="4" w:space="0" w:color="{RULE}"/>'
                  for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
        + '</w:tblBorders><w:tblCellMar><w:top w:w="70" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
        '<w:bottom w:w="70" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
        '</w:styles>'
    )


def numbering_xml(num_ids: list[int]) -> str:
    bullet = ('<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="singleLevel"/>'
              '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/>'
              '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="260"/></w:pPr>'
              f'<w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}"/></w:rPr></w:lvl></w:abstractNum>')
    dec = ('<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="singleLevel"/>'
           '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/>'
           '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="360" w:hanging="300"/></w:pPr></w:lvl></w:abstractNum>')
    nums = ['<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>']
    for nid in num_ids[1:]:
        nums.append(f'<w:num w:numId="{nid}"><w:abstractNumId w:val="1"/>'
                    '<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            f'{bullet}{dec}{"".join(nums)}</w:numbering>')


W_NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')


def document_xml(body: list[str]) -> str:
    sect = (f'<w:sectPr><w:footerReference w:type="default" r:id="rIdFooter1"/>'
            f'<w:pgSz w:w="{PAGE_W}" w:h="{PAGE_H}"/>'
            f'<w:pgMar w:top="{MARGIN}" w:right="{MARGIN}" w:bottom="{MARGIN}" w:left="{MARGIN}" '
            'w:header="720" w:footer="720" w:gutter="0"/></w:sectPr>')
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {W_NS}><w:body>'
            f'{"".join(body)}{sect}</w:body></w:document>')


def footer_xml(title: str) -> str:
    fld = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
           '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>')
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr {W_NS}>'
            f'<w:p><w:pPr><w:pStyle w:val="Footer"/></w:pPr>{runs(title + " · working notebook · page ")}{fld}</w:p></w:ftr>')


def write_docx(spec: dict, dest: pathlib.Path) -> None:
    d = Doc()
    d.build(spec)
    now = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = {
        "[Content_Types].xml": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
            '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
            '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
            '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
            '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
            '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
            '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
            '</Types>'),
        "_rels/.rels": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
            '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
            '</Relationships>'),
        "word/_rels/document.xml.rels": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
            '<Relationship Id="rIdNumbering" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
            '<Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
            '<Relationship Id="rIdFooter1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
            '</Relationships>'),
        "word/document.xml": document_xml(d.body),
        "word/styles.xml": styles_xml(),
        "word/numbering.xml": numbering_xml(d.num_ids),
        "word/settings.xml": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:defaultTabStop w:val="720"/><w:characterSpacingControl w:val="doNotCompress"/>'
            '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
            '</w:settings>'),
        "word/footer1.xml": footer_xml(spec["title"]),
        "docProps/core.xml": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f'<dc:title>{x(spec["title"])}</dc:title><dc:creator>{x(spec.get("author") or "Research notebook")}</dc:creator>'
            f'<dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created>'
            f'<dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified></cp:coreProperties>'),
        "docProps/app.xml": (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
            '<Application>build_notebook_docx.py</Application></Properties>'),
    }
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:  # files only, no folder entries
        for name, data in parts.items():
            z.writestr(name, data)


# ---------------------------------------------------------------- markdown fallback

def md_cell(s) -> str:
    return cell_text(s).replace("|", "/").replace("\n", " ")


def to_markdown(spec: dict) -> str:
    out = [f"# {spec['title']}", "", spec["scope"], f"As of {spec['as_of']}"]
    if spec.get("author"):
        out.append(f"Prepared by {spec['author']}")
    if spec.get("status_note"):
        out.append(f"*{spec['status_note']}*")
    for s in spec["sections"]:
        out += ["", ("### " if s.get("level") == 2 else "## ") + s["heading"], ""]
        for b in s["blocks"]:
            t = b["type"]
            if t == "paragraph":
                out.append((f"**{b['label']}:** " if b.get("label") else "") + b["text"])
                out.append("")
            elif t == "key":
                out += [f"*{b['text']}*", ""]
            elif t == "bullets":
                out += [f"- {i}" for i in b["items"]] + [""]
            elif t == "numbered":
                out += [f"{n}. {i}" for n, i in enumerate(b["items"], 1)] + [""]
            elif t == "labeled":
                out += [f"- **{lab}:** {txt}" for lab, txt in b["items"]] + [""]
            elif t == "table":
                if b.get("key"):
                    out += [f"*{b['key']}*", ""]
                out.append("| " + " | ".join(md_cell(c) for c in b["columns"]) + " |")
                out.append("| " + " | ".join("---" for _ in b["columns"]) + " |")
                out += ["| " + " | ".join(md_cell(c) for c in r) + " |" for r in b.get("rows") or []]
                out.append("")
            elif t == "map":
                spec_m = dict(b["spec"])
                spec_m.pop("title", None)
                spec_m.pop("subtitle", None)
                md = render_md(spec_m).splitlines()
                out += [line for line in md if line.strip() and not line.startswith("**")] + [""]
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("--out", help="destination .docx")
    ap.add_argument("--markdown", action="store_true", help="print the copy-ready chat version")
    ap.add_argument("--check", action="store_true", help="validate the spec and exit")
    args = ap.parse_args()
    spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
    errs = validate(spec)
    if errs:
        print("NOTEBOOK SPEC: FAIL")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    if args.check:
        print("NOTEBOOK SPEC: PASS")
        return
    if args.markdown:
        sys.stdout.write(to_markdown(spec))
        return
    if not args.out:
        ap.error("--out is required unless --markdown or --check is given")
    write_docx(spec, pathlib.Path(args.out))
    print(f"{args.out} written. Open it (or render it to PDF) and look at it before handing it over.")


if __name__ == "__main__":
    main()
