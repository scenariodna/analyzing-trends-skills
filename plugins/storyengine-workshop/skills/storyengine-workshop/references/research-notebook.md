# Research notebook

Read this whenever the learner asks for a notebook, or asks to organize the analysis into a notebook or document. A research notebook is an editable working document that organizes analysis already done in this conversation. It is not new analysis, and it is not a finished assignment.

## What goes in

Assemble only what the conversation supplies: the supplied StoryEngine output, any lessons and passes already completed, the learner's own notes and the Your hypothesis block. Never invent missing analysis to fill a section, and never run paths first to make the notebook look complete. A section with nothing to hold is left out; a gap that matters is named in **Unresolved questions** with its status (not addressed in the supplied material, not yet analyzed, left open). Keep the author's judgment visible: write working notes in plain sentences, keep provisional readings provisional, and leave conclusions to the learner.

Use the sections that apply, in this order:

| Section | Holds |
| --- | --- |
| Title block | Title, one-line scope, "As of" date; a name only if the learner gives one |
| Synthesis | Three to five sentences, then a two-column Key data table |
| Supplied material and provenance | What was supplied, who it came from, its status (StoryEngine:, Student:, sourced, synthetic) |
| Technique | One short paragraph on the technique used and what it does |
| Evidence and interpretation | The path tables, at most five columns each; linked tables share row IDs |
| Maps | Each named map as an editable 2x2 table, canonical geometry, labeled axes, its key above it |
| How the reasoning changed | Before, after and structural result for each pass that changed something |
| Working hypotheses | Prior and posterior narrative, falsifier, horizon; never a probability |
| Unresolved questions | Open questions and empty-cell statuses that matter |
| Source register | Every source with type and date; "no external sources consulted" when true |
| Next move | One bounded learner action with a visible output |

Provenance and markers carry over unchanged: **StoryEngine:** items stay labeled, student notes stay **Student:**, this session's placements keep ◐ and the words that place them, sourced items keep ● and their source. Color supports a map's meaning and never replaces its words.

## Choose the medium

Check what this conversation can actually do, then use the first that works. Never ask the learner to connect an app before they can keep learning.

1. **Google Docs**, when a tool in this conversation can create or edit a Google Doc. A Drive tool that can only search or read files does not count. Create a new native Google Doc with real headings, native tables and cell shading for map cells; give the link the tool returned, and only that link. Do not change sharing or permissions, and do not share the document with anyone.
2. **Editable .docx**, when code execution is available: write the notebook as a JSON spec and run `python3 scripts/build_notebook_docx.py notebook.json --out notebook.docx` (Python standard library only; maps come from `render_map_table.py`, so geometry, colors and statuses match the chat). Render it to PDF and look at the pages when a converter is available (`soffice --headless --convert-to pdf`), then hand over the file. When Claude's own Word skill is the better fit for something the script cannot do, use it, keeping the same sections, tables and map geometry.
3. **Copy-ready chat version**, otherwise: the same sections in markdown (`--markdown` prints it from the spec), with maps as the colored chat tables.

Say in one line which medium was used and why (for example, "No Google Docs tool here, so this is a .docx."). Never invent a Google Docs link, never say a file was uploaded or saved to Drive unless the tool returned it, and give a PDF only when asked.

## Design

- Strong heading hierarchy (title, section headings, at most one sublevel), restrained type, real paragraph spacing and list styles.
- Short tables of at most five columns, header rows repeated on each page, rows that do not split, headings kept with what follows. No clipped tables, no orphaned headings.
- Maps as editable tables with the fixed Culture Map colors (Residual blue, Dominant red, Disruptive green, Emergent purple); Johari and Greimas colors are presentation conventions only.
- No hero image, no screenshot of text, no rasterized page. Diagrams that matter are editable tables first.
- Short: no padding sections, no restated paragraphs.

## Editing an existing notebook

When the learner asks to update a notebook they already have, change only the sections they name and keep everything else exactly as they left it, including their own wording and additions. In a Google Doc, use targeted edits through the tool; in a .docx, edit the named sections in place (unpack, edit `word/document.xml`, repack) rather than regenerating the file. Say which sections changed. If the document cannot be edited with the tools here, give the replacement text for those sections only and say where it goes.

## The notebook in this skill

The notebook works on whatever is in hand. With only a pasted output, the notebook organizes that output: its structure, the technique it used, its map with each empty cell's status, and the questions it leaves open. It does not require a lesson first and does not supply missing analysis. With completed paths, it carries their tables and the hypothesis lines as they stand. When a project record exists from menu F, it also adds the project sections and the 16-page alignment in `project/project-notebook.md`. A student name is optional; the one-sheet name rule does not apply here.

After the notebook, the reply in the chat gives one line on the medium, one or two lines on what the notebook holds and what it leaves open, then Your turn. It adds no new analysis.

A plate, infographic or one-sheet is still available when the learner asks for one by name (`paths.md`, Plates on request; `one-sheet/production.md`). The Final Project Template's Culture Mapping infographic (page 7) stays a visual page; a notebook never stands in for it.
