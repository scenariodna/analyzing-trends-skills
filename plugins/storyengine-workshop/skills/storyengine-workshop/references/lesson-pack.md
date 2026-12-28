# Lesson pack: the core loop in one read

Read this file, and only this file, for the core loop of menu items A to E: writing the StoryEngine prompt, running it, and teaching the lesson from the output. SKILL.md is already loaded and still governs. The longer references stay for the moves they own: Go deeper, Example check and on-request passes (`paths.md`), the project (`project/`), the notebook, plates and the one-sheet, and `course-map.md` when a reply needs the lecture pairings, the template pages or the full Bayes vocabulary.

## Step budget

Students run this on the Pro plan, and ChatGPT returns a full lesson in under two minutes. Speed comes from fewer rounds and calls sent side by side, never from dropping a part of the lesson or doing less research. A lesson should never run much past 3 minutes.

1. **One round before sending, all calls in parallel in the same turn:** read this file whole in one command (`cat references/lesson-pack.md`), load the browser skill, and load the browser tools in one tool search (tab context, navigate, javascript, page text). Nothing else before the send: no other references, no web searches, no memory or past-chat lookups, no reading earlier StoryEngine chats.
2. **Write the prompt and send it** in the next turn: tab context, open the assistant's address, run the send script (section 3).
3. **While StoryEngine writes, do four things in one step, as parallel calls:** run the wait script, get the technique's table row (`grep -A5 "### [Technique]" references/technique-tables.md`), load the Visualizer guidance once per conversation (`read_me` with the interactive module), and send the evidence batch: one search per table row (four) and one for the example card, worded from the artifacts and forces named in the prompt.
4. **One wait at a time, then read at once.** Never queue a second wait or the page read in the same batch, because the batch holds everything until its last call returns; the follow-up searches and pages (step 5) are the only calls that go beside a wait. When a wait returns done, read the page in the next call. Then post one sentence to the learner: StoryEngine's central reading in its own words.
5. **One follow-up round, everything in it sent together, ideally while StoryEngine is still writing.** When the first batch is back, list every follow-up the lesson needs in one go: searches for rows the first batch left thin, searches for the original publisher of any copy, a search to confirm a date or figure, and every page to open (the example card's, and any whose detail a row depends on). Send them all as parallel calls in one step, alongside the next wait if StoryEngine is still writing (the research then fills StoryEngine's silence instead of following it), or straight after the page read if the reply is already in. When the reply itself raises something the follow-up did not cover, one last round after the read takes it, again all together. No round beyond that: a row still unsettled is **Open:** with a precise search target. The research is the same as before; it arrives in two or three rounds instead of several, mostly during the wait.
6. **One command for the widget, then the lesson.** Write `lesson.json` and render it in the same command; pass the printed output to the Visualizer exactly as printed, once. Copy the shape of the filled `lesson.json` in section 4. If the script refuses the file it lists every problem at once: fix them all and render once more, never a third time. Never re-render to improve wording, never open the scripts to learn the slot shapes. Then the image search and the rest of the lesson.

| Stage | Tool calls |
| --- | --- |
| Before sending | One parallel round: this file, the browser skill, the browser tools |
| Run StoryEngine | Tab context, open the assistant, the send script, one wait at a time until done, one page-text read |
| Lesson | Sent with the first wait: the technique row, the Visualizer guidance, the first search batch. After the read: one follow-up round (searches and pages together), one render command, one widget, one image search |

**Timing a run.** When the learner or instructor asks to time the run, read the clock (`date +%T`) at each mark and end the lesson with one line: `Timing: instructions read [m:ss] · sent [m:ss] · first searches back [m:ss] · StoryEngine done [m:ss] · reply read [m:ss] · second searches back [m:ss or none] · widget command done [m:ss] · widget drawn [m:ss] · lesson finished [m:ss]`, counted from the first clock reading. Take each reading in the same call that finishes the step. Never estimate a mark: write "not taken" if it was missed. Leave the line out when nobody asked.

No screenshots unless a script reports a state it cannot read. No natural-language find on StoryEngine pages: the sidebar lists every past chat and floods the result.

## 1. Menu items, assistants and first techniques

| Menu | Assistant and address | First technique to run | Module floor |
| --- | --- | --- | --- |
| A | Primer: https://storyengine.scenariodna.com/gpt5/cultural-intel-primer | Its core analysis ("Run your core analysis"); "Expand the analysis" deepens one detail | None |
| B | Structured Foresight Workshop: https://storyengine.scenariodna.com/gpt5/module-one-structured-foresight | PESTELE Analysis; Bayes Theorem for a stated hunch; Johari Window Dynamics or Diagnostic Techniques for a group or institution | 1 |
| C | Language & Meaning Workshop: https://storyengine.scenariodna.com/gpt5/module-two-language-meaning | Semiotic Pattern Scan; Visual Codes Lab for an image; Shibboleth Detector for insider words | 2 |
| D | Narrative Systems Workshop: https://storyengine.scenariodna.com/gpt5/module-four-narrative-systems | Context Scan; a story-space Narrative Deep Dive once the spaces are known | 3 |
| E | Speculative Futures Workshop: https://storyengine.scenariodna.com/gpt5/module-three-speculative-futures | Scan-to-Horizons; Futures Cone Builder | 4 |

The D and E addresses carry each other's module numbers; match by the assistant's name on the page. Horizons: near-term about 5 years, long-term 20 years or more. Recommendations stay inside the learner's module and earlier ones.

## 2. The prompt

```
Technique: [technique, as the lecture names it; leave out for the Primer]
Run this technique now on the topic below. Do not show the menu or ask setup questions first.
Topic: [topic] in the context of [force]
Force status: [only when Claude proposed the force: a working assumption to test, with the one-line alternative]
What I have noticed: [the learner's observation, in their words]
My current hypothesis: [the learner's prior, if they have one]
Structural question: [a tension or placement to work on, phrased as a question]
To test, not to adopt: [at most three sourced facts from this session, each dated]
Bring back: [what the technique produces], and anything you would place or read differently from the material above, with the words that place it
```

Leave out empty lines. The learner's lines hold only the learner's words; this session's facts go on the To test line and its interpretations go in the Structural question as questions. Status after a handoff is "waiting for your run". Never write a stand-in for the assistant's output.

## 3. Running StoryEngine (the learner replied "run")

"run" approves the prompt in that Your turn block, once, to the assistant it names. The learner signs in themselves; if the page asks for a sign-in, stop and ask them to. Run one pass only: never pick an assistant menu option, never send a follow-up, never switch assistants.

1. The browser tools are already loaded from the round before sending.
2. Get the tab context, then open the assistant's address in this session's tab.
3. Run the send script with the approved prompt pasted between the backticks (escape any backtick or `${` in the prompt; send the prompt text only, with no code-fence label). It clicks Begin, waits until the new chat has settled (its first seconds can flash a message that then disappears), and if StoryEngine sent a "menu" message it waits for that answer too (a prompt sent while that answer is being written can get no reply at all). Then it clicks Submit once and confirms that StoryEngine took the message. If the prompt is already the last message in the conversation, it sends nothing and reports "already sent". It never sends twice:

```js
await (async () => {
  const PROMPT = `PASTE THE APPROVED PROMPT HERE`;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  // Wait up to 10 seconds for the page to finish loading (a message box or a Begin chat button).
  for (let i = 0; i < 40 && !document.querySelector('textarea') && ![...document.querySelectorAll('button')].some(b => /^\s*begin( chat)?\s*$/i.test(b.textContent || '')); i++) await sleep(250);
  if (document.querySelector('input[type=password]')) return { ok: false, dispatched: false, step: 'sign-in page' };
  if (/(^|; )__client_uat=0(;|$)/.test(document.cookie)) return { ok: false, dispatched: false, step: 'signed out' };
  const begin = [...document.querySelectorAll('button')].find(b => /^\s*begin( chat)?\s*$/i.test(b.textContent || b.getAttribute('aria-label') || ''));
  if (begin) begin.click();
  for (let i = 0; i < 40 && !location.pathname.includes('/chat/'); i++) await sleep(250);
  await sleep(1500);
  for (let i = 0; i < 40 && /Generating response|Composing answer/i.test(document.querySelector('[role=log]')?.innerText || ''); i++) await sleep(500);
  const isMenuOnly = () => { const l = document.querySelector('[role=log]'); const u = l ? [...l.querySelectorAll('.is-user')] : []; return u.length > 0 && u.every(e => /^\s*menu\s*$/i.test(e.innerText)); };
  // Let a new chat settle: the message box is there and the conversation has stopped changing for 3 seconds.
  // Some StoryEngine versions also send "menu" by themselves; if one appears, wait for its answer so it is not read as the reply to the prompt.
  const counts = () => { const l = document.querySelector('[role=log]'); return l ? l.querySelectorAll('.is-user').length + ':' + l.querySelectorAll('.is-assistant').length : 'none'; };
  let prev = counts(), still = 0;
  for (let i = 0; i < 40 && still < 6; i++) { await sleep(500); const c = counts(); still = (c === prev && document.querySelector('textarea')) ? still + 1 : 0; prev = c; }
  if (!document.querySelector('textarea')) return { ok: false, dispatched: false, step: 'session not ready' };
  if (isMenuOnly()) {
    const done = () => { const a = [...(document.querySelector('[role=log]')?.querySelectorAll('.is-assistant') || [])].pop(); return a && [...a.querySelectorAll('button')].some(b => /copy|retry/i.test(b.textContent + (b.getAttribute('aria-label') || ''))) && !/Generating response|Composing answer/i.test(document.querySelector('[role=log]')?.innerText || ''); };
    for (let i = 0; i < 120 && !done(); i++) await sleep(500);
    if (!done()) return { ok: false, dispatched: false, step: 'assistant not responding' };
    await sleep(1000);
  }
  const log = () => document.querySelector('[role=log]');
  const users = () => log()?.querySelectorAll('.is-user').length || 0;
  const norm = t => (t || '').replace(/\s+/g, ' ').trim();
  const lastUser = [...(log()?.querySelectorAll('.is-user') || [])].pop();
  if (lastUser && norm(lastUser.innerText) === norm(PROMPT)) {
    const after = [...(log()?.querySelectorAll('.is-user,.is-assistant') || [])].slice(-1)[0];
    window.__seRun = { assistants0: (log()?.querySelectorAll('.is-assistant').length || 0) - (after && after.classList.contains('is-assistant') ? 1 : 0), waits: 0 };
    return { ok: true, sent: false, dispatched: false, step: 'already sent; wait for or read the reply instead' };
  }
  const users0 = users();
  let dispatched = false;
  window.__seRun = { assistants0: document.querySelector('[role=log]')?.querySelectorAll('.is-assistant').length || 0, waits: 0 };
  for (let attempt = 1; attempt <= 3; attempt++) {
    const ta = document.querySelector('textarea');
    if (!ta) { await sleep(1500); continue; }
    if (dispatched) break;
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(ta, PROMPT);
    ta.dispatchEvent(new Event('input', { bubbles: true }));
    await sleep(400);
    const submit = document.querySelector('button[aria-label="Submit"]');
    if (!submit) return { ok: false, dispatched: false, step: 'no Submit button; nothing was sent' };
    dispatched = true;
    submit.click();
    // Confirm by any sign that StoryEngine took the message: a new user message, the box cleared, or a reply starting.
    const took = () => users() > users0 || !(document.querySelector('textarea')?.value || '').trim() || /Generating response|Composing answer/i.test(log()?.innerText || '') || (log()?.querySelectorAll('.is-assistant').length || 0) > window.__seRun.assistants0;
    for (let i = 0; i < 40; i++) { await sleep(250); if (took()) return { ok: true, sent: true, dispatched: true, confirmed: true, attempt }; }
    return { ok: false, dispatched: true, confirmed: false, step: 'prompt not confirmed: read the chat, do not send again' };
  }
  return { ok: false, dispatched, confirmed: false, step: dispatched ? 'prompt not confirmed: read the chat, do not send again' : 'session not ready' };
})()
```

4. Run the wait script. It checks the page every 2 seconds for up to 40 seconds and returns `state: complete` only once the newest reply has stopped growing, shows its Copy or Retry controls and has at least 200 characters (a Copy button on an empty or error message is not a finished reply). Otherwise run it again, up to eight times, with one short line to the learner after each ("StoryEngine is still writing, about 2,400 characters so far."). Since StoryEngine moved to GPT-6.2 a reply often starts only after about two minutes of silence: after the first minute, tell the learner once that StoryEngine takes about three minutes per run, and keep waiting. **Never reload, leave or close the StoryEngine tab while it is writing:** StoryEngine saves a new chat only when its first reply finishes, so a reload loses the run.

```js
await (async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const run = window.__seRun || { assistants0: 0 };
  // A real reply runs to thousands of characters. Copy and Retry buttons also appear on empty, short and error
  // messages, so they never prove a finished reply on their own.
  const MIN_REPLY = 200;
  const ERROR = /something went wrong|an error occurred|error generating|failed to (generate|respond|load|fetch)|network error|request failed|try again later/i;
  const look = () => {
    const l = document.querySelector('[role=log]');
    const msgs = l ? [...l.querySelectorAll('.is-assistant')] : [];
    const m = msgs.length > run.assistants0 ? msgs[msgs.length - 1] : null;
    const text = m ? (m.innerText || '').trim() : '';
    return {
      busy: !!(l && /Generating response|Composing answer/i.test(l.innerText || '')),
      chars: text.length,
      controls: !!m && [...m.querySelectorAll('button')].some(b => /copy|retry/i.test((b.textContent || '') + (b.getAttribute('aria-label') || ''))),
      error: text.length < 2000 && ERROR.test(text),
      signedOut: /(^|; )__client_uat=0(;|$)/.test(document.cookie)
    };
  };
  const end = Date.now() + 40000;
  let last = -1, same = 0, o = look();
  while (Date.now() < end) {
    o = look();
    same = (o.chars === last && !o.busy && o.controls) ? same + 1 : 0;
    last = o.chars;
    // A settled message under MIN_REPLY may be a placeholder: keep watching for the full 40 seconds.
    if ((same >= 2 && o.chars >= MIN_REPLY) || o.signedOut || (o.error && !o.busy)) break;
    await sleep(2000);
  }
  const settled = same >= 2;
  const state = o.signedOut ? 'signed_out'
    : (o.error && !o.busy) ? 'error'
    : o.busy ? (o.chars ? 'partial' : 'pending')
    : !settled ? (o.chars ? 'partial' : 'no_text')
    : o.chars < MIN_REPLY ? 'short'
    : 'complete';
  run.waits = (run.waits || 0) + 1; window.__seRun = run;
  return { state, done: state === 'complete', waits: run.waits, chars: o.chars, writing: o.chars > 0, busy: o.busy, signedOut: o.signedOut };
})()
```

5. Read the reply once with the page-text tool. Do not reprint it; it stays in the learner's tab. Leave the tab open.

**When a script reports a problem.** Read `references/storyengine-browser-run.md` (shared with StoryEngine Integration) for the full handling. In short: nothing was sent when the send script reports `dispatched: false` (session not ready: reload the assistant page once and send once; signed out: see below; assistant not responding: keep the prompt and offer to try later). After an attempted send, follow "After you press send" in `storyengine-browser-run.md` and `scripts/run_state.py`: no automatic resend once Submit may have been pressed (silence, an empty chat after a reload, a sign-out, an error line or a Copy button prove nothing); wait at most eight times (about five minutes); then keep the chat and its link and let the person choose to wait, resend once in a new chat, or paste it themselves. "signed out" or "sign-in page": a signed-out assistant page is blank, so open https://storyengine.scenariodna.com/ in the same browser and ask the learner to sign in there themselves, then reply **run** again. The built-in browser keeps its own sign-ins, separate from Chrome, so a learner's first run there usually needs this once. Before asking, check the browser's tab context: when the built-in browser's pane is hidden, ask the learner to bring it back in the Claude desktop app (Cmd+Shift+B on Mac, Ctrl+Shift+B on Windows) first. Never type a password or code. When a run cannot finish, the reply is **I could not finish this run.** [One line on why.] Your work is not lost. Then Your turn with the same prompt and the paste sentence only.

## 4. The lesson

**Parts, in order.**

1. After a run, the receipt: **Your StoryEngine run is back.** I ran the [assistant] with [technique]. The full response is in your StoryEngine tab.
2. One sentence saying the card and map follow, the map's key line, then **one widget** holding the summary card, the map, the research record and the option cards: write `lesson.json` with the `card`, `map`, `record` and `options` slots (slot shapes and record rules: **Record and option slots**, below; nothing else to open) and run `python3 scripts/render_lesson_widget.py lesson.json`, passing the output to the Visualizer unchanged. Copy the command's printed output into the Visualizer call exactly as printed: never retype or edit the drawing by hand, and never print it to a file and read it back. A technique without a map gets the card alone. Where the Visualizer is available, always draw this widget. Only without it, use the markdown card and map exactly as written under "Markdown version" in `references/visual-templates.md`; never build a card of your own from the slot list. When the StoryEngine run or the lesson is done in a thread or other background task without the Visualizer, that task returns the card's slots (`lesson.json`), and the conversation the learner reads draws the widget; the markdown card is used only when that conversation has no Visualizer either.
3. One image search for the example card (three to six words naming the example and the object), straight after the widget so the image sits under the analysis, never at the top.
4. The role card, first lesson of a conversation only (text below).
5. **Reading the map.** Two or three sentences: what StoryEngine placed, what this session added, any possible movement and what it still needs (the meaning at an earlier and a later state).
6. The relational table, its key on the line directly above.
7. The evidence line: what this session searched and added, and which searches have placed nothing yet; never a count of StoryEngine's cited sources.
8. One line when a learning check fires (below); none otherwise.
9. One example card, with its key line above.
10. The Instructor summary: **What the technique is doing:** ... **In practice:** ..., naming rows of the table.
11. The research record and the option cards are in the widget: never write them again as prose, tables or lists. First lesson of a conversation only, one line before Your turn: *Professional foresight work keeps three running records: competing hypotheses, the Johari Window and the Culture Map. Each lesson updates them.*
12. Your turn (then, last of all, any lines the learner asked to have at the end): the Suggested card's technique prompt, the run-or-paste line, then *Reply with a technique name from the cards and I will write that prompt instead. Techniques from earlier modules work too.*, then the go-deeper line. First lesson of a conversation only, Your turn's one question is: *Keep this record as a notebook you can add to and share? Reply yes.*

Prose outside the widget, tables, card and Instructor summary stays under about 150 words, and the whole reply after the widget under about 600 words, not counting the research record's tables or the option cards: the lesson's writing time is now the slowest part of the loop. No other headings.

**The technique's table.** Get only its section: `grep -A5 "### [Technique]" references/technique-tables.md`. It gives the columns, the Doing line and the In practice line. Four rows in a lesson (Go deeper may add more), the strongest relationship first and the most open last. Keep each evidence cell to one or two sentences with one or two sources. Link the original publisher, never a syndicated or aggregator copy (Yahoo, MSN, AOL, a regional edition such as businessinsider.nl, or a wire story reprinted on another site). When a result is a copy, search for the original by its headline or author in the follow-up round and cite that. If the original still cannot be found, use a different source for the row, or make the row **Open:** with the original as the search target; never link the copy. Link the article's own address, never a short or numbered form such as `?p=`. Every evidence cell holds a sourced item with linked source and date, an inference with the words that support it, or **Open:** a precise search target. The Primer often places nothing on the map; then head the space column **Culture Map space (inference)** and say in the reading that every placement is this session's.

**Evidence.** Write the row questions from the structure first, then send one search per row and one for the example card together in the first batch, and work from the search results. Everything that needs a second look (a thin row, an original publisher, a date, a page whose detail a row depends on) goes into the one follow-up round, sent together. StoryEngine's scan sources are leads: follow what they point to, and never count them or report them as found or missing. Where StoryEngine cites few sources, that row is a search target for this session, never a fault in the output; StoryEngine is the structure tool and this session brings the evidence.

**Summary card slots** (`lesson.json` → `card`): `question`; `step` (2 for a lesson: Evidence current); `see`, `see_note` (the headline reading and where it circulates); `result` (Preserved, Sharpened, Split, Localized, Challenged or Unchanged); `revealed`, `revealed_note` (the posterior narrative in one factual sentence, then the evidence fact that moved it); `test_1`, `test_2` (each tied to a numbered row or the falsifier); `se_did`; `claude_did` (what this session searched and added, any claim challenged; never what StoryEngine's sources lacked); `you_decide` (the decision stated, never a question). Keep each slot to one short sentence.

**Map content** (`lesson.json` → `map`, as in the example below): `"map": "culture"` or `"johari"`, `"title"`, `"cells"` keyed `residual`, `dominant`, `disruptive`, `emergent` (or the Johari cells), each a list of plain strings. Items start with **StoryEngine:** (and the map sets `"storyengine_material": true`), ◐ with the words that place them, ● with source and date, or **Open:** a search target. An empty cell is left out of `cells` and gets a `"status"` entry (`"not_analyzed"`, or `{"status": "target", "target": "..."}`). No archetype tags on items.

**A filled `lesson.json`.** Copy this shape and write this topic's own content; no other file is needed for a lesson. It renders as is (the skill's tests check it):

```json
{
  "card": {"question": "museums in the context of shrinking public funding", "step": 2,
    "see": "Museums are dying.", "see_note": "Arts press after the 2025 budget cuts.",
    "result": "Split", "revealed": "Visits hold while the institution behind them thins.",
    "revealed_note": "Attendance recovered as staff and opening hours were cut.",
    "test_1": "Row 2 against row 3: are free days filling or emptying?",
    "test_2": "Falsifier: attendance falls where funding held.",
    "se_did": "Diagnostic structure: four hypotheses and a first comparison.",
    "claude_did": "Added attendance and staffing reports; checked what the decline figure measures.",
    "you_decide": "Whether the visit or the institution is the story."},
  "map": {"map": "culture", "title": "Culture Map: museums", "storyengine_material": true,
    "cells": {
      "residual": ["◐ Free-entry rules, from the output's 'public mission'"],
      "dominant": ["StoryEngine: 'the weekend visit as ritual'"],
      "emergent": ["● Pop-up galleries in empty shops (Publisher, Mon YYYY)", "Open: visitor ages, before and after"]},
    "status": {"disruptive": "not_analyzed"}},
  "record": {
    "evidence": ["attendance", "staff cuts", "free days", "pop-ups"],
    "hypotheses": [
      {"text": "Museums as we know them are dying", "prior": true, "marks": ["✕", "●", "◐", "–"]},
      {"text": "StoryEngine: the visit holds, the institution thins", "lead": true, "marks": ["●", "●", "●", "◐"]},
      {"text": "Culture moves out of the building", "marks": ["◐", "–", "?", "●"]},
      {"text": "Funding cuts are temporary", "marks": ["–", "◐", "✕", "–"]}],
    "reading": "The visit holds; a fall in attendance where funding held would change the lead.",
    "johari": {"self": "museums", "others": "visitors and funders", "arena": "Attendance is back (row 1).",
      "facade": "Hours cut quietly (row 2).", "blind": "Hypothesis: younger visitors see pop-ups as museums.",
      "unknown": "Open: what closures do to nearby schools."}},
  "options": {"cards": [
    {"title": "A · Test your hunch", "suggested": true, "why": "row 3 is the weakest", "outcome": "the strongest rival reading",
     "items": [{"name": "Contrarian techniques", "note": "the case that museums are dying"}], "grows": "competing hypotheses"},
    {"title": "B · Read what it means", "outcome": "the codes in 'public mission'",
     "items": [{"name": "Semiotic mapping", "note": "museum against pop-up"}], "grows": "the Culture Map"},
    {"title": "C · See the forces and blind spots", "outcome": "who is left out",
     "items": [{"name": "Johari Window dynamics", "note": "what museums keep back"}], "grows": "the Johari Window"}]}
}
```

`evidence` gives two or three words per table row, one mark each. The first hypothesis is the learner's prior in their words; one from the output starts with **StoryEngine:** in its words; the rest are ones the evidence adds. Hypothesis text carries no number or H label: the record numbers its rows H1 (the prior) onward, and the lesson's table can refer to them by those numbers.


One mark per evidence row: ● consistent, ◐ mixed, ✕ inconsistent, – no bearing, ? open. One row leads. When the learner asked to judge the evidence themselves, every mark is `?`, no row has `"lead"`, two rows (the story and its rival) are enough, and `reading` says what would help them choose. Four to six hypotheses, never probabilities. In the Johari Window, self is the subject of inquiry, never the learner. Arena is what both know, façade what the subject keeps back, blind spot what others see that it does not, unknown what neither knows; each entry cites a row, or is a hypothesis or Open with a search target. After the first lesson add `"show"` (the structure that changed) and `"status"` (one line for each other structure). Structured Foresight cards: **Test your hunch** (Bayesian narrative model; Diagnostic techniques; Contrarian techniques; grows competing hypotheses), **Read what it means** (Explicit vs Implicit codes; Semiotic mapping; grows the Culture Map), **See the forces and blind spots** (PESTELE Analysis; Johari Window dynamics; grows the Johari Window). For the other modules' cards, get only the table: `grep -A6 "| Workshop | Test your hunch" references/course-map.md`.

**Learning checks.** Give one line only when one fires: the output answered a broader question than the learner's; it changed a fact the learner supplied; it presents something as observed that nobody supplied or sourced; it repeats this session's prompt (the echo: only additions and disagreements count as its own work); it stopped at its own menu (carry the right option into the next prompt).

**Example card.** Test one named row. Replace any candidate that appears in the output, is the first case anyone would name, or would fit any topic in the category; favor an institution, public space, policy, subculture, regional case or failed launch.

```
### 1. Name of the example, month and year

*Images: what they show, in one plain line.* When they do not show the example, add **Look for:** what would show it, in one line, instead of saying what is missing.

**Source:** [Publisher, title](link), date · **Domain:** institution / public space / subculture / ...

Two or three sentences in your own words: what it is and what a person can observe.

**Tests:** the row. **Evidence role:** 🟢 confirms · 🟡 complicates · 🔴 counters, with one line on how.
**Why it is not the obvious case:** one line. **Limit:** what it cannot show.
```

Skip the image line for a minor, a private person, a film or series, licensed sports, fashion-magazine photography, an artwork reproduction or graphic content, and when no usable image comes back: leave the line out entirely and write nothing about the missing image.

**The role card** (first lesson only, as written):

> **How StoryEngine and Claude work together.** StoryEngine is the structure. It organizes signals into patterns, tensions and a first hypothesis, using a quick initial scan of sources. Claude takes that structure as the plan for research: it follows the sources up, finds new evidence for each relationship, and shows where the evidence supports, complicates or counters the pattern. You decide what holds. Where StoryEngine cites few sources is where your research starts.

**The signal sheet: when the learner asks for more evidence than a lesson holds.** A request for signals across every force (for example, a news signal and a social signal for all seven PESTELE letters) gets the evidence first and the lesson second, so the first reply comes back quickly. Everything before the send stays the same.

1. Send one search batch with the first wait: one search per force, seven for PESTELE, in place of three or four. Word each one to bring back people as well as news (a petition, an event listing, a post, a practice). No second batch.
2. Work from the search results. Open at most two pages, together, and only when a date or a claim is not in the results.
3. The reply is the receipt, the key, one table and four short lines, with no widget, image, example card or role card. The table is **Force · News signal · Social signal · Pressure on the tension**, one row per force. Each signal is one or two sentences with its date and one link to the original publisher. A signal the batch did not find is **Open:** with a precise search target.
4. Under the table: which force presses hardest and why; the evidence line; one line on any signal that is about something nearby rather than the topic itself; then Your turn, which holds only: *Reply **lesson** for the map, the research record and what this means for your hypothesis. Reply with a letter's name to fill or strengthen that row.*
5. On "lesson", give the full lesson from this evidence, with no new StoryEngine run and no new searches. The five checks in SKILL.md apply to that reply.

A request for one technique with no evidence count gets the normal lesson.

**Without live search.** Say so in one line; every evidence cell becomes **Open:** with a search target; skip the image search, the example card and the evidence line; the card's result is Unchanged.
