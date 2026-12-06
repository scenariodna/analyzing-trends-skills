# Revision Lock

Use this reference for revisions to an already rendered Student One-Sheet.

## Metadata-only revision

A request is metadata-only when it changes only:

- `student_name`;
- `date`;
- `footer`.

For metadata-only revisions:

1. Preserve the approved one-sheet as visual source of truth.
2. Do not regenerate the hero.
3. Do not rewrite title, summary, quadrants, techniques, signals, tension, monitoring moves, captions, or sources.
4. Do not change typography, palette, spacing, geometry, section order, or iconography.
5. Patch the source JSON with `scripts/update_metadata.py` when available.
6. Rerender using the same renderer and exact same hero asset(s).
7. Verify JSON and image changes with `scripts/verify_metadata_only_edit.py`.
8. If source JSON is unavailable but the approved raster exists, edit the raster surgically inside the metadata region rather than rebuilding the page.

## Mode-specific metadata regions

The sparse and dense templates place metadata differently. `verify_metadata_only_edit.py` permits changes only within the union of approved metadata regions and rejects unrelated pixel changes.

## Content revision

For analytical or visual changes:

1. Start from the existing source JSON.
2. Change only fields implicated by the request.
3. Preserve unaffected copy and hero imagery.
4. Rerender with the same mode-specific canonical template.
5. Re-run content and visual validators.

## Name capture

For a first render, student name must be explicitly supplied. If missing, ask exactly:

**What name should appear on the one-sheet?**

Do not infer the name from memory, account identity, email, file metadata, or topic.
