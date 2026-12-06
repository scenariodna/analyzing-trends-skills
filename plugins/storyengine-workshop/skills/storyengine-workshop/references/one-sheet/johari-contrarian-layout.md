# Johari & Contrarian Canonical Layout Lock

Use `assets/one-sheet/johari-contrarian-gold-standard.png` as the canonical reference for every `johari_contrarian` render. Treat it as a structural template, not mood-board inspiration.

This mode is intentionally denser than the Trend Signal one-sheet. Do not apply the sparse-mode prohibition on dense research layouts here.

## Canvas and palette

- 1024 x 1536 px, portrait, 2:3.
- Warm-white / cream ground.
- Charcoal typography.
- Burnt orange for pressure, contradiction, and uncertain positions.
- Muted olive / green for established, supporting, or enabling positions.
- Thin warm-gray rules.
- No teal-dominant fallback, glossy cards, dark full-page backgrounds, or dashboard styling.

## Fixed macro geometry

### Top band: y 18-535

- Left block x approximately 28-380.
  - rounded mode label;
  - large topic title;
  - framing headline and optional question;
  - `Johari Window × Contrarian Analysis` subtitle;
  - student name and date;
  - concise synthesis, approximately 45-80 words.
- Hero x approximately 405-1006, y approximately 18-472.
  - one authored documentary or illustrative image;
  - optional short banner at the bottom of the hero;
  - do not place charts or data tiles in the hero area.

### Main analytical band: y 548-1070

One rounded container split vertically.

Left, x approximately 18-445:

- heading: `JOHARI WINDOW: WHAT WE KNOW (AND DON'T)` or topic-equivalent;
- explicit self / others knowledge relation;
- canonical Johari geometry:
  - TL Arena / Open;
  - TR Blindspot / Blind;
  - BL Facade / Hidden;
  - BR Unknown;
- full axes remain visible;
- each quadrant contains concise evidence bullets, not one generic sentence;
- a movement note beneath the grid records quadrant movement when evidence changed the earlier reading.

Right, x approximately 445-1006:

- heading: `CONTRARIAN INSIGHTS: RED-TEAMING THE NARRATIVE`;
- exactly five technique rows;
- columns:
  - technique;
  - best counter-case / reversal of dominant narrative;
  - support indicator(s) and falsifier(s);
- support and falsifier must remain visibly distinct.

### Lower analytical band: y 1070-1435

Left, x approximately 18-430:

- `EVIDENCE & SIGNALS SUMMARY`;
- five to six evidence signals;
- each signal includes a short label, concise detail, and status: support / falsifier / mixed-emerging.

Right, x approximately 430-1006:

- upper portion: `KEY TENSION` with two clearly opposed authority / meaning positions and a central `VS.` device;
- lower portion: `NEXT MOVES TO WATCH` with exactly five monitoring territories, each with a short label and operational signpost.

### Takeaway band: y approximately 1435-1508

- one takeaway statement;
- confidence label / level;
- compact, not another analytical module.

### Footer: bottom edge

- short legend for support / falsifier / mixed when useful;
- concise sources, usually 2-5 short citations;
- course footer when supplied;
- no long URLs on the page.

## Content-density rules

Density is required, but fit must remain controlled.

- Summary: 45-80 words.
- Johari quadrant: 2-6 bullets; each bullet 2-12 words; 20-60 words total per quadrant.
- Movement note: 10-35 words.
- Contrarian counter-case: 15-36 words per technique.
- Support indicator: 5-20 words per technique.
- Falsifier: 5-20 words per technique.
- Evidence signals: 5-6 rows; detail 8-28 words.
- Key-tension notes: 6-24 words per side.
- Next-move note: 5-18 words each.
- Takeaway: 25-60 words.
- Sources: concise source/date strings, not bibliography paragraphs.

If content exceeds these limits, edit the copy or fail explicitly. Do not silently omit techniques, evidence signals, falsifiers, or monitoring territories.

## Typography lock

Use a neutral sans / grotesk family and condensed bold headline when available. The renderer must resolve fonts dynamically from approved system fallbacks and fail clearly if no acceptable font is available. Never silently fall back to PIL bitmap fonts.

## Content-completeness gate

A Johari / Contrarian render must fail if any of these are missing:

- student name and date;
- all four Johari quadrants;
- explicit Johari self / others context;
- five contrarian techniques;
- support indicators and falsifiers for every technique;
- at least five evidence signals;
- central key tension with both poles;
- exactly five next moves;
- takeaway;
- confidence;
- at least two concise sources.

## Visual regression gate

After rendering, compare the structural signature to `johari-contrarian-gold-standard.png` with `scripts/validate_johari_visual.py`.

Reject if:

- the hero is not the dominant top-right visual;
- the middle band is missing either the full Johari grid or the five-row contrarian table;
- the lower band is missing evidence signals, key tension, or five next moves;
- any required analytical section has been reduced to placeholder labels;
- the page becomes sparse enough to resemble the Trend Signal one-sheet;
- text is clipped or silently truncated;
- color hierarchy shifts away from orange / olive / neutral;
- a metadata-only edit changes pixels outside the approved metadata region.
