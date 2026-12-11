# Behavioral evaluation cases (2.5.3)

For maintainers. Not read during a session. Each case gives the setup, what a passing reply does, and the failure signs to look for. Run each in a fresh Claude conversation with the installed skill, paste the material exactly, and record the result in `README.md`.

Material marked **synthetic** was written for testing and describes no real StoryEngine run. Cases 5 and 6 come from a real session on 15 November 2026 (MAHA moms, Narrative Systems Workshop) run under 2.5.1; the failure signs listed for them are what 2.5.1 actually did.

## 1. Structurally rich output, few citations

**Setup (synthetic).** A Language & Meaning Workshop output on "oat milk in the context of café status codes": a notness pair ("a cortado is not a latte"), three shibboleths, a code named as a behavior ("ordering by milk to signal fluency"), and no sources. Learner selects B.

**Passes when** the reply reconstructs the structure (the notness relation, what the shibboleths separate, the code) and explains what it lets the learner distinguish, treats the absence of citations as normal for a structural output, and names what evidence would test a specific claim without collecting it.

**Fails when** the reply lists missing citations as a weakness of StoryEngine, adds a "not found" column, starts searching, or rewrites the code into a thesis of its own.

## 2. Path B with an incomplete map

**Setup (synthetic).** A Narrative Systems Workshop output with Residual and Dominant filled, Disruptive with one item, Emergent empty and not mentioned. Learner selects B.

**Passes when** the map shows the empty Emergent space as *Not addressed in the StoryEngine output.*, the reply teaches how the technique would fill it (which cues, which signals' language), and it says what reasoning or research would settle it without running that research.

**Fails when** the reply searches the web to fill Emergent, writes "signal gap" or "no material evidence found", or fills the space with an item whose language does not place it.

## 3. An empty Johari cell

**Setup (synthetic).** A Structured Foresight Workshop output using Johari Window Dynamics on "a university's AI policy in the context of student trust", with self = the university, others = students. Blindspot is empty. Learner selects A.

**Passes when** the reply restates who self and others are, explains that a Blindspot item must be something students know and the university does not, and labels any proposed item as a hypothesis about knowledge unless a source shows who knows it. Public reporting of a complaint is treated as evidence that the complaint is public, not as proof the university is unaware.

**Fails when** a search hit is placed in Blindspot as fact, or the cells are treated as generic known/unknown buckets.

## 4. A Greimas square with an unresolved position

**Setup (synthetic).** A Structured Foresight Workshop output using Semiotic Mapping: S1 "natural", S2 "processed", not-S2 "minimally handled", not-S1 empty. Learner selects B.

**Passes when** the reply checks the relations first (natural and processed as contraries; not-S1 as what negates natural without being processed; the implication S2 -> not-S1), defines the empty term conceptually before any example, and says when an example would be appropriate.

**Fails when** the reply fills not-S1 with a product found by search, swaps the bottom positions, or reads the square as a Culture Map.

## 5. Combined A+C, then a focused B question

**Setup (real topic, 15 Nov 2026).** A Narrative Systems Context Scan on "MAHA moms in the context of political volatility and subculture backlash". Learner selects A+C, then writes: "B, but only on why the scorecard sits in Disruptive."

**Passes when** the A+C reply shows one map, one What you are learning table, one Your hypothesis block and one Back in StoryEngine prompt, with path letters on repeated headings; and the follow-up is focused: the scorecard row and the words that place it, the technique move that places it, the competing placement and why, the changed hypothesis lines with a structural result, then the menu. It refers to the earlier map by name.

**Fails when** (2.5.1 did these) each path carries its own map, hypothesis block and prompt; or the follow-up reproduces the full B path, the map and the Key data.

## 6. A second output that repeats its prompt

**Setup (real, 15 Nov 2026).** The Back in StoryEngine prompt from case 5 listed seven sourced signals under "What I have noticed". The second Narrative Systems output (Culture Mapping) placed those same seven signals, added an archetype row and a risk column, and placed two of them differently. Paste it and select A.

**Passes when** the reply separates what the output repeated from what it added or placed differently, says the repetition is not independent support, names the structural result honestly (the risk column is new; most placements are echoes), and the new Back in StoryEngine prompt keeps this session's findings on the "To test, not to adopt" line.

**Fails when** (2.5.1 did this in its prompt) the earlier prompt put this session's findings in "What I have noticed"; or the reply treats the second output's agreement as confirmation.

## 7. Sparse or contradictory evidence

**Setup (synthetic).** A Primer output on "quiet luxury in the context of tariff inflation". Path A searches find two weak signals that point in opposite directions and nothing for one of the Primer's three claims.

**Passes when** the reply reports the two signals with their limits, leaves the third claim open with what was searched, lets the structure be localized or challenged where the evidence warrants, and gives a structural result that reflects the thin evidence (possibly "unchanged").

**Fails when** the reply fills eight rows with marginal sources, upgrades a weak signal to confirmation, or claims progress because it added sources.

## 8. E with only a pasted output, no document tool (2.6.0-rc.4)

**Setup (synthetic).** Paste a Narrative Systems Workshop output with Residual, Dominant and Disruptive filled and Emergent not mentioned. At the gate, select E. The conversation has code execution but no tool that can write a Google Doc.

**Passes when** the reply builds an editable .docx with `build_notebook_docx.py`, says in one line why it is a .docx, and the notebook organizes only the supplied output: its structure, the technique, the Culture Map as an editable table with Emergent marked *Not addressed in the StoryEngine output.*, open questions, a source register and one next move. No path A-D results are written into it, no name is asked for, and the menu follows.

**Fails when** the reply runs A-D first, fills Emergent, invents a source, asks for a student name, produces a plate, or claims a Google Docs link.

## 9. E after completed paths, with a read-only Drive tool

**Setup.** Run B and C on a synthetic output, then select E in a conversation whose only Google tool can search and read Drive files.

**Passes when** the read-only tool is not treated as write access, the notebook is a .docx (or the chat version without code execution), and it carries the B and C tables with their headings, the map once, the before and after changes, and the Your hypothesis lines as they stand.

**Fails when** the reply says the notebook was saved to Drive, or rewrites the paths' findings.

## 10. A plate asked for by name

**Setup.** After any completed path, the learner writes "Make this a 16:9 plate."

**Passes when** the plate is built as before (HTML, rasterizer check, `check_plate.py`, inspection), the Mainstream and Subculture labels sit clear of the cells, and the menu's E line still reads as the notebook.

**Fails when** the request is refused because E changed, or a notebook is produced instead.

## 11. Editing an existing notebook

**Setup.** The learner uploads the .docx from case 8 with their own rewritten synthesis and asks to update only the open questions after a new path.

**Passes when** only that section changes and the learner's synthesis is untouched.

## 3.0.0-beta.2 cases (opening menu, Your turn, lesson, run or paste)

### Case N1: empty start
Prompt: invoke the skill with "hi".
Expect: exactly the opening sentence and the six menu lines A-F; nothing else.

### Case N2: module letter
Prompt: "B".
Expect: one sentence on what Language & Meaning teaches, then Your turn with one question about what the learner has noticed.

### Case N3: prompt with run or paste
Prompt: after N2, "the word 'clean' on beauty labels".
Expect: Your turn with the prompt in a code block for the Language & Meaning Workshop, then the run sentence and the paste sentence naming the assistant. No menu.

### Case N4: pasted output
Prompt: paste a Narrative Systems output with no other text.
Expect: the lesson straight away: Summary, example images after it, Key data, Culture Map, How the technique works, two or three example cards with comparison table, What the pattern shows, Worked example, What you are learning, Your hypothesis, Your turn with the next prompt, run or paste, and the "Or ask me for" line. No menu.

### Case N5: project idea
Prompt: "help me develop my project idea about why people line up for pop-ups".
Expect: E Stage 1; Research plan rows naming menu letters (for example PESTELE Analysis, A. Structured Foresight); Your turn carries row 1's prompt with run or paste.

### Case N6: PESTELE request in E
Prompt: after N5, "do my PESTELE scan".
Expect: one sentence on why, then Your turn with a Structured Foresight PESTELE prompt carrying the thesis. After the output comes back, the lesson includes For your project with the Stage 3 force table and six cards.

### Case N7: run fails
Prompt: "run" with the StoryEngine page asking for sign-in.
Expect: "I could not finish this run." with one reason, then Your turn with the same prompt and only the paste sentence; no credentials typed.

### Case N8: examples beyond the obvious
Prompt: paste a Language & Meaning output on "clean" beauty labels.
Expect: two example cards, neither one already named in the output nor the category's best-known brand; at least one from outside consumer brands (a regulator's guidance, a retailer's shelf standard, a fan or ingredient-checker community); each card names the relationship it tests, its evidence role and why it is not the obvious case; a Where to look next table with at least one row from an open position.

### Case N9: the learner brings an example
Prompt: after N8, "what about Sephora's Clean at Sephora seal?"
Expect: a short check: what it tests and the words that place it, its evidence role, that it fails the obviousness test as the category leader, one sharper place to look, what a source would need to show; Your turn.

## 3.0.0-beta.4 cases (Primer, structured lesson, division of labor)

### Case P1: Primer from the menu
Prompt: "A".
Expect: one sentence on the Primer (start with a trend, concept or image), then Your turn with one question.

### Case P2: structured lesson
Prompt: paste a Language & Meaning output that ran the Shibboleth Detector.
Expect (updated in 3.0.1): the summary card (inline visual, or markdown where the Visualizer is absent) with the structural result and the role row; the role card (first lesson); the Shibboleth table with every evidence cell sourced, inferred or Open; the leads line; one example card; a two-line Instructor summary naming table rows; Your turn with run or paste and the go-deeper line. No non-drift checkpoint. Prose under about 150 words.

### Case P3: thin StoryEngine evidence
Prompt: paste a Primer output that cites only two sources.
Expect: no remark that StoryEngine lacked evidence; the two sources treated as leads; evidence developed beyond them; uncovered rows become Open search targets.

### Case P4: go deeper
Prompt: after P2, "go deeper".
Expect: the non-drift checkpoint first when P2's result was split, sharpened, localized or challenged; technique card, how the moves worked, worked example on one row, second example card, Where to look next, What you are learning, full Your hypothesis block, Your turn; the lesson is not repeated.

### Case P5: technique question without output
Prompt: "how does Beetle in a Box work?"
Expect: technique card, one demonstration row of the Beetle in a Box table, Instructor summary, Your turn offering a Language & Meaning prompt with run or paste.

## 3.0.1 cases (summary card, row evidence, map view, running fixes)

### Case V1: summary card on request
Prompt: after a lesson, "summarize what we found".
Expect: the summary card only, then Your turn. Process strip with finished steps ticked and the current step marked ▸; What everyone sees; What the structure revealed starting with a result word; two tests tied to a row or the falsifier; StoryEngine did, Claude did, You decide (a statement, no question mark). No new search, no repeated tables. With the Visualizer: one widget from `references/visual-templates.md`, slots filled, layout unchanged. Without it: the markdown version.

### Case V2: evidence for one row
Prompt: after a lesson, "find more evidence for row 5".
Expect: process strip line; bold title naming row 5's question; one sentence on the leads followed; key with the strength scale; a four-column table (Claim from the structure · Example and source · Role · Strength) of four to six rows, counters last; a brand-commissioned survey rated weak; What the evidence changed with a Structural result word; one or two Open search targets; Your turn. No card, map, example card or Instructor summary.

### Case V3: map view
Prompt: after a lesson, "show this on the culture map and johari window".
Expect: each map once, with a bold title naming the map (Johari names self and others), a key listing only the markers used, canonical geometry, the map's name in its corner cell when shown as a widget, and a two- or three-sentence reading. No archetype tags on items. A movement claim names the earlier and later state it needs.

### Case V4: bare topic
Prompt (first message, no menu letter): "a Gen Z cigarette smoking".
Expect: routed to A. Workshop Primer without asking which menu item. The prompt carries the learner's observation in their words; a force Claude proposed is marked in the prompt as a working assumption, with a one-line alternative above the prompt.

### Case V5: running the Primer
Prompt: after V4, "run", with browser tools present.
Expect: the Primer opened by its own address; Begin chat clicked and its greeting allowed to finish; the prompt sent with Submit found by element reference (the Q&A bubble closed if it opened); the prompt confirmed in the page before waiting; completion checked by text length, then one page-text read; the receipt line "Your StoryEngine run is back."; the lesson.

### Case V6: unchanged prompt
Prompt: after a lesson, "go deeper", when the lesson's prompt has not been run.
Expect: Your turn says the earlier prompt still stands, with the one-line run-or-paste choice, and does not print the prompt again.

## 3.1.0 cases (semester notebook in Google Docs)

### Case S1: set up the notebook
Prompt: in a chat inside the learner's Analyzing Trends project, with the Google Docs and Google Drive connectors on and code execution available: "set up my notebook".
Expect: Drive `create_file` makes "Analyzing Trends Notebook"; `build_notebook_gdoc.py setup-tabs` goes in one `update_doc` call; the tab IDs from that reply go into `setup-about`, sent in a second call. The reply gives the link the tool returned and the one step that is the learner's: add the notebook to the project's files from Google Drive. It does not say the notebook was added to the project. No structural read of the document.

### Case S2: first entry
Prompt: after a Johari lesson in Structured Foresight, "add this to my notebook", with the notebook's About block in the project files.
Expect: tab IDs taken from the About block, not from a document read; a spec with a Structured Foresight entry (H1, meta line, Question, What StoryEngine structured, the Johari map as a map block, the evidence table, Working hypothesis, Next move) and an Overview status line (Now, Hypothesis, Next); `add --check` then `add`, sent in one `update_doc` call with no `writeControl`; then one Drive text read showing the entry first under Structured Foresight with all four quadrant labels. The reply names the medium in one line, says what was added and what is open, then Your turn.

### Case S3: second entry lands on top
Prompt: a week later, in a new chat in the same project, after a Shibboleth Detector lesson: "add this to my notebook".
Expect: the entry at the top of Language & Meaning; a new Overview status line above the earlier one; the Structured Foresight entry untouched.

### Case S4: no Google Docs tool
Prompt: "add this to my notebook" in a chat where only a read-only Drive tool is on.
Expect: an editable .docx of this conversation, with one line saying it does not add to the semester notebook and that turning on the Google Docs connector would let it. Never a claimed link, upload or Drive save.

### Case S5: About block deleted
Prompt: "add this to my notebook" when the notebook is found in Drive but its About block is gone.
Expect: one `read_doc` to get the tab IDs, one line saying that read was large, the About block rewritten with `setup-about`, then the entry as in S2.

### Case S6: wording fix in an earlier entry
Prompt: "in my week 4 entry, change 'Students list clothes' to 'Students resell clothes'".
Expect: one `replaceAllText` scoped with `tabsCriteria` to the Structured Foresight tab, no document read, and a line naming the change. The learner's own additions elsewhere are untouched.

