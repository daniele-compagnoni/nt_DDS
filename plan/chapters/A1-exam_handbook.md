# Appendix A — Exam Handbook: Question Types and Solution Methods

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `appendices/appA_exam_handbook.tex`
- **Target size:** 12-30 pages

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `XA` pages/slides **1-3** — all exercises *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **1-3** — all exercises *(file: `material/DDS-Lecture23-Compito_B.pdf`)*
- `L01` pages/slides **2-7** — exam format *(file: `material/DDS-Lecture1-Introduction.pdf`)*

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Format and what is asked** — written test, topics in the final syllabus, observed structure of exams A and B: Ex1 theory/specification+implementation; Ex2 broadcast/TO history T/F; Ex3 register history T/F; Ex4 algorithm analysis or Byzantine/pubsub; Ex5 pseudocode design
2. **Method sheets** — one page each: (1) deciding BEB/RB/URB, (2) deciding TO(.,.) variants, FIFO, causal, (3) reading register histories, (4) writing a distributed algorithm in the course notation (template, checklist: init, upon-events, correctness argument), (5) writing a spec (events, properties), (6) discussing a system model, (7) quorum/threshold cheat table (n>2f, n>3f, n>4f), (8) numeric methods for performance/dependability
3. **Common traps** — T/F wording traps ('can return only', 'must', 'if and only if'), hypotheticals ('if p3 does not deliver m5'), crash vs correct
4. **Study plan** — order of study by yield

## Notes

Write this appendix **last**, after all chapters it refers to are `written`. It must reference chapter pages with `\cref`/`\pageref`.

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
