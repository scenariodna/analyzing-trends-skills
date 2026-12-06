#!/usr/bin/env python3
"""Checks the Google Docs semester-notebook builder. Run: python3 test_build_notebook_gdoc.py

Google's API is not reachable from a test, so this file carries a small model of how a
Google Doc tab is indexed (UTF-16 positions, paragraphs ending in newlines, tables as
start, row and cell markers) and applies the builder's requests to it. The model copies
two behaviours seen in live documents: insertTable puts a new, unstyled newline in front
of the table, so the paragraph above it loses its heading style; and a paragraph-style
range that starts exactly at a table's first index also restyles the paragraph above it.
The builder must survive both.
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_notebook_gdoc as g  # noqa: E402
from render_map import ARCHETYPES  # noqa: E402
from render_map_table import PALETTE  # noqa: E402

FAILS: list[str] = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)


# ------------------------------------------------------------------ the model
class Doc:
    """One tab. Tokens: ['sb'], ['ch', char, para_style, text_style], ['ts', id], ['row'],
    ['cell', id, r, c], ['te', id]. Each token is one index; a non-BMP character would be two,
    and the builder never emits one (checked below)."""

    def __init__(self):
        self.t = [["sb"], ["ch", "\n", "NORMAL_TEXT", {}]]
        self.tables = {}
        self.n = 0

    def tok(self, i):
        if not 0 <= i < len(self.t):
            raise AssertionError(f"index {i} outside the tab (length {len(self.t)})")
        return self.t[i]

    def para_bounds(self):
        out, start = [], None
        for i, tk in enumerate(self.t):
            if tk[0] == "ch":
                if start is None:
                    start = i
                if tk[1] == "\n":
                    out.append((start, i + 1))
                    start = None
            else:
                start = None
        return out

    def apply(self, rq):
        (kind, body), = rq.items()
        getattr(self, kind)(body)

    def insertText(self, b):
        i, text = b["location"]["index"], b["text"]
        if i == 0 or self.tok(i)[0] != "ch":
            raise AssertionError(f"insertText at {i} is not inside a paragraph")
        style = next(tk[2] for tk in self.t[i:] if tk[0] == "ch" and tk[1] == "\n")
        new = [["ch", ch, style if ch == "\n" else None, {}] for ch in text]
        self.t[i:i] = new

    def insertTable(self, b):
        i, R, C = b["location"]["index"], b["rows"], b["columns"]
        if i == 0 or self.tok(i)[0] != "ch":
            raise AssertionError(f"insertTable at {i} is not inside a paragraph")
        self.n += 1
        tid = self.n
        toks = [["ch", "\n", "NORMAL_TEXT", {}], ["ts", tid]]
        for r in range(R):
            toks.append(["row"])
            for c in range(C):
                toks += [["cell", tid, r, c], ["ch", "\n", "NORMAL_TEXT", {}]]
        toks.append(["te", tid])
        self.t[i:i] = toks
        self.tables[tid] = {"fills": {}, "pinned": 0, "widths": {}, "R": R, "C": C}

    def table_at(self, i):
        tk = self.tok(i)
        if tk[0] != "ts":
            raise AssertionError(f"index {i} is not the start of a table")
        return self.tables[tk[1]]

    def updateParagraphStyle(self, b):
        a, e = b["range"]["startIndex"], b["range"]["endIndex"]
        hit = [(s, f) for s, f in self.para_bounds() if s < e and f > a]
        if self.tok(a)[0] == "ts":  # live quirk: also the paragraph above the table
            hit += [(s, f) for s, f in self.para_bounds() if f == a]
        ps = b["paragraphStyle"]
        for s, f in hit:
            if "namedStyleType" in ps:
                self.t[f - 1][2] = ps["namedStyleType"]
                for tk in self.t[s:f - 1]:  # live behaviour: a named style clears text formatting
                    tk[3] = {}

    def updateTextStyle(self, b):
        a, e = b["range"]["startIndex"], b["range"]["endIndex"]
        if a >= e:
            raise AssertionError(f"empty text-style range {a}-{e}")
        for i in range(a, e):
            tk = self.tok(i)
            if tk[0] == "ch":
                for f in b["fields"].split(","):
                    if f in b["textStyle"]:
                        tk[3][f] = b["textStyle"][f]
                    else:
                        tk[3].pop(f, None)

    def updateTableCellStyle(self, b):
        loc = b["tableRange"]["tableCellLocation"]
        t = self.table_at(loc["tableStartLocation"]["index"])
        t["fills"][(loc["rowIndex"], loc["columnIndex"])] = b["tableCellStyle"]["backgroundColor"]["color"]["rgbColor"]

    def updateTableColumnProperties(self, b):
        t = self.table_at(b["tableStartLocation"]["index"])
        for c in b["columnIndices"]:
            t["widths"][c] = b["tableColumnProperties"]["width"]["magnitude"]

    def pinTableHeaderRows(self, b):
        self.table_at(b["tableStartLocation"]["index"])["pinned"] = b["pinnedHeaderRowsCount"]

    def deleteContentRange(self, b):
        a, e = b["range"]["startIndex"], b["range"]["endIndex"]
        del self.t[a:e]

    # read back -------------------------------------------------------------------
    def blocks(self):
        """[('p', style, text, chars)] and [('table', id, grid of cell texts, fills)] in order."""
        out, i = [], 1
        while i < len(self.t):
            tk = self.t[i]
            if tk[0] == "ch":
                j = i
                while self.t[j][1] != "\n":
                    j += 1
                out.append(("p", self.t[j][2], "".join(x[1] for x in self.t[i:j]), self.t[i:j]))
                i = j + 1
            elif tk[0] == "ts":
                tid, grid, cur, chars = tk[1], {}, None, {}
                i += 1
                while self.t[i][0] != "te":
                    x = self.t[i]
                    if x[0] == "cell":
                        cur = (x[2], x[3])
                        grid[cur], chars[cur] = "", []
                    elif x[0] == "ch":
                        grid[cur] += x[1]
                        chars[cur].append(x)
                    i += 1
                R, C = self.tables[tid]["R"], self.tables[tid]["C"]
                rows = [[grid[(r, c)].rstrip("\n") for c in range(C)] for r in range(R)]
                out.append(("table", tid, rows, self.tables[tid], chars))
                i += 1
            else:
                raise AssertionError(f"unexpected token {tk} at {i}")
        return out


def run(requests, docs=None):
    docs = docs if docs is not None else {}
    for rq in requests:
        (_, body), = rq.items()
        tab = json.dumps(body).split('"tabId": "')
        tid = tab[1].split('"')[0] if len(tab) > 1 else None
        check(tid is not None, f"request without a tabId: {str(rq)[:80]}")
        docs.setdefault(tid, Doc()).apply(rq)
    return docs


def hexof(rgbc):
    return "#%02X%02X%02X" % tuple(round(rgbc.get(k, 0) * 255) for k in ("red", "green", "blue"))


# ------------------------------------------------------------------ fixtures
IDS = {"Overview": "t.0", "Workshop Primer": "t.pr", "Structured Foresight": "t.sf",
       "Language & Meaning": "t.lm", "Narrative Systems": "t.ns", "Speculative Futures": "t.spf",
       "Final Project": "t.fp"}
JOHARI = {"map": "johari", "cells": {"open": ["● Resale is cheaper than new", "◐ Students list to fund new"],
                                     "blind": ["◐ Supply depends on fast fashion"],
                                     "hidden": ["● Sellers do not disclose thrift flipping"]},
          "status": {"unknown": {"status": "open", "question": "whether resale volume holds"}}}
CULTURE = {"map": "culture", "show_archetypes": True, "storyengine_material": True,
           "cells": {"residual": ["StoryEngine: thrift as charity"], "dominant": ["◐ Platform resale as smart shopping"],
                     "emergent": ["◐ Repair as personal style"]},
           "status": {"disruptive": {"status": "searched", "terms": "no-buy challenges"}}}
TABLE = [["ID", "Quadrant", "Evidence", "Source", "Status"],
         ["J1", "Open", "Price gap", "[sample] price check", "Sourced"],
         ["J2", "Blind", "Share from fast fashion", "Not yet searched", "Working"]]


def spec_week(n, extra_overview="Now: line"):
    return {"tab_ids": IDS, "tabs": [
        {"tab": "Overview", "blocks": [{"h": 2, "text": f"Week {n} · Structured Foresight"},
                                       {"p": extra_overview, "label": "Now"}]},
        {"tab": "Structured Foresight", "blocks": [
            {"h": 1, "text": f"Week {n} · Johari Window Dynamics"},
            {"meta": "Feb 9 · Structured Foresight Workshop"},
            {"p": "What do buyers know?", "label": "Question"},
            {"h": 3, "text": "Johari Window"},
            {"map": JOHARI},
            {"h": 3, "text": "Evidence"},
            {"table": TABLE, "widths": [30, 70, 180, 118, 70]},
            {"h": 3, "text": "Working hypothesis"},
            {"p": "Save money and show taste.", "label": "After"}]},
        {"tab": "Narrative Systems", "blocks": [
            {"h": 1, "text": f"Week {n} · Culture Map"},
            {"h": 3, "text": "Culture Map"},
            {"map": CULTURE},
            {"p": "Find one source.", "label": "Next move"}]}]}


# ------------------------------------------------------------------ tests
def test_entry_structure():
    docs = run(g.add_requests(spec_week(4)))
    sf = docs["t.sf"].blocks()
    paras = [(b[1], b[2]) for b in sf if b[0] == "p" and b[2]]
    check(paras[0] == ("HEADING_1", "Week 4 · Johari Window Dynamics"), f"entry does not open with its H1: {paras[:1]}")
    heads = {t: s for s, t in paras}
    for h in ("Johari Window", "Evidence", "Working hypothesis"):
        check(heads.get(h) == "HEADING_3", f"'{h}' should stay HEADING_3, is {heads.get(h)}")
    check(heads.get("Question: What do buyers know?") == "NORMAL_TEXT", "body text styled wrongly")
    tables = [b for b in sf if b[0] == "table"]
    check(len(tables) == 2, f"expected the map and the evidence table, got {len(tables)} tables")
    jm, ev = tables
    rows = jm[2]
    check(rows[0][1].startswith("← KNOWN TO SELF") and rows[0][2].startswith("NOT KNOWN TO SELF"), f"Johari columns wrong: {rows[0]}")
    check(rows[1][0].startswith("↑ KNOWN TO OTHERS") and rows[2][0].startswith("↓ NOT KNOWN TO OTHERS"), f"Johari rows wrong: {rows[1][0]} / {rows[2][0]}")
    for (r, c), key, label in (((1, 1), "open", "OPEN / ARENA"), ((1, 2), "blind", "BLIND / BLINDSPOT"),
                               ((2, 1), "hidden", "HIDDEN / FACADE"), ((2, 2), "unknown", "UNKNOWN")):
        check(rows[r][c].split("\n")[0] == label, f"Johari cell {r},{c} should be {label}: {rows[r][c][:30]}")
        check(hexof(jm[3]["fills"][(r, c)]) == PALETTE["johari"][key][1], f"Johari fill wrong at {r},{c}")
    check("Left open: whether resale volume holds." in rows[2][2], f"empty-cell status missing: {rows[2][2]}")
    check(ev[2][0] == TABLE[0] and ev[2][2] == TABLE[2], f"evidence table text wrong: {ev[2]}")
    check(ev[3]["pinned"] == 1 and ev[3]["widths"] == {0: 30, 1: 70, 2: 180, 3: 118, 4: 70}, "evidence table pin or widths missing")
    check(all(ch[3].get("bold") for ch in ev[4][(0, 2)] if ch[1] != "\n"), "evidence header row not bold")
    check(not any(ch[3].get("bold") for ch in ev[4][(1, 2)]), "evidence body cell is bold")


def test_culture_map():
    docs = run(g.add_requests(spec_week(8)))
    t = [b for b in docs["t.ns"].blocks() if b[0] == "table"][0]
    rows = t[2]
    check(rows[0][1] == "← ANALYTIC" and rows[0][2] == "EXPRESSIVE →", f"culture axes wrong: {rows[0]}")
    check(rows[1][0] == "↑ STATIC (MAINSTREAM)" and rows[2][0] == "↓ PROGRESSIVE (SUBCULTURE)", f"culture rows wrong: {rows[1][0]}")
    for (r, c), key in (((1, 1), "residual"), ((1, 2), "dominant"), ((2, 1), "disruptive"), ((2, 2), "emergent")):
        lines = rows[r][c].split("\n")
        check(lines[0] == key.upper(), f"culture cell {r},{c} should be {key.upper()}: {lines[0]}")
        check(lines[1] == ", ".join(ARCHETYPES[key]), f"{key} archetypes not from the locked list: {lines[1]}")
        check(hexof(t[3]["fills"][(r, c)]) == PALETTE["culture"][key][1], f"culture fill wrong for {key}")
        label_chars = t[4][(r, c)][:len(lines[0])]
        check(all(ch[3].get("bold") for ch in label_chars), f"{key} label not bold")
        check(hexof(label_chars[0][3]["foregroundColor"]["color"]["rgbColor"]) == PALETTE["culture"][key][2], f"{key} label color wrong")
    check("Searched: no-buy challenges. Nothing placed." in rows[2][1], f"searched status wrong: {rows[2][1]}")
    paras = [b for b in docs["t.ns"].blocks() if b[0] == "p" and b[2]]
    check(paras[2][2].startswith("Key: Residual blue, Dominant red, Disruptive green, Emergent purple."), f"default key wrong: {paras[2][2]}")
    check(paras[1][1] == "HEADING_3" and paras[1][2] == "Culture Map", "heading above the key changed")
    key_chars = [ch for ch in paras[2][3] if ch[1] != "\n"]
    check(all(ch[3].get("italic") and ch[3].get("fontSize", {}).get("magnitude") == 9 for ch in key_chars),
          "the map key lost its small italic style when the map was inserted")
    marker = [ch for ch in key_chars if ch[1] == "◐"]
    check(marker and marker[0][3].get("weightedFontFamily", {}).get("fontFamily") == g.SYMBOL_FONT,
          "the key's ◐ lost its symbol font when the map was inserted")


def test_markers_get_symbol_font():
    docs = run(g.add_requests(spec_week(4)))
    found = 0
    for b in docs["t.sf"].blocks():
        chars = b[3] if b[0] == "p" else [x for v in b[4].values() for x in v]
        for ch in chars:
            if ch[1] in g.MARKERS:
                found += 1
                check(ch[3].get("weightedFontFamily", {}).get("fontFamily") == g.SYMBOL_FONT, "a marker kept the text font")
    check(found >= 6, f"expected markers in the key and cells, found {found}")


def test_newest_first():
    docs = run(g.add_requests(spec_week(4, "first")))
    run(g.add_requests(spec_week(6, "second")), docs)
    ov = [b[2] for b in docs["t.0"].blocks() if b[0] == "p" and b[2]]
    check(ov[:4] == ["Week 6 · Structured Foresight", "Now: second", "Week 4 · Structured Foresight", "Now: first"],
          f"Overview not newest first: {ov[:4]}")
    sf = docs["t.sf"].blocks()
    h1 = [b[2] for b in sf if b[0] == "p" and b[1] == "HEADING_1"]
    check(h1 == ["Week 6 · Johari Window Dynamics", "Week 4 · Johari Window Dynamics"], f"entries out of order: {h1}")
    check(sum(1 for b in sf if b[0] == "table") == 4, "older entry's tables were disturbed")
    styles = {b[2]: b[1] for b in sf if b[0] == "p"}
    check(styles.get("Evidence") == "HEADING_3", "a heading lost its style after the second entry")


def test_on_top_of_about():
    docs = run(g.setup_about("https://docs.google.com/document/d/X/edit", {t: IDS[t] for t in g.TABS[1:]}))
    run(g.add_requests(spec_week(2)), docs)
    ov = [b for b in docs["t.0"].blocks() if b[0] == "p" and b[2]]
    check(ov[0][2] == "Week 2 · Structured Foresight", "status entry did not go above About")
    about = [b for b in ov if b[2] == "About this notebook"]
    check(about and about[0][1] == "HEADING_2", "About heading lost")
    ids_line = [b[2] for b in ov if b[2].startswith("Tab IDs for Claude:")]
    check(ids_line and "Structured Foresight t.sf" in ids_line[0] and "Overview t.0" in ids_line[0], f"tab IDs line wrong: {ids_line}")


def test_setup_tabs():
    req = g.setup_tabs()
    check(req[0]["updateDocumentTabProperties"]["tabProperties"] == {"tabId": "t.0", "title": "Overview"}, "first tab not renamed")
    check([r["addDocumentTab"]["tabProperties"]["title"] for r in req[1:]] == g.TABS[1:], "tabs missing or out of order")
    try:
        g.setup_about("u", {"Workshop Primer": "t.1"})
        check(False, "setup-about accepted missing tab IDs")
    except SystemExit:
        pass


def test_validation():
    bad = {"tab_ids": IDS, "tabs": [
        {"tab": "Structured Foresight", "blocks": [{"table": TABLE}]},
        {"tab": "Overview", "blocks": [{"h": 1, "text": "x"}, {"table": [["a"] * 6, ["b"] * 6]}]},
        {"tab": "Narrative Systems", "blocks": [{"h": 1, "text": "x"}, {"table": [["a", "b"], ["c"]]}]},
        {"tab": "Final Project", "blocks": [{"h": 1, "text": "x"}, {"map": {"map": "culture", "cells": {"centre": ["x"]}}}]},
        {"tab": "Language & Meaning", "blocks": [{"h": 1, "text": "x"}, {"map": {"map": "culture", "cells": {"residual": ["StoryEngine: x"]}}}]},
        {"tab": "Notes", "tabId": "t.z", "blocks": [{"h": 4, "text": "x"}]},
        {"tab": "Workshop Primer", "blocks": []},
        {"tab": "Speculative Futures", "blocks": [{"h": 1, "text": "x"}, {"map": {"map": "johari",
            "x_left": "Not known to self", "x_right": "Known to self", "cells": {"open": ["x"]}}}]}]}
    errs = "\n".join(g.validate(bad))
    for must in ("must follow a text block", "6 columns", "row 2 has 1 cells", "unknown cell key", "storyengine_material",
                 "not a notebook tab", "heading level", "Workshop Primer: no blocks", "Speculative Futures block 2"):
        check(must in errs, f"validation did not catch: {must}")
    check(g.validate(spec_week(4)) == [], f"a good spec failed validation: {g.validate(spec_week(4))}")


def test_size_budget():
    one = {"tab_ids": IDS, "tabs": spec_week(4)["tabs"][:2]}
    size = len(json.dumps(g.add_requests(one), ensure_ascii=False, separators=(",", ":")))
    check(size < 18000, f"a one-module update is {size} characters; keep it under 18,000")


def test_no_wide_characters():
    req = g.add_requests(spec_week(4)) + g.setup_about("u", {t: IDS[t] for t in g.TABS[1:]})
    text = "".join(r["insertText"]["text"] for r in req if "insertText" in r)
    check(all(ord(ch) < 0x10000 for ch in text), "a character outside the BMP would shift every index after it")


def test_verify():
    spec = spec_week(4)
    good = ("# Overview\n\n## Week 4 · Structured Foresight\n**Now:** Now: line\n\n# Workshop Primer\n\n"
            "# Structured Foresight\n\n# Week 4 · Johari Window Dynamics\n| **OPEN / ARENA** ● Resale is cheaper than new ◐ Students list to fund new "
            "| **BLIND / BLINDSPOT** ◐ Supply depends on fast fashion | **HIDDEN / FACADE** ● Sellers do not disclose thrift flipping | **UNKNOWN** |\n"
            "| ID | Quadrant | Evidence | Source | Status |\n\n# Narrative Systems\n\n# Week 4 · Culture Map\n"
            "RESIDUAL StoryEngine: thrift as charity DOMINANT ◐ Platform resale as smart shopping DISRUPTIVE EMERGENT ◐ Repair as personal style\n")
    check(g.verify(spec, good) == [], f"verify failed a good read: {g.verify(spec, good)}")
    stale = good.replace("# Week 4 · Johari Window Dynamics\n", "# Week 2 · Primer scan\n# Week 4 · Johari Window Dynamics\n")
    check(any("not at the top" in p for p in g.verify(spec, stale)), "verify missed an entry that is not at the top")
    check(any("BLIND / BLINDSPOT" in p for p in g.verify(spec, good.replace("BLIND / BLINDSPOT", "BLIND"))), "verify missed a missing map label")
    wrapped = json.dumps({"fileContent": good})
    check(g.verify(spec, wrapped) == [], "verify did not accept the tool's JSON wrapper")


def test_cli():
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "spec.json"
        p.write_text(json.dumps(spec_week(4)), encoding="utf-8")
        out = subprocess.run([sys.executable, str(HERE / "build_notebook_gdoc.py"), "add", str(p), "--check"],
                             capture_output=True, text=True)
        check(out.returncode == 0 and out.stdout.startswith("SPEC: PASS"), f"--check failed: {out.stdout}{out.stderr}")
        out = subprocess.run([sys.executable, str(HERE / "build_notebook_gdoc.py"), "add", str(p)], capture_output=True, text=True)
        check(out.returncode == 0 and isinstance(json.loads(out.stdout), list), "add did not print a request list")
        out = subprocess.run([sys.executable, str(HERE / "build_notebook_gdoc.py"), "setup-tabs"], capture_output=True, text=True)
        check(len(json.loads(out.stdout)) == 7, "setup-tabs did not print seven requests")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
            except Exception as e:  # noqa: BLE001
                FAILS.append(f"{name} raised {type(e).__name__}: {e}")
    if FAILS:
        print("GOOGLE DOCS NOTEBOOK TESTS: FAIL")
        for f in FAILS:
            print(" -", f)
        sys.exit(1)
    print("GOOGLE DOCS NOTEBOOK TESTS: PASS")
