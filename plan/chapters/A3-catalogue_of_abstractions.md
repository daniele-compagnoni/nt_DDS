# Appendix C — Catalogue of Abstractions and Algorithms

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `appendices/appC_catalogue_of_abstractions.tex`
- **Target size:** 12-30 pages

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L02` pages/slides **1-46** —  *(file: `material/DDS-Lecture2&3-2025-2026.pdf`)*
- `L07` pages/slides **1-40** —  *(file: `material/DDS-Lecture7-2025-2026.pdf`)*
- `L09` pages/slides **1-34** —  *(file: `material/DDS-Lecture9&10-2025-2026.pdf`)*
- `L11` pages/slides **1-20** —  *(file: `material/DDS-Lecture11-2025-2026.pdf`)*
- `L13` pages/slides **1-40** —  *(file: `material/DDS-Lecture13-2025-2026.pdf`)*
- `L16` pages/slides **1-77** —  *(file: `material/DDS-Lecture16-2025-2026.pdf`)*

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Module catalogue** — one table: module, events, properties, model/assumptions, implemented by, complexity
2. **Hierarchy diagrams** — links; failure detectors; broadcasts; registers; consensus; TO variants
3. **Algorithm index** — algorithm name, chapter, page

## Notes

Write this appendix **last**, after all chapters it refers to are `written`. It must reference chapter pages with `\cref`/`\pageref`.

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Written. Module catalogue (links, FD/leader, broadcast, agreement, registers/coordination; S/L marks), six hierarchy figures, thresholds table, mutual-exclusion cost table, algorithm index with pages. Entries checked against module boxes and cost paragraphs/tables of ch02-ch18. Not catalogued as modules: ch19-ch30 abstractions (blockchain, performance), except four algorithms in a short index; FLL2 marked liveness-type as agreed. ch11/ch12/ch17/ch18 labels (mod:ch11-*, mod:tps, alg:ch17-*, alg:ch18-*, thm:ch11-tob-matrix) to re-check after their review.
