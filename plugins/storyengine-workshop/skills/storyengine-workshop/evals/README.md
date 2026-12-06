# Evaluations for StoryEngine Workshop 3.1.0 (Claude branch)

For maintainers. Nothing in this folder is read during a learner session.

| File | What it is |
| --- | --- |
| `cases.md` | Behavioral cases; 1-7 carried from 2.5.3, 8-11 for the research notebook and plates, N and P cases from the 3.0.0 betas, V1-V6 new in 3.0.1, S1-S6 new in 3.1.0 (semester notebook) |
| `worked-example-path-b.md` | A complete path B reply taught from structure (synthetic material, labeled); menu E line updated |
| `fixtures/notebook-workshop-sample.json` | Spec for the synthetic sample notebook (repair cafés; path B completed; Emergent not addressed) |
| `static_checks.py` | Reads the instruction files: menu, contract, geometry, sibling name, notebook rules, references, versions, manifest |

## Validation record, 6 December 2026 (3.1.0, editing conversation)

| Test | Result |
| --- | --- |
| `scripts/test_build_notebook_gdoc.py` (new: model of Google Docs indexing with the live table and named-style behaviours; entry structure, headings kept, Johari and Culture Map cells, fills, label colors, archetypes from the locked list, empty-cell wording, key formatting, symbol-font markers, newest-first order over earlier entries and the About block, setup, validation refusals, size budget, verify) | Pass; three reintroduced bugs each made it fail |
| All earlier code tests and `evals/static_checks.py` | Pass |
| Live Google Doc: setup-tabs, setup-about and two entries written with the final script, no document read before writing | Text read: entries first in their tabs, all map labels, items and statuses present. PDF export: canonical cells and fills, colored labels, small italic key, markers in Noto Sans Symbols 2 at full size |
| S1-S6 in an installed copy | Not run |

## Validation record, 22 November 2026 (editing conversation)

### Code tests: run, passed

| Test | Result |
| --- | --- |
| `scripts/test_render_map.py` (axis checks, unchanged) | Pass, 7 tests |
| `scripts/test_render_map_table.py` (shared with the coach: geometry, colors, statuses with named material, StoryEngine guard, key above map, partners in drawing order, Greimas) | Pass |
| `scripts/test_render_plate.py` | Pass, rendered with wkhtmltoimage |
| `scripts/test_build_notebook_docx.py` (new, shared: spec refusals, no name gate, well-formed parts, repeated header rows, rows that do not split, canonical map order and fills, statuses, symbol face for markers, markdown fallback) | Pass |
| `scripts/run_regression_tests.py` (one-sheet fixtures, visual lock, metadata-only edit) | Pass, unchanged machinery |
| `evals/static_checks.py` | Pass |
| Sample notebook `.docx` against the OOXML schemas (`validate.py` from Claude's Word skill) | Pass |

### Visual inspection: done

- The sample notebook was converted to PDF with LibreOffice and every page was looked at: heading hierarchy, five-column tables, header rows, the Culture Map as an editable colored table with Emergent marked not addressed, ◐ drawn correctly, no clipped table, no orphaned heading. Word and Google Docs rendering were not checked.
- The axis-label fix was checked by rendering the same map at presentation size with the 2.5.3 renderer and with the shared renderer: in 2.5.3 "(MAINSTREAM)" and "(SUBCULTURE)" run into the cells; with the shared renderer they sit clear.

### Behavioral evaluations in installed Claude: not run

| Case | Status |
| --- | --- |
| 1-11 | Not run. The skill was not installed during editing. |

No claim of parity with the ChatGPT branch is made; the ChatGPT branch (2.2.3) is separate.
