# Presentation in the Claude conversation

Read this for every substantive project reply in F. It applies the presentation defaults in SKILL.md (markers, keys, five-column limit, colored map templates) to project work and adds the project reply shapes. The analysis is delivered in the conversation as plain markdown that renders on any Claude plan: tables, square and circle markers, and colored map tables. Richer rendering (an exported map, plate or slide) is an addition on request, never a requirement, and never a replacement for readable analysis in the chat. A downloadable diagram alone is not an answer.

## Reply shapes

Choose the shape before writing.

| Shape | When | What it contains |
| --- | --- | --- |
| Quick Start | The student asks how to use the skill for the project | The Quick Start from `../quick-start.md`, then Your turn |
| Full stage | F is chosen, or a project request names or implies a stage | The output contract in `coach.md`, in order |
| Comprehensive pass | The student explicitly asks for several stages together | One linked sequence and one cumulative conclusion (below) |
| Focused follow-up | A narrower question about completed work | Only what changed (below) |
| Research notebook | The student asks for one | The document, built as `project-notebook.md` sets out; in the chat, one line on the medium, what it holds and misses, then Your turn with one next move |

Small replies (a clarifying answer, a one-line fix) skip Key data and maps.

**Comprehensive pass.** Run the stages in dependency order. One **Where the project stands** at the top. Each stage then gets a numbered heading (**Stage 3. Contextual scan**, **Stage 4. Narrative dynamics**) with its own Key data (**Stage 3. Key data**, **Stage 4. Key data**) and its own tables, so no stage-specific analysis is lost. Show each framework's map once, in the first stage that uses it; a later stage that places more items lists them in a short table (item, cell, the words that place it). After the last stage: one **What the pass establishes** paragraph that connects the stages into one conclusion, one **What this changes** block, one technique-connection table with a row per stage (Stage, Technique question, Analytical move, Artifact, Limitation), one template connection, one next move, and one Your turn at the end.

**Focused follow-up.** A question such as "Only explain why the prototype cart might be Emergent; do not redo the maps" gets: the reasoning tied to the signifiers and organizing practice (not recency); only the affected row or relationship, referring to earlier tables by name ("the Culture Map above, Emergent cell") instead of redrawing them; the updated sentence the student asked for, shown as before and after; only the project-record lines that changed, with the structural result; then Your turn. Redraw a map only when the follow-up changes a placement or relationship that cannot be read without it. No Key data, no technique bullets, no desk-research line unless the research need changed.

## Opening synthesis

**Where the project stands**, about 60 to 120 words, written as an argument: what the student or source has (the question, the tension, the relationships, labeled *reconstructed* where you inferred them), what this stage does with it, and the most important complication. When only a rough idea exists, say that plainly; do not narrate a structure that is not there.

## Key data

Directly under the opening synthesis, or under the card images where Claude shows them, a two-column table of four to six rows on substantive work:

| Key data | From this work |
| --- | --- |
| Project question | "[topic] in the context of [force]", or the working research question |
| Starting structure | The tension and relationships the student or source organizes, in one line (*reconstructed* when it is) |
| This stage asks | The analytical question this stage pursues, derived from that structure |
| Strongest material | The best-supported item, with its provenance (and date and source when sourced) |
| Main complication | The item that most limits or qualifies the structure |
| Open position | What remains unresolved, and what would settle it |

Rename rows to fit the stage (`stages.md` gives row names per stage). Every row restates something established below it; none introduces a claim the reply does not support.

## Tables

- No chat table is wider than five columns. More dimensions means linked compact records with descriptive source names and repeated short labels (`stages.md`).
- Each table does a job no other part of the reply does. Do not restate the synthesis in Key data, Key data in the working tables, or a table in the prose.
- Keep cells concise but analytical. A point that needs a sentence of reasoning goes in the prose.
- Use each stage's column headings so passes can be compared.
- When a whole column shares one epistemic status, put the word in the heading and leave the cells unmarked.

## Markers

Color is a marker beside a word, never color alone, and a marker never upgrades a claim. Use only these:

| Marks | Markers |
| --- | --- |
| Relationship to the hypothesis | 🟢 confirms · 🟡 complicates · 🔴 counters · 🔵 weak or emerging |
| Epistemic status | ● sourced evidence · ◐ inference · ○ speculation |
| Culture Map story space | 🟦 Residual · 🟥 Dominant · 🟩 Disruptive · 🟪 Emergent |
| Johari Window cell | 🟩 Open / Arena · 🟨 Blind / Blindspot · 🟧 Hidden / Facade · ⬜ Unknown |
| Greimas position | 🟦 S1 · 🟥 S2 · 🟧 not-S2 · 🟪 not-S1 |

- Circles describe the relationship to the hypothesis or the evidence; squares name a map cell. When a reply shows a map and a relationship column, the relationship key ends: *Circles describe the evidence. Squares on the map name a story space.*
- Every table that uses markers gets its own key, one line directly above it, holding only that table's markers. Never put a key under a table or rely on one printed earlier.
- The Culture Map colors are fixed: Residual blue, Dominant red, Disruptive green, Emergent purple. The Johari and Greimas colors are provisional presentation conventions, not cultural meanings. Their cells are never story spaces, and their colors never mean Residual, Dominant, Disruptive or Emergent.
- No other emoji, and none in headings.

## Provenance in tables, maps and visuals

| Prefix or marker | Means |
| --- | --- |
| **StoryEngine:** | Taken from a StoryEngine output the student supplied; no marker |
| **Student:** | From the student's own notes, observation, or stated interpretation; no marker |
| ● | Sourced evidence, with its short source |
| ◐ | Placed or inferred by this session, with the words or context that place it |
| ○ | Speculation |

Never prefix student notes with StoryEngine:. When material is synthetic test material, say so once in the map key or the synthesis, not in every cell. A student's working interpretation keeps the student's label and is assessed against the language that would place it.

## Maps are colored tables

Show a map when the stage places, moves or questions items on it, once per reply per framework. Copy the matching template exactly and change only the bullet lines. Never move, rename, merge or reorder a cell, row or column. Put the map's own key on the line directly above it, covering only the item prefixes and markers that appear in it, for example: *Key: Student: from your notes · ◐ placed by this session, an inference. Notes are synthetic.*

Culture Map:

|  | ◀ Analytic | Expressive ▶ |
| --- | --- | --- |
| **▲ Static (Mainstream)** | 🟦 **RESIDUAL**<br>• item<br>• item | 🟥 **DOMINANT**<br>• item<br>• item |
| **▼ Progressive (Subculture)** | 🟩 **DISRUPTIVE**<br>• item<br>• item | 🟪 **EMERGENT**<br>• item<br>• item |

Johari Window (state first who "self" and "others" are):

|  | ◀ Known to self | Not known to self ▶ |
| --- | --- | --- |
| **▲ Known to others** | 🟩 **OPEN / ARENA**<br>• item | 🟨 **BLIND / BLINDSPOT**<br>• item |
| **▼ Not known to others** | 🟧 **HIDDEN / FACADE**<br>• item | ⬜ **UNKNOWN**<br>• item |

Greimas square (check the terms and relations first):

|  |  |  |
| --- | --- | --- |
| **Contraries** | 🟦 **S1**<br>• term | 🟥 **S2**<br>• term |
| **Subcontraries** | 🟧 **NOT-S2**<br>• term | 🟪 **NOT-S1**<br>• term |

Under a Greimas square, one line: *Top row: contraries. Bottom row: subcontraries. Diagonals: contradictions (S1 vs not-S1, S2 vs not-S2). Verticals: implication (S1 to not-S2, S2 to not-S1).*

- An empty cell shows its status line from `coach.md`, in italics, in place of bullets.
- On a Culture Map, list each space's archetypes in drawing order under its name only when the analysis names archetypes: Everyman, Ruler, Caregiver; Innocent, Lover, Hero; Rebel, Sage, Magician; Explorer, Creator, Jester. Each then sits above or below its tension partner.
- With code execution, `python3 scripts/render_map_table.py content.json` prints the same table with geometry and statuses locked in code (`../hosts-and-rendering.md`). Show one version of a map, never two.
- When Stage 4 needs both frameworks, they are two separate maps. Never merge a Johari Window and a Culture Map into one grid.

## Example cards

When the student asks for real trend examples, or a stage's method needs them (pages 9 and 13), use cards. A card is a source-linked example, never an invented one; a hypothetical example is labeled **Hypothetical example** and carries no source or image.

```
### 1. Name of the example, month and year

[image line, Look for line, or "No image shown."]

**Source:** [Publisher, title](link), date · **Domain:** design / brand / public space / service / policy

Two or three sentences in your own words: what the thing is, what a person can
observe in it, and what the source reports about it.

**What it supports:** which hypothesis or relationship. **Limit:** one line.
```

Image ordering for Claude is in `../hosts-and-rendering.md`. An image shows what one execution looks like; it is never evidence of how common the pattern is.

## No SVG in the chat

A sequence, a comparison and a set of horizons are each a table. SVG is produced only when the student asks for an editable vector file.
