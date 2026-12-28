# Release notes

Package history for maintainers. Do not surface it in learner-facing output unless asked.

## 3.2.5 (Claude, released 28 December 2026)

Parent 3.2.4. (1) The lesson widget is drawn by a stored template (widget/lesson-v1.js in the public repository, loaded through jsDelivr at a fixed commit), so Claude writes only the lesson's content once: about 4,300 characters instead of about 13,600, and no render command. Output is character-identical to render_lesson_widget.py, which stays as the fallback. If the file cannot load, the content shows as plain text. (2) The signal sheet moved to references/signal-sheet.md and the example is compact, so lesson-pack.md loads in one read. (3) A Johari map example. Lesson parts, searches, maps, method and the ChatGPT edition unchanged. Timed on one run-club lesson: the widget took 11 seconds, 36 on 3.2.4.

## 3.2.4 (Claude, released 28 December 2026)

Parent 3.2.3. speed without less research, from Tim's run-club test (a little over 3 minutes; recent runs about 2:30; Tim: never much past 3 minutes, and the extra searching stays). (1) Same research, fewer rounds: the first batch is one search per table row plus one for the example card, sent with the first wait; every follow-up (thin rows, original publishers, dates, pages to open) is listed at once and sent together, beside the next wait when StoryEngine is still writing, so it fills StoryEngine's silence; one last round only for what the reply itself raises. (2) A filled lesson.json in lesson-pack.md (card, map, record, option cards) that the tests render, so the widget is built once. (3) render_lesson_widget.py lists every problem in a refused file at once and fixes the slips that cost rebuilds (numbered hypothesis text, map items given as objects, a cell given as one string). (4) The widget's style block writes its colour fallbacks once (about 5% shorter to write out); screenshots at 680 and 360 px, with and without host colours, are pixel-identical to 3.2.3. Lesson parts, maps, method, word limits and the ChatGPT edition unchanged.

## 3.2.3 (Claude, released 27 December 2026)

Parent 3.2.2. From Tim's live run on 27 December, where a prompt that asked for a five-line ending and no verdict came back without the cards. (1) The heading and space above the option cards now appear; two files used different names for the heading, so the Suggested card sat directly against the section above. (2) The competing hypotheses table can be drawn with every mark open and no leading row. (3) Two reply rules and a fifth pre-send check: a requested ending is added after the full lesson, never in place of it; a request for no verdict holds back only the marks, the leading row and the evidence roles. Lessons, maps, method and signal sheet unchanged.

## 3.2.2 (Claude, released 27 December 2026)

Parent 3.2.1. one addition, the signal sheet. A request for signals across every force (14 signals for PESTELE) took about six minutes on Claude 3.2.1 because the reply delivered the whole lesson as well and ran repeated search rounds. The first reply is now one table from one search batch (one search per force), and the full lesson follows on request. The normal lesson is unchanged. Also in the Claude edition: the lesson pack now prints the record and option slot shapes, so a lesson no longer opens two scripts, research-record.md and course-map.md to find them.

## 3.2.1 (Claude, reliability patch, 24 December 2026)

Parent 3.2.0. Send, wait and retry rule only. Once Submit may have been pressed there is no automatic resend: silence, an empty chat after a reload, a sign-out, an error line or a missing prompt do not prove the run did not happen. A Copy button alone is no longer read as a finished reply. After eight waits (about five minutes) the chat stays open and the learner chooses to wait, resend once in a new chat, or paste. The rule is code in scripts/run_state.py. Lessons, maps, cards and method are unchanged.

## 3.2.0 (Claude, released 23 December 2026)

Approved student release of 3.2.0-rc.2, contents unchanged apart from the version. Live test: Primer lesson with the widget drawn at 2:10.

## 3.2.0-rc.2 (Claude, test build, 23 December 2026)

Parent 3.2.0-rc.1. From Tim's rc.1 run (2:36, all four lesson checks passed): links go to the original publisher's own article address; a copy that cannot be traced is replaced or the row becomes Open.

## 3.2.0-rc.1 (Claude, test build, 23 December 2026)

Parent 3.1.0-rc.5. Brings the Claude edition level with ChatGPT 3.1.4 and the Claude Integration 1.6.0-rc.5 baseline. The four checks before each lesson (learner's prior first, notebook question, prompt block holds only the prompt, clean original-publisher links), read the reference whole, /menu tips outside the prompt block, and the Johari render test. An order of work in lesson-pack.md: one parallel round before sending, the technique row, Visualizer guidance and searches sent with the first wait, one wait at a time, one widget render, a page-load wait in the send script, and a timing line on request. Method, lessons and techniques unchanged.

## 3.1.0-rc.5 (Claude, test build, 14 December 2026)

Parent 3.1.0-rc.4. The skill did not load for "Use StoryEngine to do a PESTELE on…" with no output pasted. The description now names run requests and techniques.

## 3.1.0-rc.4 (Claude, test build, 14 December 2026)

Parent 3.1.0-rc.3. The record is drawn on the first lesson, so the one question now asks to keep it as a notebook rather than to start it.

## 3.1.0-rc.3 (Claude, test build, 14 December 2026)

Parent 3.1.0-rc.2. StoryEngine moved to GPT-6.2 today: a reply starts after about two minutes of silence and takes about three minutes in all. The run now waits about four minutes before treating a pass as unanswered (it waited about 80 seconds and resent), allows eight waits, and tells the learner once that a run takes about three minutes.

## 3.1.0-rc.2 (Claude, test build, 14 December 2026)

Parent 3.1.0-rc.1. The rc.1 live test took 6 minutes, drew no widget and reduced the record and cards to prose. The record and option cards are now drawn by code inside the lesson widget from short slots (`scripts/render_record.py`, `scripts/render_options.py`, `render_lesson_widget.py`). The lesson never writes them as prose, so it writes less than 3.0.5 rather than more.

## 3.1.0-rc.1 (Claude, test build, 14 December 2026)

Parent 3.0.5. Approved by Tim Stock on 14 December 2026 (wording at 09:56, option cards at 15:08), built for testing:

- **Research record** (`references/research-record.md`, shared with Integration). Competing hypotheses with the learner's prior as H1; Johari Window with the subject of inquiry as self (Façade: what it hides; Blind spot: what others see that it misses); the lesson map kept as the cumulative Culture Map. Asked for once ("Start a research record for this topic?"), then added to the research notebook with an "Added to your record" line. A two-sentence explainer the first time; afterwards only the structure that changed is redrawn.
- **Option cards.** Other directions become cards from the assistant's menu, grouped as Test your hunch, Read what it means, and See the forces and blind spots, each naming the record it grows. One card is suggested with a reason; only its technique gets a prompt. Drawn by `scripts/render_options.py` at Your turn, as a markdown table where there is no Visualizer.
- **Johari rule.** Self is the subject of inquiry, never the learner.
- **Course map.** Card groupings for all four workshops; Language & Meaning, Narrative Systems and Speculative Futures still use lecture names until their live menus are checked.

## 3.0.5 (Claude, release, 14 December 2026)

Approved by Tim Stock on 14 December 2026, 07:58, after a live test on 3.0.5-rc.1: "Use StoryEngine to do a PESTELE on" the museums question ran without asking, drew the card and map, and ended with the suggested Bayes prompt plus Other directions covering the rest of the Structured Foresight menu; under two minutes. Content identical to 3.0.5-rc.1.

### 3.0.5-rc.1 (test build)

Parent 3.0.4. Two changes Tim approved (13 December 22:00 and 14 December 07:40), from his 3.0.4 tests:

- **"Use StoryEngine" means run.** "Use StoryEngine to do a PESTELE on…" did not run on 3.0.4; Claude wrote the prompt and waited. A learner request that names StoryEngine or a workshop assistant now approves one run when browser tools are present; without them, the paste route. Wired into the pre-send checks and the registry's run rules (ported from the parked branch `workshop/3.0.4-rc.1-complete`).
- **Other directions.** After a lesson, Your turn marks its prompt as the suggested next step, then lists every other item on the assistant's StoryEngine menu as branches, so students are not channeled to one technique. Labels follow the live menu (what StoryEngine reliably runs), not the lecture names. Two older lines (no other menu may appear; never reproduce a source's menu) now name the list as their exception.
- **Course map.** New "StoryEngine menus" section with the live Structured Foresight menu. The other three workshop menus are to be checked once StoryEngine's menu display is fixed (it stopped appearing after Begin on 13 December).

Rollback: 3.0.4 stays the published release; private tag `workshop-3.0.4-restore`.

## 3.0.4 (Claude, release, 13 December 2026)

Content of 3.0.4-rc.2 plus two changes Tim approved at 21:11 after his project-chat test, where the lesson was written in a thread without the Visualizer and came back as a plain table; the same card drew in color when rendered in the main chat:

- **Card drawn where the learner reads.** A thread or background task without the Visualizer returns the card's slots (`lesson.json`); the conversation the learner reads draws the widget. The markdown card only when that conversation has no Visualizer either.
- **Version line.** SKILL.md said to report "StoryEngine Workshop 3.0.3" when asked; it now gives the current version, and the static check compares that line with the release version.

## 3.0.4-rc.2 (Claude, test build, 13 December 2026)

Parent 3.0.4-rc.1. From Tim's rc.1 test (fresh Makó run), where the lesson card came out as an improvised vertical table:

- **Graphic card.** Where the Visualizer is available the lesson always draws the widget; only without it, the markdown card and map come exactly from "Markdown version" in `visual-templates.md`. The old fallback pointed to SKILL.md, which does not hold the card, so Claude built its own from the slot list (also true of 3.0.3).
- **`claude_did` slot** in `lesson-pack.md` and the lesson summary in SKILL.md no longer say "leads followed", and the lesson recipe's evidence step no longer says to count StoryEngine's sources (missed in rc.1).

## 3.0.4-rc.1 (Claude, test build, 13 December 2026)

Parent 3.0.3. Division of labor in lessons, from Tim's Homogeny / Makó PESTELE lesson, where the leads count turned into "found none of them" and a remark on StoryEngine's "Verified" labels:

- **Evidence line replaces the leads line.** One line under the table says what this session searched and added, and which searches have placed nothing yet. StoryEngine's cited publishers are search leads; they are never counted or reported as found or missing.
- **Role row.** "Claude did" names this session's evidence work, never what StoryEngine's sources lacked; lessons do not grade StoryEngine's own labels, such as "Verified".
- Changed in SKILL.md, `paths.md`, `lesson-pack.md`, `visual-templates.md`, and the eval case and static check that required "Leads followed".

## 3.0.3 (Claude, release, 12 December 2026)

Approved by Tim Stock on 12 December 2026, 12:33, after a live Primer run on 3.0.3-rc.3 (first send went through, lesson in about 2 minutes). Content of 3.0.3-rc.3 plus two fixes he asked for at approval:

- **Sources.** Evidence cells link the original publisher, never a syndicated or aggregator copy (Yahoo, MSN, AOL, a wire story reprinted elsewhere).
- **Images.** When no image can be shown, the image line is left out; the card no longer prints "No image shown."

## 3.0.3-rc.3 (Claude, test build, 12 December 2026)

Parent: 3.0.3-rc.2, which failed live because it required StoryEngine's automatic "menu" as proof the chat was ready, and at midday no menu came. The start button did not change (it shows "Begin" with the hidden label "Begin chat"); the automatic menu is intermittent.

- **Send script.** Clicks Begin, waits until the new chat has its message box and has stopped changing for 3 seconds, then sends once. If a "menu" message does appear (older page), it still waits for that answer first. "session not ready" now means the message box never appeared.
- **Verified live** in the Primer with the flip phone prompt: sent 7 seconds after opening the assistant page; StoryEngine's full reply (about 5,100 characters) done at 19 seconds.

## 3.0.3-rc.2 (Claude, test build, 12 December 2026)

Parent: 3.0.3-rc.1. From a live Primer run where the first send got no reply and the null-reply gate recovered it in a new chat (about 3 minutes in all).

- **Session check before sending.** The send script waits up to 20 seconds for a new chat's automatic "menu" and its finished answer, and sends nothing until both have happened. That answer proves the session can reach StoryEngine. When it never comes, the script reports "session not ready"; nothing was sent, so the page is reloaded once and the prompt sent then. A sign-in problem now costs about 20 seconds, not 80 plus a second chat.
- **Image line.** One plain line on what the images show, with a Look for line when they do not show the example.

## 3.0.3-rc.1 (Claude, test build, 12 December 2026)

Parent: 3.0.2. The run and division-of-labor fixes proven in StoryEngine Integration 1.4.0 the same day.

- **Sending.** The send script waits for StoryEngine's automatic "menu" message on a new chat and its finished answer before sending (a prompt sent during that answer got no reply in live tests), clicks Submit once, confirms by any sign StoryEngine took the message, and refuses to resend a prompt already in the conversation.
- **Waiting.** Up to five waits with a short progress line to the learner; never reload or leave the StoryEngine tab while it writes, since StoryEngine saves a new chat only when its first reply finishes. A run with no reply started after about 80 seconds checks sign-in and sends once more in a new chat, then stops.
- **Shared run file.** `references/storyengine-browser-run.md` is now identical to StoryEngine Integration's and checked as a shared file.
- **Division of labor.** StoryEngine is never called thin, weak or partial for citing few sources; those rows are this session's search targets.

## 3.0.2 (Claude, release, 12 December 2026)

Approved by Tim Stock on 12 December 2026. Same content as 3.0.2-rc.2.

## 3.0.2-rc.2 (Claude, test build, 12 December 2026)

Parent: 3.0.2-rc.1. From live runs in Claude in Chrome and a check in the desktop app's built-in browser.

- **Signed out.** A signed-out StoryEngine assistant page renders blank. The send script now reads the sign-in cookie and reports "signed out"; the learner is sent to the home page to sign in themselves, with the step to show the built-in browser's pane when it is hidden.
- **Send retries.** The new chat page can swap its message box after opening; the send script tries up to three times and stops at the first confirmed user message.
- **Smaller widget, shorter lesson.** One heading and one style block, unused map rules dropped; output copied into the Visualizer call as printed. Lessons keep four rows, three or four searches and about 600 words after the widget.

## 3.0.2-rc.1 (Claude, test build, 12 December 2026)

Parent: 3.0.1. Speed only; the method, menu, lesson parts and presentation are unchanged.

- **Lesson pack.** `references/lesson-pack.md` carries the core loop for menu items A to E: menu items with assistants, first techniques and addresses; the prompt shape; the run; the lesson's parts, card slots, map content, learning checks, example card and role card. A lesson reads this one file plus the technique's own section of `technique-tables.md`, in place of `course-map.md`, `workshop-registry.md`, `paths.md`, `visual-templates.md` and `learning-checks.md` (about 60 KB). Those files stay for Go deeper, F, the notebook and on-request passes.
- **Step budget.** About 6 tool calls for a run and about 8 for a lesson, stated in the pack and in the quality checks.
- **Run scripts.** A send script and a wait script run inside the StoryEngine page with fixed selectors. They replace natural-language find (which returned the whole chat sidebar), the Begin chat greeting wait, form fill plus click, screenshots and spaced length checks. The form tool and Submit by element reference remain the fallback.
- **One widget.** `scripts/render_lesson_widget.py` renders the summary card and the map together, so a lesson needs one Visualizer call and no extra message to keep the card and map in order.
- **Lighter evidence and images.** Three to five searches sent together; work from search results; at most one page opened. One image search for the example card, run directly after the widget.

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

Parents: StoryEngine Workshop 2.6.0-rc.2 and Final Futures Project Coach — Visual 2.1.0-rc.2. Internal name `storyengine-workshop-beta`, so it can be installed beside the current skills for testing. At release it takes the name `storyengine-workshop` and retires `develop-final-futures-project-visual`.

- Menu F, "Help me focus and develop my project idea", added after E. The gate, the six-line menu and every quality check now name A-F.
- The coach's A-G paths become seven internal stages under F (Topic focus, Materials, Context, Narrative dynamics, Futures, Contrarian, Final project). Students ask in their own words; stages are never shown as a submenu. Coach row IDs C1-C6 become S3-1 to S3-6.
- Coach material moved to `references/project/` (coach.md, stages.md, course brief and template, presentation, analysis discipline, methods and assessment, StoryEngine in the project, project notebook, both PDFs). It loads only when F runs, so module paths cost what they did in 2.6.0-rc.2.
- Stage 1 adds a Research plan table (technique and module, what it does for the topic, template page). Every stage ends with Take it into the modules, which replaces the coach's Optional deeper research advisory with a full Back in StoryEngine prompt.
- A first message about the project goes straight to F with no course-position question. F never blocks on the module.
- The project record feeds paths A-D: the Prior line uses the record's general hypothesis when the topic matches.
- E with a project record adds the project sections and 16-page alignment.
- Browser option: Claude in Chrome or the built-in browser replaces Codex. One confirmed pass; the learner signs in; page text instead of repeated screenshots; a fixed receipt before the menu; a fixed fallback that hands back the manual prompt. Offered only when the learner asks.
- New `references/quick-start.md`; `scripts/build_map_plate.py` and its test added from the coach.
- Static checks extended for F, the project references, the receipt and the removal of Codex.

## 2.6.0-rc.2 (Claude branch, release candidate, prepared 22 November 2026)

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
