# Render Schema

Create one JSON file. All values are plain text; do not use markdown inside JSON strings.

Common fields:

```json
{
  "mode": "trend_signal",
  "title": "Topic title",
  "student_name": "Jane Smith",
  "date": "August 29, 2026",
  "footer": "ANALYZING TRENDS FALL 2026"
}
```

## Trend Signal Analysis

```json
{
  "mode": "trend_signal",
  "title": "...",
  "student_name": "...",
  "date": "...",
  "summary": "...",
  "image_caption": "...",
  "more_known": ["...", "...", "..."],
  "less_known": ["...", "...", "..."],
  "shift": {
    "title": "THE SHIFT",
    "from": "...",
    "to": "...",
    "from_note": "...",
    "to_note": "..."
  },
  "signal_to_watch": "...",
  "footer": "ANALYZING TRENDS FALL 2026"
}
```

## Language & Regional Analysis

```json
{
  "mode": "language_regional",
  "title": "...",
  "student_name": "...",
  "date": "...",
  "explicit_signifiers": ["..."],
  "implicit_signifiers": ["..."],
  "strengths_challenges": "...",
  "image_caption": "...",
  "region_a": {"name": "...", "code": "...", "analysis": "..."},
  "region_b": {"name": "...", "code": "...", "analysis": "..."},
  "regional_summary": "...",
  "comparison_cue": "...",
  "footer": "ANALYZING TRENDS FALL 2026"
}
```

## Johari & Contrarian Analysis

This schema is intentionally richer than the other modes.

```json
{
  "mode": "johari_contrarian",
  "title": "NIKE",
  "student_name": "Jane Smith",
  "date": "August 29, 2026",
  "frame": {
    "headline": "LEGITIMACY SHOCK",
    "question": "OR REPOSITIONING WINDOW?"
  },
  "summary": "...",
  "image_caption": "Illustration: ...",
  "hero_banner": "FROM DOMINANCE TO STEWARDSHIP",
  "johari_context": {
    "self": "Nike",
    "others": "markets / communities"
  },
  "johari": {
    "arena": ["...", "...", "..."],
    "blindspot": ["...", "...", "..."],
    "facade": ["...", "...", "..."],
    "unknown": ["...", "...", "..."]
  },
  "movement_note": "...",
  "contrarian_techniques": [
    {
      "technique": "OUTSIDE-IN",
      "counter_case": "...",
      "support_indicators": ["..."],
      "falsifiers": ["..."]
    },
    {
      "technique": "DEVIL'S ADVOCACY",
      "counter_case": "...",
      "support_indicators": ["..."],
      "falsifiers": ["..."]
    },
    {
      "technique": "RED TEAM",
      "counter_case": "...",
      "support_indicators": ["..."],
      "falsifiers": ["..."]
    },
    {
      "technique": "EDGE SUBCULTURES",
      "counter_case": "...",
      "support_indicators": ["..."],
      "falsifiers": ["..."]
    },
    {
      "technique": "FIFTH TECHNIQUE",
      "counter_case": "...",
      "support_indicators": ["..."],
      "falsifiers": ["..."]
    }
  ],
  "evidence_signals": [
    {"label": "...", "detail": "...", "status": "support"},
    {"label": "...", "detail": "...", "status": "support"},
    {"label": "...", "detail": "...", "status": "mixed"},
    {"label": "...", "detail": "...", "status": "falsifier"},
    {"label": "...", "detail": "...", "status": "support"}
  ],
  "key_tension": {
    "left": "CENTRALIZED SYMBOLIC AUTHORITY",
    "left_note": "...",
    "right": "DISTRIBUTED PERFORMANCE & CULTURAL AUTHORITY",
    "right_note": "..."
  },
  "next_moves": [
    {"label": "TRANSPARENCY", "note": "..."},
    {"label": "PARTNERSHIP", "note": "..."},
    {"label": "LOCAL AUTHORITY", "note": "..."},
    {"label": "REPAIR / DURABILITY", "note": "..."},
    {"label": "CREATOR EQUITY", "note": "..."}
  ],
  "takeaway": "...",
  "confidence": "Moderate",
  "sources": [
    "Source A (Month 2026)",
    "Source B (Month 2026)"
  ],
  "footer": "ANALYZING TRENDS FALL 2026"
}
```

For `status`, use only `support`, `falsifier`, or `mixed`.

## Speculative Futures

```json
{
  "mode": "speculative_futures",
  "title": "...",
  "student_name": "...",
  "date": "...",
  "near_term": "...",
  "long_term": "...",
  "transition_cue": "...",
  "footer": "ANALYZING TRENDS FALL 2026"
}
```

## Rendering constraints

- Final output is 1024 x 1536 px.
- Run `scripts/validate_content.py` before rendering.
- For Johari / Contrarian, the rich fields above are required. Do not convert older `contrarian: ["...", "..."]` payloads into a simplified page; migrate the analysis to the rich schema or fail explicitly.
- `--hero` is required for all modes.
- `--hero2` is required for Speculative Futures.
- Do not invent fields solely to make a template look complete.
