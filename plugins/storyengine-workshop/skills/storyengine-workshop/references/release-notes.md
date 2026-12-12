## 3.1.5 · approved release, 11 December 2026

Based on 3.1.4. Audience searches required in client skills; workshop summaries use StoryEngine Analysis with actual-source attribution. Map exports reject overflow rather than omit content. Existing inline layouts retained. An optional STORYENGINE_FONT_DIR can locate the existing approved font families without changing layout rules. Approved for publication by Tim on 11 December 2026.

# Release notes

Package history for maintainers. Do not surface it in learner-facing output unless asked.

## 3.1.0 (Claude, test build, prepared 6 December 2026)

Parent: 3.0.1. One semester research notebook, so work carries from chat to chat inside the learner's Analyzing Trends project.

- **Semester notebook.** One Google Doc with tabs for Overview, Workshop Primer, Structured Foresight, Language & Meaning, Narrative Systems, Speculative Futures and Final Project. "Set up my notebook" creates it and writes an About block (link, markers, tab IDs) at the bottom of Overview; the learner adds the doc to the project's files once. "Add this to my notebook" puts a dated entry at the top of the module's tab, a status line (Now, Hypothesis, Next) on Overview, and project record updates on Final Project.
- **No document read.** Entries go at the top of each tab, so no structural read comes before a write and no revision guard is used. A structural read of a seven-tab notebook measured about 190,000 characters when nearly empty and 750,000 with four weeks of entries.
- **New script.** `scripts/build_notebook_gdoc.py` (setup-tabs, setup-about, add with --check, verify) and `scripts/test_build_notebook_gdoc.py`. The test models Google Docs indexing and three behaviours found while building a preview: the paragraph above an inserted table loses its style; a style range starting at a table's first index also styles the paragraph above; setting a named style clears text formatting. Each was reproduced by reintroducing the bug and watching the test fail.
- **Maps.** Built from the `render_map_table.py` spec with geometry, archetypes, fills, label colors and empty-cell wording from the locked scripts. An archetype row typed by hand during the preview was wrong; the script removes that step. Markers ● ◐ ○ use Noto Sans Symbols 2, because Arial draws ◐ small from a fallback.
- **Fallbacks.** Without a Google Docs tool that can edit, the notebook is a .docx of this conversation (one line says it does not add to the semester notebook); without code execution, a copy-ready chat version.
- **Quick-start** explains the project, the notebook and why each StoryEngine run gets a new chat.
- **Axis check fixed.** `scripts/render_map.py` is again byte-identical with StoryEngine Integration 1.4.0-rc.1, which fixed the axis check: the 3.0.1 copy compared labels by substring, so "Known to self" matched inside "Not known to self" and a Johari map with swapped axes was accepted. Geometry, archetypes and colors are unchanged.

### For the ChatGPT branch (2.2.3)

The GPTs do not run `build_notebook_gdoc.py`, so parity is the entry format only: the same entry parts and Overview status line, given as a copy-ready block for the student to paste into their own notebook.

## 3.0.1 (Claude, released 28 November 2026)

Parent: 3.0.0. Changes from reviewing a full Primer run in a live chat.

- **Summary card.** Every lesson opens with a card: the process strip with finished steps ticked and the current step marked ▸, What everyone sees, What the structure revealed (the structural result first), What to test next (two items tied to rows or the falsifier), and a role row: StoryEngine did, Claude did, You decide. It is shown inline from a fixed template where the Visualizer is available and as a markdown table elsewhere (`references/visual-templates.md`). It replaces the text strip, "What StoryEngine found", the Instructor summary's roles line and the one-line hypothesis, so lessons get shorter. "Summarize what we found" shows the card alone. Role colors are teal, coral and amber so they never echo the Culture Map's blue, red, green and purple.
- **Colored maps in the chat.** Culture Map, Johari Window and Greimas square render inline as colored widgets (`render_map_table.py --widget`, about 2 KB, same geometry and fills as plates and notebooks), with the markdown tables as the fallback. Each map has a reading of two or three sentences. Map keys may list ● sourced this session and Open: search targets; an Open: target may close a filled cell. Archetype tags on individual items are ruled out. Each widget names its map in the corner cell, so a Culture Map and a Johari Window in one reply are not read as linked through their shared green.
- **New reply shapes** (`references/paths.md`): evidence for one row (four-column table with a defined strength scale; brand-commissioned sources never above weak), map view, and summary.
- **Running StoryEngine.** Direct addresses for the five assistants; Begin chat handled; Submit found by its element reference because the scenarioDNA Q&A bubble covers it; the prompt confirmed in the page before waiting; completion checked by text length before one page-text read; the run sentence says "your browser" and covers Claude in Chrome and the Claude desktop app.
- **Lesson flow.** A bare topic goes to the Workshop Primer. When Claude proposes the force, the prompt marks it as a working assumption and a one-line alternative is offered. An unrun, unchanged prompt is said to still stand instead of being reprinted. Each lesson reports StoryEngine's cited sources in one line (leads followed and located). The non-drift checkpoint moves to Go deeper. The Instructor summary is two lines.
- **Learning checks.** Context an output labels "Supplied" when the prompt did not supply it, and Knowns with no source, are taught as hypotheses.
- **Platform note.** On the StoryEngine site the Narrative Systems address uses module-four and Speculative Futures uses module-three, the reverse of the course order. The skill matches assistants by name.

### For the ChatGPT branch (2.2.3)

To keep the two branches matched: add the summary card as its markdown version at the top of every lesson and on "summarize what we found"; add the row evidence table with the same strength scale; add the map reading under each map and the ● and Open: item markers; drop archetype tags on items; route a bare topic to the Primer; mark a suggested force as a working assumption. ChatGPT has no inline visual, so the markdown versions are the whole output there.

### For the StoryEngine team

The Primer labeled two context items "Supplied" that the prompt did not supply, listed "Smoking is rising among Gen Z" as a Known with no source, and cited a Reuters and an Atlantic item that could not be found under the titles given. The skill now teaches around this, but the Primer's provenance labels and source list are worth checking at the source.

## 3.0.0 (Claude, released 28 November 2026)

The consolidated Claude Workshop skill: the Workshop Primer, four modules and the final project coach in one skill, named `storyengine-workshop`. Content as in the 3.0.0 test builds below, plus two usability fixes: the run-or-paste sentences shorten to one line after the first prompt, and **▶ Your turn** sits under a rule.

## 3.0.0-beta.4 (Claude branch, beta, prepared 27 November 2026)

Parent: 3.0.0-beta.3.

- Menu: A. Workshop Primer, B. Structured Foresight, C. Language & Meaning, D. Narrative Systems, E. Speculative Futures, F. Help me develop my project idea. Module numbers are no longer shown. The Primer is open at any point and sets no module floor.
- The lesson shows the research process: a process strip naming who does each step, two sentences on what StoryEngine found, the map when used, the technique's relational table with evidence developed in every row, one example card, a three-line Instructor summary (what the technique is doing; what StoryEngine gave and what this step added; in practice), a one-line hypothesis and Your turn. Prose stays under about 150 words.
- New `references/technique-tables.md`: columns and Instructor summary copy for all 25 techniques, editable by the instructor.
- "Go deeper" carries the technique card, how the moves worked, a worked example, a second example, Where to look next, What you are learning and the full hypothesis block.
- Division of labor: StoryEngine is the structure; its initial Perplexity scan sources are leads; Claude develops evidence in every lesson; thin StoryEngine evidence is a search target, never a roadblock. A role card explains this in the first lesson; the Quick Start explains it too.
- Empty cells print Open: [search target], Searched or Left open. `render_map_table.py` gains the `target` status.
- Learner questions map to fixed reply shapes. Key data appears in on-request passes only.

## 3.0.0-beta.3 (Claude branch, beta, prepared 27 November 2026)

Parent: 3.0.0-beta.2.

- Lesson examples become **Examples beyond the obvious**: two cards instead of two or three. Each tests a different named relationship or placement, passes an obviousness test (not in the StoryEngine output, not the category leader or viral case, not interchangeable with any topic), states its evidence role and what kind of evidence it is, and says why it is not the obvious case. At least one comes from outside consumer brands and advertising.
- New **Where to look next** table: two or three search targets drawn from the structure, at least one from an open position, so learners find their own examples.
- New **example check**: an example the learner brings is tested against the structure, placed on the map as Student: when its language places it, and added to the project Evidence base when a record exists. Routed from the opening table and offered in Your turn.
- The comparison table under the cards is removed; the cards carry what it held.

## 3.0.0-beta.2 (Claude branch, beta, prepared 27 November 2026)

Parent: 3.0.0-beta.1. Same internal name, `storyengine-workshop-beta`.

- Opening menu: A. Structured Foresight (Module 1), B. Language & Meaning (Module 2), C. Narrative Systems (Module 3), D. Speculative Futures (Module 4), E. Help me develop my project idea. The learner can also type a question or paste output and is routed without the menu. The menu appears only at the start or on "menu".
- Retired: the course-position question (the letter sets the module), the menu gate, and the A-F learning menu.
- Every reply ends with one **Your turn** block, the only place that asks for input. Prompts come with a fixed run-or-paste choice; "run" approves one pass.
- New output gets the lesson straight away: instructor guidance (the old B) with two or three design, brand and social example cards (the old C) folded in, plus a worked example. Evidence (old A), future trajectories (old D) and the notebook (old E) run on request in the learner's own words.
- Project: E keeps topic focus (Stage 1), materials (Stage 2) and the final project review (Stage 7). PESTELE, Johari, Culture Map, futures and contrarian work become recommended module runs; the lesson adds a For your project section from `project/stages.md` when a record exists. Stage 1's research plan names the menu letter for each run.
- Automated runs: one-line receipt, response not reprinted, failure returns the paste route in Your turn.
- Quick Start rewritten around Your turn and run or paste. Static checks rewritten for the new navigation.

## 3.0.0-beta.1 (Claude branch, beta, prepared 27 November 2026)

Parents: StoryEngine Workshop 2.6.0-rc.4 and Final Futures Project Coach — Visual 2.1.0-rc.4. Internal name `storyengine-workshop-beta`, so it can be installed beside the current skills for testing. At release it takes the name `storyengine-workshop` and retires `develop-final-futures-project-visual`.

- Menu F, "Help me focus and develop my project idea", added after E. The gate, the six-line menu and every quality check now name A-F.
- The coach's A-G paths become seven internal stages under F (Topic focus, Materials, Context, Narrative dynamics, Futures, Contrarian, Final project). Students ask in their own words; stages are never shown as a submenu. Coach row IDs C1-C6 become S3-1 to S3-6.
- Coach material moved to `references/project/` (coach.md, stages.md, course brief and template, presentation, analysis discipline, methods and assessment, StoryEngine in the project, project notebook, both PDFs). It loads only when F runs, so module paths cost what they did in 2.6.0-rc.4.
- Stage 1 adds a Research plan table (technique and module, what it does for the topic, template page). Every stage ends with Take it into the modules, which replaces the coach's Optional deeper research advisory with a full Back in StoryEngine prompt.
- A first message about the project goes straight to F with no course-position question. F never blocks on the module.
- The project record feeds paths A-D: the Prior line uses the record's general hypothesis when the topic matches.
- E with a project record adds the project sections and 16-page alignment.
- Browser option: Claude in Chrome or the built-in browser replaces Codex. One confirmed pass; the learner signs in; page text instead of repeated screenshots; a fixed receipt before the menu; a fixed fallback that hands back the manual prompt. Offered only when the learner asks.
- New `references/quick-start.md`; `scripts/build_map_plate.py` and its test added from the coach.
- Static checks extended for F, the project references, the receipt and the removal of Codex.

## 2.6.0-rc.4 (Claude branch, release candidate, prepared 22 November 2026)

Parent: 2.5.3. Host branch: Claude only. The ChatGPT branch (2.2.3) is maintained separately and is unchanged.

- Menu E reads "Create an organized research notebook from the analysis". A-D, the menu gate, the course-position question, the epistemic and structural discipline and the geometry are unchanged.
- E assembles the supplied output and any completed paths into an editable research notebook: a Google Doc when a writable Docs tool exists, otherwise an editable .docx, otherwise a copy-ready chat version. It does not require A-D first and never invents analysis. A student name is optional; the one-sheet name gate does not apply.
- New `references/research-notebook.md` (sections, medium detection, design, targeted editing that keeps learner revisions) and `scripts/build_notebook_docx.py` with `scripts/test_build_notebook_docx.py` (standard library; native Word headings, lists and tables; maps from `render_map_table.py`).
- Plates and infographics move to "Plates on request" in `paths.md`; `plate-brief.md`, `hosts-and-rendering.md`, `workshop-registry.md` and the one-sheet handoff notes route them on explicit request. The Culture Mapping Narrative Analysis plate (template page 7) remains a visual deliverable.
- `render_map_table.py` and its test replaced by the coach's corrected copy: the presentation-size heading column is wider so "(MAINSTREAM)" and "(SUBCULTURE)" no longer run into the cells; not-addressed wording names its material; StoryEngine: items need `"storyengine_material": true`.
- Sibling reference updated to `develop-final-futures-project-visual` in SKILL.md and `course-map.md`.
- Metadata: hosts Claude only; the one-package-for-both-hosts claim removed; `agents/openai.yaml` removed.
- Evals: case 8 (path E plate without a rasterizer) replaced by notebook cases 8-11; static checks updated.

## 2.5.3

- SKILL.md rewritten as a core of under 400 lines (from 634). Path specifications moved to references/paths.md, host and rendering procedures to references/hosts-and-rendering.md, one-sheet production steps to references/one-sheet/production.md, and release history to references/release-notes.md. A reference table in the core says which file to read when.
- Structure first. Every A-D path reconstructs the supplied structure (tension, relationships, what it explains, the question this path pursues) in its Summary and Key data, derives its research questions from that structure, and ends with a structural result in the Your hypothesis block: preserved, sharpened, split, localized, challenged or unchanged.
- Empty map cells carry a status (not addressed in the output, not yet analyzed, searched with nothing placed, left open) instead of the 2.5.1 rule to search every empty cell. Culture Map spaces are searched in paths A and C when they bear on the path's question; Johari placements rest on what named actors know; Greimas positions are checked logically before any example. Path B teaches from the structure without automatic research.
- Back in StoryEngine prompts keep the learner's observation separate from this session's findings: sourced facts go on a 'To test, not to adopt' line, interpretations become a structural question, and the assistant is asked where it reads differently. learning-checks.md adds an Echo check for outputs that repeat their prompt.
- Reply shapes defined: full path, combined path (one map, one learning table, one hypothesis block, one return prompt) and focused follow-up (only what changed). Path D uses two tables after Key data instead of three, and redraws no map unless a trajectory moves a placement.
- Contradictions resolved at the source: the numbered-choice ban names the course-position question as its one exception; the slash-command ban covers navigation in this conversation, not /menu inside a StoryEngine prompt; map-geometry-standards.md, render_map_table.py and SKILL.md agree on empty cells.
- learning-checks.md allows a specific claim, placement, relationship or inference to be questioned or rejected with its reason, while keeping the original reading as the before-state and never dismissing the method.
- render_map_table.py takes an explicit status per empty cell, prints neutral wording when none is given, never claims a search without supplied terms, and adds --size presentation for plates. render_plate.py adds --check and falls back to headless Chrome or Chromium when wkhtmltoimage is missing. New scripts/check_plate.py checks plate size and edge clipping.
- evals/ adds eight behavioral cases and a labeled synthetic worked example of path B, with a record of which were run.

## 2.5.2

- Every table that uses a marker has its own key on the line directly above it, holding only that table's markers. No key is printed under a table.
- A status shared by a whole column goes in the column heading as a word (inference, speculation, sourced); cells are marked only when the status changes from row to row. Path A's meaning column and path D's future columns follow this.
- The weak-or-emerging marker is a blue circle, replacing the white circle that looked like the speculation marker.
- Keys state that circles describe evidence and squares name a map space, because the two share colors.
- Linked tables in paths A, B and D repeat each item's short name in the second column, still within five columns.
- On a map, an item taken from the workshop output starts with StoryEngine: and carries no marker.
- A reply that combines paths puts the path letter on repeated headings, shows the map once, and gives one Your hypothesis block and one Back in StoryEngine prompt after the last path.
- In Claude, card images are searched directly after the Summary paragraph, followed by one line saying which set belongs to which card. ChatGPT still shows each image inside its card.
- Method, module gate, paste gate, A-E menu, geometry standard, references and scripts unchanged from 2.5.1.

## 2.5.1

- An empty map cell in a StoryEngine output is searched before it is shown: queries use the cell's own language, new items carry their source and the words that place them, and an open cell names what was searched. SKILL.md only.

## 2.5.0

- Presentation standard for parity between Claude and ChatGPT on any plan: no chat table wider than five columns, with each path's dimensions split into two linked tables joined by row number.
- Key data table under every A-D summary.
- Fixed color markers with a printed key: relationship to hypothesis, epistemic status, Culture Map story space, Johari cell.
- Culture Map, Johari Window and Greimas square shown in the chat as colored tables from literal templates; scripts/render_map_table.py prints the same table (markdown, HTML, PNG) from the coordinate table in render_map.py.
- Culture Map colors fixed to the story space: blue Residual, red Dominant, green Disruptive, purple Emergent.
- Path C gives each example a card with the source image, linked source and a short summary; path A does the same for up to three lead signals. Host rules for images, with a Look for line where no image tool exists.
- Path D opens with a horizon grid table. No SVG, chart file or download in paths A-D. Path E plate is HTML rasterized to PNG; SVG only on request.
- Method, module gate, paste gate, A-E menu, geometry standard and render_map.py unchanged from 2.2.3.

## 2.2.3

- Archetype order corrected to the counterclockwise language order in the live StoryEngine instructions of 31 October 2026: Rebel, Sage, Magician; Explorer, Creator, Jester; Hero, Lover, Innocent; Caregiver, Ruler, Everyman. Replaces the 2.2.2 order (Everyman first, Innocent first).
- Tension partners corrected: each archetype mirrors its partner straight across the X axis (Everyman-Rebel, Ruler-Sage, Caregiver-Magician, Hero-Jester, Lover-Creator, Innocent-Explorer).
- Drawing-order rule added: drawings place the top row left to right as Everyman, Ruler, Caregiver | Innocent, Lover, Hero, so each archetype sits directly above its partner.
- map-geometry-standards.md and render_map.py synced from StoryEngine Integration 1.3.4 (language order, corrected partners, drawing order); course-map.md lists archetypes in language order with the corrected partners.

## 2.2.2

- Synced with the live StoryEngine instructions supplied by scenarioDNA on 30 October 2026: Global Method Layer Section 1.1.3 (signals, codes, archetypes, taxonomy, crossover) taught and checked in SKILL.md.
- Mainstream / Subculture are the halves above and below the X axis, not old axis wording. Johari and Greimas cells are never DEDR story spaces, as the live workshop assistants require.
- course-map.md: Dominant archetypes in live wheel order (Innocent, Lover, Hero); tension partners; counterclockwise movement starting bottom left; Residual mapped to Hero's Journey Act 4 as in the live Narrative Systems Workshop. Shared byte-for-byte with develop-final-futures-project 2.0.3.
- technique-learning-map.md: archetypal analysis takes the archetype from the code's quadrant; lowercase dominant / residual / emergent in Raymond Williams's codes is ordinary English.
- Culture Mapping plate shows each space's fixed archetypes and counterclockwise movement only where evidenced.
- map-geometry-standards.md, render_map.py and test_render_map.py synced byte-for-byte with StoryEngine Integration 1.3.3; structural-pressure-test.md unchanged.

## 2.2.1

- Culture Map vertical axis is Static (top) and Progressive (bottom). Mainstream / Subculture and norm affirmation / norm resistance are read as old wording and flagged, never used in new output.
- map-geometry-standards.md, render_map.py and test_render_map.py synced byte-for-byte with StoryEngine Integration 1.3.2; structural-pressure-test.md unchanged.

## 2.2.0

- Asks where the learner is in the course (numbered choice or typed answer) when starting with nothing; infers the module from pasted output otherwise; recommends only from the current and earlier modules; module shown in the Your hypothesis block.
- Futures path uses Structured Foresight tools before module 4 and the futures cone in module 4; Culture Mapping plate from module 3.

## 2.1.1

- Handoff and Back in StoryEngine prompts select and run the technique inside the prompt, so learners paste and never pick a menu item; the technique name is given as a fallback if the assistant shows its menu anyway.

## 2.1.0

- references/course-map.md carries the lecture technique names per assistant, Bayes hypothesis terms, horizons, story-space labels, lecture pairings and the Final Project Template map; refreshed each term.
- Every A-D path ends with a Your hypothesis block (question, prior, posterior narrative, falsifier, horizon, template page) in place of the generic workflow line.
- Start path uses the course query form '[topic] in the context of [force]' and accepts an image.
- Back in StoryEngine prompts name the technique, prefer lecture pairings and remind learners that /menu returns them to the technique menu.
- Futures cone follows the lecture (projected, probable, possible, wild card); D works across near-term (about 5 years) and long-term (20 years or more).
- Narrative Systems deliverable is the Culture Mapping Narrative Analysis plate with the template's story-space labels.
- Speculative Futures one-sheet long-term label changed to 20+ years.

## 2.0.0

- One package for Claude and ChatGPT, merging storyengine-workshop, storyengine-workshop-learning and storyengine-student-one-sheet.
- Closed registry of the five workshop assistants; client assistants are never routing targets.
- Start path for learners with no output: one recommended assistant and a ready prompt for storyengine.scenariodna.com.
- Every A-D path ends with a Where you are workflow line and a Back in StoryEngine prompt; the A-E menu and gate are unchanged.
- Student one-sheet folded in as a direct request; duplicate reference images removed; hero image handled per host.
- Path A fallback without live search.
- Learning checks from the October 2026 assistant review; geometry, pressure test and map renderer synced with Integration 1.3.0.
- Codex documented as a cautious, learner-requested option only.

### Packaging correction from rejected 2.6.0-rc.1

Claude rejected rc.1 because its description exceeded 1,024 characters. rc.2 shortens only the discovery description, adds a platform-limit check, and aligns release metadata. The notebook and analytical behavior are unchanged. rc.1 was never installed.
