# Hosts and rendering

Read this before showing card images, rendering any picture, building a notebook file, or running a script. This is the Claude branch; the ChatGPT branch is maintained separately.

## Files and plans

- Read uploaded workshop output, notes and images directly; never ask the learner to paste a file they attached. Extract a PDF's text before analyzing.
- The analysis always appears in the conversation. A notebook on request adds an entry to the learner's semester notebook in Google Docs, or delivers an editable research notebook of this conversation when Google Docs cannot be edited here (`research-notebook.md`; with a project record, also `project/project-notebook.md`). Plates and one-sheets, made on request, are delivered as PNG files; a map becomes a file only when the learner asks to keep it.
- Lessons and passes need no tool. Search, image search and code execution improve a reply and never condition it. Say in one line what was unavailable and continue.
- The lesson examples and the evidence pass use live web search when the conversation has it, with citations in the host's own format. Without it, use the fallback in `paths.md` (The lesson, Without live search).

## The summary card and maps in the chat

Where the Visualizer is available, the summary card and maps are shown inline from the fixed templates in `visual-templates.md`, after its guidance has been loaded once in the conversation. Where it is not, the markdown versions carry the same content. These are not pictures: never rasterize, upload or save them as files unless the learner asks to keep a map.

## Card images

**With image search:** in Claude an image appears where the search runs, so order matters.

1. Write the path title and the Summary first.
2. Run the image searches directly after the Summary, one per card, all together in card order, with queries of three to six words naming the example and the object ("Patagonia Worn Wear repair truck").
3. Follow the images with one line saying which set belongs to which card (*Images above, in order: card 1, the repair truck · card 3, the store aisle*), then continue with Key data and the cards in the same order.
4. Each card's image line starts with its set (*Image set 1:*) and describes only what the search result shows. When a set does not show the example, say so on that line and use a Look for line instead.
5. In a combined reply, each path's images go under that path's own Summary.
6. Where the host holds back text written before a tool call, send the title and Summary as their own message first, then run the searches, then send the rest.

Never run an image search before the Summary, and never leave images at the top of a reply, cut off from the analysis they belong to.

**No image tool, or no usable image:** replace the image lines with **Look for:** one line saying what to look at in the source. Never describe an image as though it were shown.

**Keep the card, skip the image** when the only image would show a minor or a private person, a film, series, music or licensed sports property, paparazzi or fashion-magazine photography, a reproduction of an artwork, or graphic content. Write "No image shown." and nothing more. Never place a photograph of a public figure in a file the learner keeps.

Claude cannot generate raster images. That affects only the illustrative layer of a plate and the one-sheet hero. A generated image is never shown as a source image.

## Scripts

All scripts are Python. `render_map_table.py`, `render_map.py`, `build_notebook_gdoc.py`, `build_notebook_docx.py`, `render_plate.py` and `check_plate.py` need only the standard library to run; a PNG also needs a rasterizer, and `check_plate.py` needs Pillow. The one-sheet scripts need Pillow. Without code execution, use the text fallback named in each section.

### Map tables

`python3 scripts/render_map_table.py content.json` prints the markdown map with the geometry locked in code. It refuses a wrong cell key or an inverted axis.

Content file:

```json
{
  "map": "culture",
  "show_archetypes": true,
  "storyengine_material": true,
  "cells": {
    "residual": ["StoryEngine: Federal dietary guidelines", "◐ State food laws, 2026: rules"],
    "dominant": ["◐ Label-reading as a household ritual"]
  },
  "status": {
    "disruptive": {"status": "searched", "terms": "MAHA petition, glyphosate dissent"},
    "emergent": {"status": "not_addressed", "material": "the StoryEngine output"}
  }
}
```

Empty-cell status values and the wording they print:

| `status` | Prints | Requires |
| --- | --- | --- |
| `not_addressed` | Not addressed in [material]. | `"material"`: pass "the StoryEngine output"; without it the wording is "the supplied material" |
| `not_analyzed` | Not yet analyzed. | nothing |
| `searched` | Searched: [terms]. Nothing placed. | `"terms"` |
| `open` | Left open: [question]. | `"question"` |
| `target` | Open: [search target]. | `"target"` |
| (none given) | No items placed. | nothing |

The renderer never claims a search happened unless `"terms"` were supplied, and it refuses a cell that has both items and a status. It also refuses an item that starts with `StoryEngine:` unless the content file declares `"storyengine_material": true`, so a learner's own notes are never labeled as StoryEngine output. In 2.6.0-rc.2 the renderer is shared byte-for-byte with the Final Futures Project Coach (Visual); its presentation size widens the row-heading column so the Mainstream and Subculture labels no longer run into the map cells. Pass the real status for every empty cell; the neutral default is a fallback, not an answer. In lessons use `target`, `searched` or `open`; keep `not_addressed` and `not_analyzed` for a learner's own notes in project work, never to present a gap as something StoryEngine missed.

Output modes:

- `--html --out map.html`: a full page.
- `--widget`: compact HTML for the chat's inline visual (the Visualizer): one style block, sentence-case labels, the map's name in the corner cell, about 2 KB. Pass it to the Visualizer unchanged (`visual-templates.md`).
- `--fragment`: the HTML table only, for a file or a plate.
- `--size presentation`: larger type for a 1920 x 1080 plate (item text 22px and up). Use it whenever the fragment goes into a plate. The default `--size chat` is for files and inline visuals.
- `--png map.png`: rasterizes the HTML page. The script checks for a rasterizer first and exits with a plain message when none is found; then deliver the HTML or the markdown table.

`scripts/render_map.py` produces the SVG or `--ascii` version from the same content file, only for a learner who asks for a vector file. It is shared byte-for-byte with StoryEngine Integration and ignores `status`.

### Rasterizing and checking a plate

1. `python3 scripts/render_plate.py --check` reports which rasterizer is available (wkhtmltoimage, or headless Chrome or Chromium). When it reports none, do not promise a PNG: deliver the HTML and say so in one line.
2. `python3 scripts/render_plate.py plate.html --out plate.png` writes a 1920 x 1080 PNG with the first available rasterizer and prints which one it used.
3. `python3 scripts/check_plate.py plate.png` checks the size and looks for ink touching the edges, which usually means clipping or overflow. A failure is a stop: fix the HTML and render again.
4. Open the PNG and look at it before presenting it (in Claude, with the file-reading tool). Check for clipped or overflowing copy, labels too small to read at presentation size, and a hierarchy that carries the argument. A file that exists has not been checked; only the image has.
5. Present the PNG only after steps 3 and 4. When either is skipped because a tool is missing, say which check was not run.

### Plates: `build_map_plate.py`

For a template page as a 16:9 image (page 5 Johari, page 6 or 7 Culture Map) in menu F, or a map plate a learner asks for, add a `"plate"` object to the content file (title of at most 10 words, optional subtitle, at most four notes totalling 120 words or fewer, a source line) and run:

```
python3 scripts/build_map_plate.py plate.json --out plate.html --measure
```

The map comes from `render_map_table.py` at presentation size, so geometry, colors, drawing order and statuses are the same as in the chat. The key prints directly above the map. `--measure` loads the page in headless Chrome or Chromium and reports whether any column runs into the source line or past 1080 px; without Chrome it reports "not run". The script refuses over-long copy instead of shrinking type.

For a plate that is not a single map (a horizon comparison, a concept page), build a fixed 1920 x 1080 HTML page by hand with the same type scale (title about 54px, body no smaller than about 20px), one argument per plate, and short source markers on the image with full notes outside it. Run the anti-dashboard test: if the modules could be reordered or relabeled for another topic without changing the layout, the structure is not carrying the argument.


## Browser automation

Claude in Chrome and the built-in browser run one StoryEngine pass when the learner replies **run** to a Your turn block, under the rules in `workshop-registry.md` (Running StoryEngine for the learner): the learner signs in, one pass at a time, page text in preference to screenshots, no reprint of the response, the one-line receipt before the lesson, the paste route when the pass cannot finish. Claude in Chrome needs a paid Claude plan and Chrome on a desktop or laptop; the built-in browser needs the Claude desktop app open and online. Use the one the learner prefers.

## Documents: the research notebook

`research-notebook.md` sets out what the notebook holds and the medium order: the Google Docs semester notebook when a tool in this conversation can edit a Google Doc (a Drive tool that only searches or reads does not count), otherwise an editable .docx of this conversation, otherwise a copy-ready chat version. Never invent a link, claim an upload or change sharing, and never make connecting an app a condition for continuing.

`python3 scripts/build_notebook_gdoc.py` prints the `update_doc` request lists for the semester notebook: `setup-tabs` and `setup-about` for setup, `add spec.json` for an entry (`--check` validates it and prints its size), and `verify spec.json notebook.md` to check the Drive text read afterwards. Every entry goes at the top of its tab, so no structural read of the document is needed before writing; maps take the `render_map_table.py` spec and get their geometry, archetypes, colors and empty-cell wording from the locked scripts; markers get a symbol font. A one-module update with its Overview line is about 12,000 to 20,000 characters of requests; a full structural read of a semester notebook is far larger, which is why none is made.

`python3 scripts/build_notebook_docx.py notebook.json --out notebook.docx` writes native Word from a JSON spec: real headings, list styles, tables of at most five columns with repeated header rows and rows that do not split, short tables kept on one page, and named maps built from `render_map_table.py` with the same coordinates, colors, drawing order and empty-cell statuses as the chat. `--check` validates the spec; `--markdown` prints the copy-ready chat version. After writing, convert to PDF when `soffice` is available, look at every page, and fix overflow, orphaned headings or unreadable glyphs before handing the file over. Give a PDF only when the learner asks for one.
