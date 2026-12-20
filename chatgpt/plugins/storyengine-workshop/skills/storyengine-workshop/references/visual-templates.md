# Visual templates: the summary card and the maps

Read this before showing a summary card or a map. It holds the fixed templates for the chat's inline visual (the Visualizer, `show_widget`) and the markdown versions used where that tool is not available.

## When to use the visual layer

- **The Visualizer is available** (its `show_widget` tool is in the session): show the summary card and any map with these templates. Load its guidance (`read_me`) once per conversation, before the first widget, as the tool requires; say nothing about loading it.
- **It is not available** (Claude Code, some mobile views, a host without it): use the markdown version given under each template. Say nothing about the missing tool; the markdown carries the same content.
- Fill the slots. Never redesign the layout, add sections, change colors or add prose inside a widget. All explanation stays in the reply text, outside the widget.
- One summary card and each map at most once per reply. A widget is never repeated as markdown in the same reply.
- In a lesson, the card and its map go out as one widget: `python3 scripts/render_lesson_widget.py lesson.json` (slots in `lesson-pack.md`). The map's key line goes in the reply text directly above that widget.
- Write one short sentence before each widget that says what follows (the tool asks for this). Keys stay in the reply text, on the line directly above the widget they describe.

Cost: a filled summary card is about 1.5 KB and a map about 2 KB, a few hundred output tokens each. Loading the Visualizer guidance is a one-time input cost per conversation. Never render a card or map as an image, an artifact or SVG to save the reply.

## The summary card

Shown at the top of every lesson, and alone (with Your turn) when the learner asks to summarize what was found or where they are. Not shown before the first StoryEngine output exists.

### Template

```html
<h2 class="sr-only">Where this analysis stands: {QUESTION}</h2>
<style>.p{display:flex;flex-wrap:wrap;gap:4px 8px;font-size:13px;color:var(--text-secondary);margin:0 0 12px}.p b{font-weight:500;color:var(--text-primary)}.p .now,.p .now b{color:#D85A30}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}.c{background:var(--bg-neutral);border-radius:12px;padding:14px 16px}.c.f{border:1px solid #D85A30}.k{font-size:12px;color:var(--text-secondary);margin:0 0 6px}.c.f .k{color:#D85A30}.t{font-size:16px;line-height:1.45;margin:0 0 6px;color:var(--text-primary)}.d{font-size:13px;line-height:1.5;margin:0;color:var(--text-secondary)}.r{border-top:3px solid;padding-top:8px;font-size:13px;line-height:1.5;color:var(--text-secondary)}.r b{display:block;font-weight:500;color:var(--text-primary)}</style>
<div class="p">{STRIP}</div>
<div class="g">
<div class="c"><p class="k">What everyone sees</p><p class="t">{SEE}</p><p class="d">{SEE_NOTE}</p></div>
<div class="c f"><p class="k">What the structure revealed</p><p class="t">{RESULT}: {REVEALED}</p><p class="d">{REVEALED_NOTE}</p></div>
<div class="c"><p class="k">What to test next</p><p class="t" style="font-size:15px">{TEST_1}</p><p class="d">{TEST_2}</p></div>
</div>
<div class="g" style="margin-top:12px">
<div class="r" style="border-color:#1D9E75"><b>StoryEngine did</b>{SE_DID}</div>
<div class="r" style="border-color:#D85A30"><b>ChatGPT did</b>{CLAUDE_DID}</div>
<div class="r" style="border-color:#BA7517"><b>You decide</b>{YOU_DECIDE}</div>
</div>
```

`{STRIP}` is the process strip, one span per step with an arrow span between them. A finished step ends with ✓; the current step carries `class="now"` and starts with ▸; later steps are plain:

```html
<span><b>Signal</b> you ✓</span><span>→</span><span><b>Structure</b> StoryEngine ✓</span><span>→</span><span class="now">▸ <b>Evidence</b> ChatGPT and you</span><span>→</span><span><b>Meaning</b> you, with ChatGPT</span><span>→</span><span><b>Next run</b></span>
```

### Slots

| Slot | What goes in it |
| --- | --- |
| `{SEE}`, `{SEE_NOTE}` | The common or headline reading of the topic, quoted when it is a real phrase, and where it circulates. This is the reading the obviousness test sets aside. |
| `{RESULT}` | One structural result word: Preserved, Sharpened, Split, Localized, Challenged or Unchanged. |
| `{REVEALED}`, `{REVEALED_NOTE}` | The posterior narrative in one factual sentence, then the evidence fact that moved it. No punchline, no antithetical reversal, no metaphor standing in for the mechanism. |
| `{TEST_1}`, `{TEST_2}` | Two things to test, each tied to a numbered row of the lesson's table or to the falsifier. |
| `{SE_DID}` | One sentence from the technique's Roles line: what StoryEngine structured. |
| `{CLAUDE_DID}` | One sentence: what this session searched and added, and any claim challenged; never what StoryEngine's sources lacked. |
| `{YOU_DECIDE}` | The decision itself, stated, never as a question. The only question in a reply stays in Your turn. |

Keep every slot short enough that the card fits without scrolling on a laptop. The card replaces the lesson's text process strip, the old "What StoryEngine found" sentences, the Instructor summary's roles line and the one-line hypothesis; none of them is repeated in text.

### Markdown version

```
**Signal** (you) ✓ → **Structure** (StoryEngine) ✓ → ▸ **Evidence** (ChatGPT and you) → **Meaning** (you, with ChatGPT) → **Next run**

| What everyone sees | What the structure revealed | What to test next |
| --- | --- | --- |
| {SEE} | **{RESULT}.** {REVEALED} {REVEALED_NOTE} | {TEST_1} · {TEST_2} |
| **StoryEngine did:** {SE_DID} | **ChatGPT did:** {CLAUDE_DID} | **You decide:** {YOU_DECIDE} |
```

## The maps

### Producing the widget

- **With code execution:** write the content file and run `python3 scripts/render_map_table.py content.json --widget`. Pass its output to `show_widget` unchanged. Geometry, fills and statuses are locked in the script.
- **Without code execution:** copy the matching template below and change only the `<li>` lines and empty-cell lines. Never move, rename or recolor a cell.

Culture Map:

```html
<h2 class="sr-only">scenarioDNA Culture Map, drawn with canonical geometry.</h2>
<style>.m{border-collapse:separate;border-spacing:4px;width:100%;table-layout:fixed}.m th{font-size:12px;font-weight:400;color:var(--text-secondary);padding:6px 4px;text-align:center}.m th.n{font-weight:500;color:var(--text-primary);text-align:left}.m td{vertical-align:top;padding:12px 14px;border-radius:8px}.m b{display:block;font-size:15px;font-weight:500;margin-bottom:4px}.m ul{margin:0;padding-left:16px;font-size:13px;line-height:1.45;color:#111111}.m li{margin:0 0 4px}.m .a{font-size:12px;font-style:italic;color:#4A4640;margin-bottom:6px}.m .o{font-style:italic;color:#4A4640}.m .e{font-size:13px;font-style:italic;color:#4A4640}.m .s{font-family:'DejaVu Sans', 'Segoe UI Symbol', 'Noto Sans Symbols 2', sans-serif}.m p{font-size:12px;color:var(--text-secondary);margin:8px 4px 0}</style>
<table class="m">
<tr><th class="n" style="width:15%">scenarioDNA Culture Map</th><th>&#9664; Analytic</th><th>Expressive &#9654;</th></tr>
<tr><th>▲ Static<br>(Mainstream)</th><td style="background:#D6E4F5"><b style="color:#1F4E8C">Residual</b><ul><li>StoryEngine: ITEM</li></ul></td><td style="background:#F8D5CF"><b style="color:#A32A1B">Dominant</b><ul><li><span class="s">●</span> ITEM (Source, Mon YYYY)</li></ul></td></tr>
<tr><th>▼ Progressive<br>(Subculture)</th><td style="background:#D3EBD5"><b style="color:#1E6B33">Disruptive</b><ul><li><span class="s">◐</span> ITEM: "the words that place it"</li></ul></td><td style="background:#E2D6F2"><b style="color:#5B2E91">Emergent</b><ul><li class="o">Open: SEARCH TARGET</li></ul></td></tr>
</table>
```

Johari Window (corner label stays "Johari Window"; name self and others in the reply text above it):

```html
<h2 class="sr-only">Johari Window, drawn with canonical geometry.</h2>
<style>(the same style block as the Culture Map)</style>
<table class="m">
<tr><th class="n" style="width:15%">Johari Window</th><th>&#9664; Known to self</th><th>Not known to self &#9654;</th></tr>
<tr><th>▲ Known to others</th><td style="background:#D3EBD5"><b style="color:#1E6B33">Open / Arena</b><ul><li><span class="s">●</span> ITEM</li></ul></td><td style="background:#F8EAB5"><b style="color:#7A5B00">Blind / Blindspot</b><ul><li><span class="s">◐</span> ITEM</li></ul></td></tr>
<tr><th>▼ Not known to others</th><td style="background:#F9DCBC"><b style="color:#9A4A00">Hidden / Facade</b><ul><li><span class="s">◐</span> ITEM</li></ul></td><td style="background:#E6E3DD"><b style="color:#4A4640">Unknown</b><ul><li class="o">Open: SEARCH TARGET</li></ul></td></tr>
</table>
```

When writing the style block by hand, copy it in full from the Culture Map template.

Greimas square: run the script with `"map": "greimas"`; without code execution use the markdown template in SKILL.md.

An empty cell uses `<div class="e">` with its status line in place of the `<ul>`: `<div class="e">Open: SEARCH TARGET.</div>`.

### Items

- **StoryEngine:** an item placed in the workshop output. No marker.
- **●** an item this session placed from a cited source, with the source's short name and date.
- **◐** an item this session placed by inference, with the words that place it. On a Johari Window, ◐ marks a hypothesis about who knows what.
- **Open:** a specific search target. It may close a filled cell when that space has a gap bearing on the question, and it is the whole content of an empty cell that bears on the question.
- Never tag an item with an archetype. When the analysis names archetypes, they are listed once under the space name (`"show_archetypes": true`).

The key, in the reply text directly above the map, lists only the markers that map uses, for example: *Key: StoryEngine: placed in the output · ● sourced this session · ◐ inference · Open: search target.*

### The reading under each map

Under each map, two or three sentences headed **Reading the map.** (or **Reading the window.**): what StoryEngine placed, what this session added, and, for a Culture Map, any possible movement with what it still needs (meaning at an earlier and a later state, read counterclockwise). For a Johari Window, name the cells where the story could turn and the observation that would move an item between cells. The readings count toward the reply's prose budget.

### Two maps in one reply

Each map carries its own name in its corner cell, its own key line and its own reading. Johari's Open / Arena shares its green with the Culture Map's Disruptive space; the names and separate keys keep the two from being read as linked. Never place the two maps side by side in one widget.

### Markdown version

Use the colored-square templates in SKILL.md (Presentation defaults), with the same item markers, key and reading.
