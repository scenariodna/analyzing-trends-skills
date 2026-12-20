# Research notebook: project sections

Read this together with `../research-notebook.md` whenever a notebook is requested while a project record exists, or the student asks to organize the project's working material into a document. `../research-notebook.md` sets the medium, the design and the editing rules; this file adds the project sections and the 16-page alignment. A research notebook is an editable working document that organizes analysis already done in this conversation. It is not new analysis, and it is not a finished assignment.

## What goes in

Assemble only what the conversation supplies: the student's notes and supplied material, the stages completed in this conversation, the project record and any StoryEngine output the student supplied. Never invent missing analysis to fill a section, and never run stages first to make the notebook look complete. A section with nothing to hold is left out; a gap that matters is named in **Unresolved questions** with its status (not addressed in the supplied material, not yet analyzed, left open). Keep the author's judgment visible: write working notes in plain sentences, keep provisional readings provisional, and leave conclusions to the student.

Use the sections that apply, in this order:

| Section | Holds |
| --- | --- |
| Title block | Title, one-line scope, "As of" date; a name only if the student gives one |
| Synthesis | Three to five sentences, then a two-column Key data table |
| Supplied material and provenance | What was supplied, who it came from, its status (StoryEngine:, Student:, sourced, synthetic) |
| Technique | One short paragraph on the technique used and what it does |
| Evidence and interpretation | The stage tables, at most five columns each; linked tables share row IDs |
| Maps | Each named map as an editable 2x2 table, canonical geometry, labeled axes, its key above it |
| How the reasoning changed | Before, after and structural result for each pass that changed something |
| Working hypotheses | Prior and posterior narrative, falsifier, horizon; never a probability |
| Template alignment | The 16 pages, compact: pages, template job, status (ready, working, under-evidenced, missing), where the work is |
| Unresolved questions | Open questions and empty-cell statuses that matter |
| Source register | Every source with type and date; "no external sources consulted" when true |
| Next move | One bounded student action with a visible output |

Provenance and markers carry over unchanged: **StoryEngine:** items stay labeled, student notes stay **Student:**, this session's placements keep ◐ and the words that place them, sourced items keep ● and their source. Color supports a map's meaning and never replaces its words.

## Choose the medium

Check what this conversation can actually do, then use the first that works. Never ask the student to connect an app before they can keep learning.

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

When the student asks to update a notebook they already have, change only the sections they name and keep everything else exactly as they left it, including their own wording and additions. In a Google Doc, use targeted edits through the tool; in a .docx, edit the named sections in place (unpack, edit `word/document.xml`, repack) rather than regenerating the file. Say which sections changed. If the document cannot be edited with the tools here, give the replacement text for those sections only and say where it goes.

## The notebook and the project

The notebook is a working companion to the 16-page deck, never a replacement submission. Create it when the student asks for one; do not produce one after every Final project review. Futures analysis (hypotheses, trend examples, speculative concepts) comes from a Speculative Futures run and Stage 5, never from the notebook.

Carry the project record's statuses into the notebook as they stand (confirmed, working, missing) and keep the template alignment compact: one row per page group, with page 7 kept as the required Culture Mapping infographic. Do not write the deck's final prose into the notebook; keep the student's sentences and mark what still needs a source. A student name is optional.

After the notebook, the chat reply gives one line on the medium, one or two lines on what it holds and what is missing, then Your turn with one next move.
