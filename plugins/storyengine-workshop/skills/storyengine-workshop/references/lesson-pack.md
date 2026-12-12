# Lesson pack: the core loop in one read

Read this file, and only this file, for the core loop of menu items A to E: writing the StoryEngine prompt, running it, and teaching the lesson from the output. SKILL.md is already loaded and still governs. The longer references stay for the moves they own: Go deeper, Example check and on-request passes (`paths.md`), the project (`project/`), the notebook, plates and the one-sheet, and `course-map.md` when a reply needs the lecture pairings, the template pages or the full Bayes vocabulary.

## Step budget

Students run this on the Pro plan, so every tool call costs time and allowance. Aim for these and no more:

| Stage | Tool calls |
| --- | --- |
| Write the prompt | None beyond this read |
| Run StoryEngine | About 6: load the browser tools in one search, tab context, open the assistant, the send script, the wait script (again only if it reports not done), one page-text read |
| Lesson | About 8: one grep for the technique's table row, one batch of three or four searches sent together, at most one page opened (for the example card), one image search, one render command, the Visualizer guidance once per conversation, one widget |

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

1. Load the browser tools in one search: tab context, navigate, javascript, page text.
2. Get the tab context, then open the assistant's address in this session's tab.
3. Run the send script with the approved prompt pasted between the backticks (escape any backtick or `${` in the prompt). Begin chat opens a new chat page, and that page can swap its message box a moment after it opens, so the script waits for the page, then tries up to three times, stopping as soon as a new user message appears; it never sends twice:

```js
await (async () => {
  const PROMPT = `PASTE THE APPROVED PROMPT HERE`;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  if (document.querySelector('input[type=password]')) return { ok: false, step: 'sign-in page' };
  if (/(^|; )__client_uat=0(;|$)/.test(document.cookie)) return { ok: false, step: 'signed out' };
  const begin = [...document.querySelectorAll('button')].find(b => /begin chat/i.test(b.textContent + ' ' + (b.getAttribute('aria-label') || '')));
  if (begin) begin.click();
  for (let i = 0; i < 40 && !location.pathname.includes('/chat/'); i++) await sleep(250);
  await sleep(1500);
  for (let i = 0; i < 40 && /Generating response|Composing answer/i.test(document.querySelector('[role=log]')?.innerText || ''); i++) await sleep(500);
  const users = () => document.querySelector('[role=log]')?.querySelectorAll('.is-user').length || 0;
  const users0 = users();
  window.__seRun = { assistants0: document.querySelector('[role=log]')?.querySelectorAll('.is-assistant').length || 0 };
  for (let attempt = 1; attempt <= 3; attempt++) {
    const ta = document.querySelector('textarea');
    if (!ta) { await sleep(1500); continue; }
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(ta, PROMPT);
    ta.dispatchEvent(new Event('input', { bubbles: true }));
    await sleep(400);
    document.querySelector('button[aria-label="Submit"]')?.click();
    for (let i = 0; i < 20; i++) { await sleep(250); if (users() > users0) return { ok: true, sent: true, attempt }; }
    await sleep(1500);
  }
  return { ok: false, step: 'prompt not confirmed in the conversation' };
})()
```

4. Run the wait script. It checks inside the page every 2 seconds for up to 40 seconds and returns `done: true` once the newest reply has stopped growing and shows its Copy or Retry controls. When it returns `done: false`, run it once more.

```js
await (async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const run = window.__seRun || { assistants0: 0 };
  const end = Date.now() + 40000;
  let last = -1, same = 0;
  while (Date.now() < end) {
    const l = document.querySelector('[role=log]');
    const msgs = l ? l.querySelectorAll('.is-assistant') : [];
    const busy = l && /Generating response|Composing answer/i.test(l.innerText);
    if (msgs.length > run.assistants0 && !busy) {
      const m = msgs[msgs.length - 1];
      const len = m.innerText.length;
      const controls = [...m.querySelectorAll('button')].some(b => /copy|retry/i.test(b.textContent + (b.getAttribute('aria-label') || '')));
      same = (len === last && controls) ? same + 1 : 0;
      last = len;
      if (same >= 2) return { done: true, chars: len };
    }
    await sleep(2000);
  }
  return { done: false, chars: last };
})()
```

5. Read the reply once with the page-text tool. Do not reprint it; it stays in the learner's tab. Leave the tab open.

**When a script reports a problem.** "prompt not confirmed": fall back once to the form tool on the message box and a click on the Submit button by element reference, then confirm. "signed out" or "sign-in page": a signed-out assistant page is blank, so open https://storyengine.scenariodna.com/ in the same browser and ask the learner to sign in there themselves, then reply **run** again. The built-in browser keeps its own sign-ins, separate from Chrome, so a learner's first run there usually needs this once. Before asking, check the browser's tab context: when the built-in browser's pane is hidden, ask the learner to bring it back in the Claude desktop app (Cmd+Shift+B on Mac, Ctrl+Shift+B on Windows) first. Never type a password or code. Anything else after one retry: the reply is **I could not finish this run.** [One line on why.] Your work is not lost. Then Your turn with the same prompt and the paste sentence only.

## 4. The lesson

**Parts, in order.**

1. After a run, the receipt: **Your StoryEngine run is back.** I ran the [assistant] with [technique]. The full response is in your StoryEngine tab.
2. One sentence saying the card and map follow, the map's key line, then **one widget** holding the summary card and the map: write `lesson.json` and run `python3 scripts/render_lesson_widget.py lesson.json`, passing the output to the Visualizer unchanged. Copy the command's printed output into the Visualizer call exactly as printed: never retype or edit the drawing by hand, and never print it to a file and read it back. A technique without a map gets the card alone. Without the Visualizer, give the markdown card and map from SKILL.md instead.
3. One image search for the example card (three to six words naming the example and the object), straight after the widget so the image sits under the analysis, never at the top.
4. The role card, first lesson of a conversation only (text below).
5. **Reading the map.** Two or three sentences: what StoryEngine placed, what this session added, any possible movement and what it still needs (the meaning at an earlier and a later state).
6. The relational table, its key on the line directly above.
7. The leads line: *Leads followed: N of M located*, naming any not found under the title given.
8. One line when a learning check fires (below); none otherwise.
9. One example card, with its key line above.
10. The Instructor summary: **What the technique is doing:** ... **In practice:** ..., naming rows of the table.
11. Your turn: the next prompt, the run-or-paste line, the go-deeper line.

Prose outside the widget, tables, card and Instructor summary stays under about 150 words, and the whole reply after the widget under about 600 words: the lesson's writing time is now the slowest part of the loop. No other headings.

**The technique's table.** Get only its section: `grep -A5 "### [Technique]" references/technique-tables.md`. It gives the columns, the Doing line and the In practice line. Four rows in a lesson (Go deeper may add more), the strongest relationship first and the most open last. Keep each evidence cell to one or two sentences with one or two sources. Every evidence cell holds a sourced item with linked source and date, an inference with the words that support it, or **Open:** a precise search target. The Primer often places nothing on the map; then head the space column **Culture Map space (inference)** and say in the reading that every placement is this session's.

**Evidence, lighter.** Write the row questions from the structure first. Send three or four searches together in one batch, then work from the search results. Open a full page only for the example card, or when a row's claim depends on a detail the results do not show. StoryEngine's scan sources are leads: count them for the leads line, and treat a thin spot as a search target, never as a fault in the output.

**Summary card slots** (`lesson.json` → `card`): `question`; `step` (2 for a lesson: Evidence current); `see`, `see_note` (the headline reading and where it circulates); `result` (Preserved, Sharpened, Split, Localized, Challenged or Unchanged); `revealed`, `revealed_note` (the posterior narrative in one factual sentence, then the evidence fact that moved it); `test_1`, `test_2` (each tied to a numbered row or the falsifier); `se_did`; `claude_did` (leads followed, what was added, any claim challenged); `you_decide` (the decision stated, never a question). Keep each slot to one short sentence.

**Map content** (`lesson.json` → `map`, the same shape `render_map_table.py` takes): `"map": "culture"` or `"johari"`, `"title"`, `"cells"` keyed `residual`, `dominant`, `disruptive`, `emergent` (or the Johari cells). Items start with **StoryEngine:** (and set `"storyengine_material": true`), ◐ with the words that place them, ● with source and date, or **Open:** a search target. An empty cell gets a `"status"` entry. No archetype tags on items.

**Learning checks.** Give one line only when one fires: the output answered a broader question than the learner's; it changed a fact the learner supplied; it presents something as observed that nobody supplied or sourced; it repeats this session's prompt (the echo: only additions and disagreements count as its own work); it stopped at its own menu (carry the right option into the next prompt).

**Example card.** Test one named row. Replace any candidate that appears in the output, is the first case anyone would name, or would fit any topic in the category; favor an institution, public space, policy, subculture, regional case or failed launch.

```
### 1. Name of the example, month and year

*Image set 1 (under the card and map above): what the image shows.* When the images do not show the example, say so and add **Look for:** one line.

**Source:** [Publisher, title](link), date · **Domain:** institution / public space / subculture / ...

Two or three sentences in your own words: what it is and what a person can observe.

**Tests:** the row. **Evidence role:** 🟢 confirms · 🟡 complicates · 🔴 counters, with one line on how.
**Why it is not the obvious case:** one line. **Limit:** what it cannot show.
```

Skip the image line for a minor, a private person, a film or series, licensed sports, fashion-magazine photography, an artwork reproduction or graphic content: write "No image shown."

**The role card** (first lesson only, as written):

> **How StoryEngine and Claude work together.** StoryEngine is the structure. It organizes signals into patterns, tensions and a first hypothesis, using a quick initial scan of sources. Claude takes that structure as the plan for research: it follows the sources up, finds new evidence for each relationship, and shows where the evidence supports, complicates or counters the pattern. You decide what holds. A thin spot in StoryEngine's evidence is where your research starts.

**Without live search.** Say so in one line; every evidence cell becomes **Open:** with a search target; skip the image search, the example card and the leads line; the card's result is Unchanged.
