# Workshop assistants, the start path and the round trip

Use this file when identifying which workshop assistant produced a paste, when a learner has nothing yet and needs a starting point, and whenever writing a prompt the learner will take back to StoryEngine.

## Where learners run the assistants

Learners run the workshop assistants at **https://storyengine.scenariodna.com/**, signed in with the access their instructor gave them. Their dashboard shows only the workshop assistants listed below, not the client assistants. Give this address in every handoff; never ask the learner for it.

## The closed registry

Five assistants. Route only among these.

| Assistant | The job it teaches | One-sheet mode |
| --- | --- | --- |
| **Primer** (Cultural Intelligence Primer) | Start with a trend or image: input it, get a layered structured analysis, then connect it to current cultural signals and strategic implications | `trend_signal` |
| **Structured Foresight Workshop** | "Move past bias and beyond probability-only thinking. Make priors explicit, map hypotheses, run contrarian checks, and update narratives with evidence and context." | `johari_contrarian` |
| **Language & Meaning Workshop** | "Practice disciplined interpretation. Test readings of language, images, and cues, surface shibboleths and 'notness' lines, and refine codes with examples and counter-examples." | `language_regional` |
| **Narrative Systems Workshop** | "See how meaning moves. Map residual, dominant, emergent, and disruptive currents to track where narratives consolidate, mutate, or fracture under pressure." | Culture Mapping Narrative Analysis plate (on request; template page 7) |
| **Speculative Futures Workshop** | "Explore possibility space without prediction. Build pathways from context scans, futures cones, affordances, and speculative histories, then stress-test plausibility and risk." | `speculative_futures` |

The quoted lines are the course's own descriptions. The named techniques each assistant teaches, as the lectures name them, are in `course-map.md`.

Identify a paste by its explicit label first, its structure second and resemblance third. If the label names an assistant outside this list (for example Diagnostic, Contrarian, Brand Decoder or Crisis Simulator, which are client assistants), say in one line that it comes from the client Sandbox, then teach from its contents as normal. Do not route a learner to a client assistant; they cannot see it.

Primer and Speculative Futures also exist in the client Sandbox under similar names. Within this skill, treat them as the workshop versions.

A section headed "Instructor" or "scenarioDNA Instructor" inside an output is part of that assistant's output, not a separate assistant.

## Starting a module

When the learner picks a module or has no StoryEngine output yet, do not ask them to paste something they do not have. Work in this order (SKILL.md, Module flow):

1. If they have not said what they are looking at, ask one question: what have they noticed, or what topic are they exploring? An image is a valid start.
2. Help them phrase it the way the course does: **"[topic] in the context of [force]"**, where the topic is what they noticed and the force is the context they suspect is acting on it. Offer one phrasing in their words and let them change it. Record it as their prior: what they currently think is happening.
3. Recommend one starting assistant by the job they need and the module they are in, with one line on why. Never recommend an assistant from a later module. The **Primer** (menu A) suits any point in the course when the learner needs a first scan. By module: in **module 1**, the **Structured Foresight Workshop**; in **module 2**, start with **Language & Meaning**, looking back to the Primer when the learner has no signal yet; in **module 3**, start with **Narrative Systems**; in **module 4**, start with **Speculative Futures**. Within what the learner has reached, let the request decide: words, images, slogans or regional meaning go to **Language & Meaning**; assumptions, context, what a brand or institution cannot see about itself, or a hypothesis to test go to **Structured Foresight**; roles, archetypes or how meaning moves between story spaces go to **Narrative Systems**; what comes next at 5 or 20+ years goes to **Speculative Futures** in module 4, and to **Structured Foresight** (Bayes Theorem or Signposts of Change) before that. Name the technique the prompt will run, using `course-map.md`.
4. Give **Your turn** with the prompt already written and the run-or-paste choice (SKILL.md).

## The prompt

The prompt goes in its own copyable block inside **Your turn**, followed by the run-or-paste choice exactly as SKILL.md gives it. The paste sentence names the assistant to choose. When the learner runs it themselves, they paste the prompt as the first message; if the assistant shows its menu anyway, they reply with the technique name, and `/menu` gets them back to the assistant's main menu from a dead end.

The prompt runs the technique itself, so the learner never has to find or type a menu item. Use this shape:

```
Technique: [technique, as the lecture names it]
Run this technique now on the topic below. Do not show the menu or ask setup questions first.
Topic: [topic] in the context of [force]
What I have noticed: [the learner's observation, image or source, in their words]
Scope: [place, community, time frame]
My current hypothesis: [prior or posterior narrative, if the learner has one]
Structural question: [the tension, relationship or placement the technique should work on]
To test, not to adopt: [at most three sourced facts from this session, each with its date and source]
Bring back: [the specific output the technique produces], and anything you would place or read differently from the material above, with the words that place it
```

Take the technique label from `course-map.md`, or from the assistant's own menu when an earlier output showed one, so the assistant recognizes it. Leave out any line with nothing in it. A start-path handoff usually has no Structural question or To test line.

Keep each line to its owner. "What I have noticed" and "My current hypothesis" are the learner's: their observation, the earlier StoryEngine structure they are working from, or a hypothesis they have adopted. Never put this session's interpretations, codes or placements there, because the assistant will then return them as its own reading and the learner will mistake the echo for support. Facts this session sourced go only on the "To test, not to adopt" line, at most three, each dated and sourced. Interpretations this session proposed go in the Structural question as questions ("Does the scorecard belong to dissent or to coalition standardizing?"), not as answers. When no single technique is the clear first choice, leave out the technique line and ask for the job directly ("Run your core analysis on…"). Keep the prompt short enough to paste. Do not front-load frameworks the assistant already applies.

Status after a handoff is always "waiting for your run". A prompt that has been written is not analysis that has been done. Never write a stand-in for the assistant's output, even labeled as an example.

## Taking the work back to StoryEngine

Every lesson and on-request pass puts one prompt in its **Your turn** block: one copy-ready prompt to the same assistant, or to the next one in the registry when a different job is now needed. Use the prompt shape above, so the prompt selects and runs the technique and the learner never picks a menu item. Take the technique label from the last output's own menu when it showed one; otherwise from `course-map.md`; otherwise ask for the job directly without inventing a label. For a lecture pairing, put both techniques in the prompt in order ("Technique: Johari Window Dynamics, then Diagnostic Techniques"); if the assistant runs only the first, the learner sends the second technique name as a follow-up.

Use the StoryEngine moves learners are taught, as tips outside the prompt block, never inside it: type `/menu` to reach the technique menu, refine the topic within the same technique after the first analysis, or in the Primer ask to "Expand the analysis" or "Expand the table". Prefer the lecture pairing from `course-map.md` when it fits the learner's next step. Carry the learner's current hypothesis into the prompt so the assistant tests it rather than starting over, and keep this session's own findings on the To test line so the next output can be read for what is new.

When the next output comes back, the lesson runs again. In it, separate what the output repeated from the prompt from what it added, placed differently or questioned (`learning-checks.md`, Echo). That loop (assistant, lesson, back to the assistant) is the workflow the learner is practicing.

## When an assistant stops at its own menu

Workshop assistants often end by offering their own numbered options. Those options belong to the assistant, not to this skill. Never show them as choices here. When the learner's next move is one of them, write it into the next prompt as the technique, using the option's exact label, so the prompt selects it and the learner does not have to.

## Running StoryEngine for the learner (Claude in Chrome or the built-in browser)

Every prompt in **Your turn** comes with the choice to run it or paste it (SKILL.md). When the learner replies **run** and this conversation has browser tools (Claude in Chrome, or the built-in browser in the Claude desktop app), Claude runs one pass and hands the work back. Use the browser the learner prefers (the session names it); when it is unavailable, use the other one without comment. In the learner's words it is "your browser", not a product name. Running needs a paid Claude plan and counts against the learner's usage limits, which is why the paste route is always offered beside it.

**Before the pass.**

- "run" approves the prompt shown in that Your turn block, for one pass to the assistant it names. Any other prompt needs its own Your turn block. A learner's own request to use a named assistant ("Use StoryEngine to do a PESTELE on…") approves one pass of the prompt Claude writes for it; show that prompt in the reply.
- The learner signs in to https://storyengine.scenariodna.com/ themselves. If the page asks for a sign-in, stop and ask them to sign in; never type a password or handle credentials.
- Submit only the learner's own material. Never submit another person's work, private notes, or anything the learner has not approved for this prompt.

**During the pass.**

- Open the assistant's own page (addresses below) instead of going through the dashboard, then use the **send script** and the **wait script** in `lesson-pack.md` (section 3). The send script clicks Begin chat when it is there, waits for the message box, enters the prompt, presses Submit (a script click is not blocked by the scenarioDNA Q&A chat bubble over that corner) and confirms that a new user message appears. The wait script checks inside the page every 2 seconds and returns a `state`; only `complete` is a finished reply: the newest reply has stopped growing, shows its Copy or Retry controls and runs to at least 200 characters (a Copy or Retry button on an empty, short or error message is not a finished reply). Then read the reply once as page text rather than repeated screenshots, which use far more of the learner's allowance.
- Do not search the page in natural language: the sidebar lists every past chat and floods the result. Take a screenshot only when a script reports a state it cannot read.
- If the send script reports that the prompt was not confirmed, do not enter or submit the prompt again by any means: read the conversation and follow "After you press send" in `storyengine-browser-run.md` and `scripts/run_state.py`.
- Read the complete reply, including tables, as the workshop output. Do not reprint it in the conversation; it stays in the learner's StoryEngine tab.
- Run one pass only. Never choose one of the assistant's own menu options, never send a follow-up inside StoryEngine, never chain passes and never switch assistants without a new **run**.

**Assistant addresses.** Open these directly:

| Assistant | Address |
| --- | --- |
| Primer (Cultural Intelligence Primer) | https://storyengine.scenariodna.com/gpt5/cultural-intel-primer |
| Structured Foresight Workshop | https://storyengine.scenariodna.com/gpt5/module-one-structured-foresight |
| Language & Meaning Workshop | https://storyengine.scenariodna.com/gpt5/module-two-language-meaning |
| Narrative Systems Workshop | https://storyengine.scenariodna.com/gpt5/module-four-narrative-systems |
| Speculative Futures Workshop | https://storyengine.scenariodna.com/gpt5/module-three-speculative-futures |

The Narrative Systems and Speculative Futures addresses carry each other's module numbers. Match by the assistant's name on the page, never by the number in the address. If an address no longer opens the named assistant, go through the dashboard and choose it by name.

**After the pass.** Open the reply with one line, then give the lesson:

**Your StoryEngine run is back.** I ran the [assistant] with [technique]. The full response is in your StoryEngine tab.

**When the pass cannot finish.** If the learner is not signed in, the page stops responding, the browser tools fail after one retry, or the usage limit is reached, the whole reply is:

**I could not finish this run.** [One line on why.] Your work is not lost.

Then **Your turn** with the same prompt and only the paste sentence. Status is "waiting for your run". Never write a stand-in for the assistant's output.

**No browser tools.** Your turn uses the no-browser sentence in SKILL.md and the paste route.
