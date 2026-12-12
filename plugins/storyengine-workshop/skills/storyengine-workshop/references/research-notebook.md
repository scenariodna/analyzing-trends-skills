# Research notebook

Read this whenever the learner asks for a notebook, says "set up my notebook" or "add this to my notebook", or asks to organize the analysis into a notebook or document. A research notebook is an editable working document that organizes analysis already done in this conversation. It is not new analysis, and it is not a finished assignment.

The default is one **semester notebook**: a Google Doc with a tab for each module, which every chat in the learner's Analyzing Trends project adds to. Chats in a project do not share what was said in them; the notebook is how the work carries from one chat to the next.

For a portable interactive workbook, read `interactive-workbook.md`. Continue an existing chosen semester notebook with this reference; do not require a connector or silently maintain two competing records. The portable option preserves the same learning and attribution rules.

## What goes in

Assemble only what the conversation supplies: the supplied StoryEngine output, any lessons and passes already completed, the learner's own notes and the Your hypothesis block. Never invent missing analysis to fill a section, and never run paths first to make the notebook look complete. A part with nothing to hold is left out; a gap that matters is named in **Unresolved** with its status (not addressed in the supplied material, not yet analyzed, left open). Keep the author's judgment visible: write working notes in plain sentences, keep provisional readings provisional, and leave conclusions to the learner.

An **entry** is one technique run in one chat, in this order, leaving out what does not apply:

| Part | Holds |
| --- | --- |
| Heading (H1) | "Week N · Technique", or the date and technique when the week is unknown |
| Meta line | Date · assistant · how it was made ("StoryEngine run, then Claude evidence pass") |
| Question | The learner's question for this run |
| What StoryEngine structured | One or two lines, labeled **StoryEngine:** |
| Map (H3 + map) | Each named map the lesson used, once |
| Evidence (H3 + table) | One descriptive source heading per record, then two-column Field / Detail rows for Reported, Reading, Limit and technique fields |
| How the reasoning changed or Working hypothesis (H3) | Before, After, What would change my mind, Horizon; never a probability |
| Unresolved | Open questions and empty-cell statuses that matter |
| Next move | One bounded learner action with a visible output |

Every update also adds a **status line** to the Overview tab: an H2 "Date · Week N · Module" with three labeled lines, **Now**, **Hypothesis** and **Next**, each one sentence.

Preserve provenance. Explain any displayed marker in words at its first appearance; use descriptive source names instead of bare reference codes. In retained original captures, markers carry over unchanged: **StoryEngine:** items stay labeled, student notes stay **Student:**, this session's placements keep ◐ and the words that place them, sourced items keep ● and their source. Color supports a map's meaning and never replaces its words: the notebook reaches later chats as text, so every map cell names its quadrant and its items in words.

## Choose the medium

Check what this conversation can actually do, then use the first that works. Never ask the learner to connect an app before they can keep learning.

1. **Google Docs semester notebook**, when a tool in this conversation can edit a Google Doc (the Google Docs connector's `update_doc`) and code execution is available for `scripts/build_notebook_gdoc.py`. A Drive tool that can only search or read files does not count.
2. **Editable .docx**, when code execution is available but no Google Docs tool can write: a notebook of this conversation only, built with `python3 scripts/build_notebook_docx.py notebook.json --out notebook.docx` (Python standard library only; maps come from `render_map_table.py`, so geometry, colors and statuses match the chat). Render it to PDF and look at the pages when a converter is available (`soffice --headless --convert-to pdf`), then hand over the file. Say in one line that it does not add to a semester notebook, and that connecting Google Docs in the project would let it.
3. **Copy-ready chat version**, otherwise: the entry in markdown (`build_notebook_docx.py --markdown` prints it from a spec), with maps as the colored chat tables.

Say in one line which medium was used and why (for example, "No Google Docs tool here, so this is a .docx."). Never invent a Google Docs link, never say a file was uploaded, saved or added to the project unless a tool result shows it, and give a PDF only when asked. Do not change sharing or permissions, and do not share the document with anyone.

## Finding the semester notebook

1. **Project files first.** A notebook the learner added to the project reaches every chat as text. Its Overview tab ends with an About block holding **Notebook link:** and a line **Tab IDs for Claude:**. Use that link and those IDs; nothing else needs reading.
2. **Then Drive.** If the notebook is not in this chat, search Drive for a document whose title contains "Analyzing Trends Notebook". One match: read its text with the Drive text read (`read_file_content`) and take the About block. Several: ask which one in Your turn.
3. **None found:** run setup, below, when the learner asked to set up or add to a notebook. Otherwise offer it in Your turn.
4. **IDs missing** (the learner deleted the About block): read the document structure once with `read_doc` to get the tab IDs, say in one line that this read was large, and rewrite the About block with `setup-about`.

## Setup: "set up my notebook"

1. Create the document with Drive `create_file`, `contentMimeType` `application/vnd.google-apps.document`, titled "Analyzing Trends Notebook", with the learner's name after it only if they give one.
2. `python3 scripts/build_notebook_gdoc.py setup-tabs`, and send the printed list as the `requests` of one `update_doc` call. It renames the first tab Overview and adds Workshop Primer, Structured Foresight, Language & Meaning, Narrative Systems, Speculative Futures and Final Project.
3. Write the tab IDs from that reply to `ids.json` (`{"Workshop Primer": "t.…", …}`), then `python3 scripts/build_notebook_gdoc.py setup-about --doc-url <link the tool returned> --ids ids.json` and send it in one `update_doc` call.
4. Give the learner the link the tool returned and one step: in the project, add the notebook to the project's files from Google Drive, so every chat in the project can read it. Say that this step is theirs; never say it is done.

## Adding an entry: "add this to my notebook"

1. **Choose the tabs.** The entry goes to the tab of the module that teaches its technique (`course-map.md`): Primer runs to Workshop Primer; Structured Foresight, Language & Meaning, Narrative Systems and Speculative Futures techniques to their tabs; a project record update from F to Final Project (`project/project-notebook.md`). Add the Overview status line every time. One update may touch several tabs, each once.
2. **Write the spec** (`spec.json`): `{"tab_ids": {…from the About block…}, "tabs": [{"tab": "Structured Foresight", "blocks": [...]}, {"tab": "Overview", "blocks": [...]}]}`. Blocks are `{"h": 1|2|3, "text": …}`, `{"meta": …}`, `{"p": …, "label": …}`, `{"table": [[header…], [row…]], "widths": [pt…]}` and `{"map": {…}}`. A map block takes the same spec as `render_map_table.py` (`map`, `cells`, `status`, `key`, `show_archetypes`, `storyengine_material`); the script draws its geometry, archetypes, colors and empty-cell wording from the locked scripts. Never type quadrant labels, archetypes or colors by hand.
3. **Check, then send.** `python3 scripts/build_notebook_gdoc.py add spec.json --check`, fix what it names, then `python3 scripts/build_notebook_gdoc.py add spec.json` and send the printed list as the `requests` of one `update_doc` call.
4. **Legacy append helper optimization; follow current host requirements.** Read the relevant current section when available, preserve user edits and use revision protection when supported. Do not skip a read or revision guard required by the connected document tool. The historical append-only rationale is: Every entry goes at the top of its tab, so its positions never depend on the rest of the document. A structural read of a semester notebook runs to hundreds of thousands of characters, which a student plan cannot afford, and a revision guard would need that read. This is the one exception to the Google Workspace guidance on reading before every write.
5. **Check the result** with the Drive text read of the notebook (`read_file_content`): under each tab's title, the new entry comes first, and every map label and item is there. When the read is saved to a file, `python3 scripts/build_notebook_gdoc.py verify spec.json <file>` checks this. If something is missing, never resend the whole batch, which would add the entry twice: add only the missing part, or say what is missing.
6. **Reply** with one line on the medium, one or two lines on what was added and what it leaves open, then Your turn. For a save-only request, do not add new analysis. If the same message supplies research and requests interpretation, complete the layered chat analysis first, then save and confirm.

Without code execution, the script cannot run: say so in one line and give the copy-ready chat version for the learner to paste into the notebook.

## Design

- Strong heading hierarchy (entry H1, part H3; Overview status lines H2), restrained type, real paragraph spacing.
- Evidence and context use separate two-column records or labeled paragraphs, never a five-column evidence grid. Preserve all fields as rows, with descriptive source names. Header rows are pinned and shaded, and column widths total at most 468 pt. No clipped tables, no orphaned headings.
- Maps as editable tables with the fixed Culture Map colors (Residual blue, Dominant red, Disruptive green, Emergent purple); Johari and Greimas colors are presentation conventions only. Markers ● ◐ ○ use a symbol font, set by the script.
- No hero image, no screenshot of text, no rasterized page. Diagrams that matter are editable tables first.
- Short: no padding parts, no restated paragraphs.

## Editing an existing notebook

When the learner asks to change an earlier entry, change only the sections they name and keep everything else exactly as they left it, including their own wording and additions. In the Google Doc, fix wording with `replaceAllText` scoped to that tab with `tabsCriteria`, when the old text occurs only once in the tab; it needs no document read. For anything larger, add a new entry that supersedes it (the newest reading sits on top), or give the replacement text and say where it goes. In a .docx, edit the named sections in place (unpack, edit `word/document.xml`, repack) rather than regenerating the file. Say which sections changed.

## The notebook in this skill

The notebook works on whatever is in hand. With only a pasted output, the entry organizes that output: its structure, the technique it used, its map with each empty cell's status, and the questions it leaves open. It does not require a lesson first and does not supply missing analysis. With completed paths, it carries their tables and the hypothesis lines as they stand. When a project record exists from menu F, the Final Project tab gets a project record entry (`project/project-notebook.md`). A student name is optional; the one-sheet name rule does not apply here.

Suggest a notebook update at the end of a chat or once a week, not after every lesson: each update costs usage.

A plate, infographic or one-sheet is still available when the learner asks for one by name (`paths.md`, Plates on request; `one-sheet/production.md`). The Final Project Template's Culture Mapping infographic (page 7) stays a visual page; a notebook never stands in for it.
