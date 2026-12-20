#!/usr/bin/env python3
"""Checks the research-notebook builder. Run: python3 test_build_notebook_docx.py

Shared byte-for-byte by StoryEngine Workshop and the Final Futures Project Coach (Visual).
"""

from __future__ import annotations

import pathlib
import re
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_notebook_docx as nb  # noqa: E402

CULTURE = {"map": "culture", "show_archetypes": True, "storyengine_material": True,
           "key": "Key: StoryEngine: from the workshop output · ◐ placed by this session",
           "cells": {"residual": ["StoryEngine: written lending rules"], "dominant": ["◐ repair evenings"],
                     "disruptive": ["StoryEngine: campaign for resident governance"]},
           "status": {"emergent": {"status": "not_addressed", "material": "the StoryEngine output"}}}


def spec(**over) -> dict:
    s = {"title": "Research notebook: test", "scope": "Synthetic test", "as_of": "22 November 2026",
         "sections": [
             {"heading": "Synthesis", "blocks": [{"type": "paragraph", "text": "A short synthesis with ● and ◐ markers."}]},
             {"heading": "Evidence", "blocks": [
                 {"type": "table", "key": "Key: ● sourced · ◐ inference", "columns": ["#", "Item", "Space"],
                  "rows": [["1", "Rules", {"text": "Residual", "space": "residual"}]]}]},
             {"heading": "Map", "blocks": [{"type": "map", "spec": CULTURE}]},
             {"heading": "Hypotheses", "blocks": [{"type": "labeled", "items": [["Falsifier", "One observation"]]}]},
             {"heading": "Next move", "blocks": [{"type": "numbered", "items": ["Do one thing"]},
                                                 {"type": "bullets", "items": ["Note"]}]}]}
    s.update(over)
    return s


def main() -> None:
    assert nb.validate(spec()) == [], nb.validate(spec())
    # refusals: six columns, empty section, missing title, undeclared StoryEngine label, bad story space
    bad_table = spec(sections=[{"heading": "T", "blocks": [{"type": "table", "columns": list("abcdef"),
                                                             "rows": [list("123456")]}]}])
    assert any("6 columns" in e for e in nb.validate(bad_table))
    assert any("empty" in e for e in nb.validate(spec(sections=[{"heading": "Empty", "blocks": []}])))
    assert any("title" in e for e in nb.validate(spec(title="")))
    undeclared = dict(CULTURE, storyengine_material=False)
    assert any("StoryEngine" in e for e in nb.validate(spec(sections=[{"heading": "M", "blocks": [
        {"type": "map", "spec": undeclared}]}])))
    assert any("story space" in e for e in nb.validate(spec(sections=[{"heading": "T", "blocks": [
        {"type": "table", "columns": ["a"], "rows": [[{"text": "x", "space": "contrarian"}]]}]}])))
    # no name gate: author is optional
    assert "author" not in spec() and nb.validate(spec()) == []

    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "nb.docx"
        nb.write_docx(spec(author="Optional Name"), out)
        z = zipfile.ZipFile(out)
        names = z.namelist()
        assert not any(n.endswith("/") for n in names), "no folder entries in the zip"
        assert not any(n.startswith("word/media") for n in names), "no images: text and tables stay editable"
        for n in names:
            ET.fromstring(z.read(n))  # every part is well-formed XML
        doc = z.read("word/document.xml").decode("utf-8")
        styles = z.read("word/styles.xml").decode("utf-8")
        # repeated header rows, rows that do not split, headings kept with next
        assert "<w:tblHeader/>" in doc and "<w:cantSplit/>" in doc
        assert re.search(r'w:styleId="Heading1".*?<w:keepNext/>', styles, re.S)
        # map: canonical order and fixed culture fills, status and archetype drawing order kept
        order = [doc.index(w) for w in ("RESIDUAL", "DOMINANT", "DISRUPTIVE", "EMERGENT")]
        assert order == sorted(order), "map cells out of canonical order"
        fills = [doc.index(f'w:fill="{f}"') for f in ("D6E4F5", "F8D5CF", "D3EBD5", "E2D6F2")]
        assert fills == sorted(fills), "culture fills out of order"
        assert "Not addressed in the StoryEngine output." in doc
        assert doc.index("Everyman, Ruler, Caregiver") < doc.index("Rebel, Sage, Magician")
        # axis arrows use plain text arrows; markers use a symbol face
        assert "← ANALYTIC" in doc and "◀" not in doc
        assert 'w:ascii="Segoe UI Symbol"' in doc
        # optional name shown only when given
        assert "Prepared by Optional Name" in doc
        nb.write_docx(spec(), out)
        assert "Prepared by" not in zipfile.ZipFile(out).read("word/document.xml").decode("utf-8")

    md = nb.to_markdown(spec())
    rows = [l for l in md.splitlines() if l.startswith("|")]
    assert any("◀ Analytic" in r for r in rows)
    culture_rows = [r for r in rows if "RESIDUAL" in r or "DISRUPTIVE" in r]
    assert culture_rows[0].index("RESIDUAL") < culture_rows[0].index("DOMINANT")
    assert culture_rows[1].index("DISRUPTIVE") < culture_rows[1].index("EMERGENT")
    assert all(r.count("|") - 1 <= 5 for r in rows), "markdown tables stay at five columns or fewer"
    print("NOTEBOOK BUILDER TESTS: PASS")


if __name__ == "__main__":
    main()
