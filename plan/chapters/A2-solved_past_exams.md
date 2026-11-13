# Appendix B — Past Exams and Exercise Sheets: Complete Solutions

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `appendices/appB_solved_past_exams.tex`
- **Target size:** 12-30 pages

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `XA` pages/slides **1-3** — Exam A 19/02/2025 *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **1-3** — Exam B 29/01/2025 *(file: `material/DDS-Lecture23-Compito_B.pdf`)*
- `EX1` pages/slides **1-3** —  *(file: `material/DDS-Lecture8-Exercises1.pdf`)*
- `EX2` pages/slides **1-5** —  *(file: `material/DDS-Lecture10-Exercices2.pdf`)*
- `EX3` pages/slides **1-3** —  *(file: `material/DDS-Lecture17-Exercises3.pdf`)*
- `EX4` pages/slides **1-3** —  *(file: `material/DDS-Lecture20-Exercises4.pdf`)*

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Exam A** — statement summary + full solution of each item with motivation; cross references to chapters
2. **Exam B** — same
3. **Exercise sheets 1-4** — index mapping each exercise to the chapter where it is solved in detail, plus full solutions for those not already solved in chapters

## Notes

Write this appendix **last**, after all chapters it refers to are `written`. It must reference chapter pages with `\cref`/`\pageref`.

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Written. Appendix B gives short exam-style answers (verdict tables with decisive reasons, outlines for essays and pseudocode) for Exams A and B and an index with headline answers of every exercise-sheet item (EX1-EX4) plus 3 lecture exercises, each pointing to the full solution via \cref/\pageref of exe: labels. Verdicts re-derived from the page images of XA/XB (Ex2, Ex3 delivery and register tables). No separate performance exams exist: Compito A/B (XA, XB) are the DS exams. Doubts: XB Ex4 item 1 (initial subscription never sent to brokers in the literal code; intended reading True, flagged in a remark); EX1 Ex1 bounds (2 ms / 4 ms vs 1 / 1.5 ms); EX3 Ex5 lsn off-by-one; XA Ex4 duplicate node name G. Items depend on ch11/12/17/18 labels (exe:ch11-xa, ch11-xb, ch12-xb5, ch18-xa5, ch18-xb4, ch11-ex3-*, ch11-ex4-*, ch11-l14-33): re-check if those chapters rename them. Private build only (build_apB).
