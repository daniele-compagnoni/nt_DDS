# Chapter 5 — Logical Time: Happened-Before, Lamport and Vector Clocks

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch05_logical_time.tex`
- **Part 2:** Time, Order and Coordination
- **Prerequisites (read their text first):** ch04
- **Target size:** ~12 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 14 lecture slides/pages. Fewer than 6 is almost certainly incomplete; more than 20 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L05` pages/slides **2-15** — happened-before, scalar and vector clocks *(file: `material/DDS-Lecture5-2025-2026.pdf`)*
- `EX1` pages/slides **1-2** — Ex2, Ex3, Ex4: happened-before, timestamping, vector-clock debugging *(file: `material/DDS-Lecture8-Exercises1.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Define the happened-before relation and concurrent events
- Implement and apply scalar (Lamport) and vector clocks
- Explain the clock condition and why scalar clocks cannot detect concurrency while vector clocks can (characterise)
- Compare vector clocks for causality/concurrency tests

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **The happened-before relation** — definition from three rules, partial order, concurrency, causal past
2. **Scalar logical clocks** — update rules, example, consistency with causality, limits (no converse), total order with tie-break on process id
3. **Vector clocks** — definition, update rules, example, properties, comparison of vector timestamps (<, concurrent), proof of characterisation
4. **Logical clocks in distributed algorithms** — preview: mutual exclusion (ch06), causal broadcast (ch11), version vectors (ch14)
5. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- Formal definition of ->, rules IR1/IR2 (check slides), clock condition
- Proof: e -> e' implies L(e) < L(e'); converse fails (counterexample)
- Proof sketch: V(e) < V(e') iff e -> e'
- Worked examples: timestamp a given diagram with both clocks, decide causality/concurrency of pairs

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: space-time diagrams with scalar timestamps (several)
- [ ] TikZ: same diagram with vector timestamps
- [ ] TikZ: causal past/future cone

## Beyond the slides (the notes must be more complete than the lectures)

- Matrix clocks / dotted version vectors: one paragraph only, flagged as outside the syllabus
- Complexity: vector size n and its implications
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Timestamping a diagram and deciding concurrency is a classic exercise.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- EX1 Ex2 (T/F on happened-before and clock values)
- EX1 Ex3 (timestamp + list concurrent pairs)
- EX1 Ex4 (reconstruct an execution from observed vector clocks; uniqueness?)
- Timestamp a 3-process execution with scalar and vector clocks
- Decide which pairs are concurrent
- Why L(a)<L(b) does not imply a->b
- Modify vector clock rule for a join/leave of processes (discussion)

## Cross-references

Forward/backward links to: ch06, ch11, ch14

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L05` p2 — Recap
- [ ] `L05` p3 — Happened-Before relation
- [ ] `L05` p4 — Happened-Before Relation: Definition
- [ ] `L05` p5 — Happened-Before Relation
- [ ] `L05` p6 — Logical Clock
- [ ] `L05` p7 — Scalar Logical Clock: an implementation
- [ ] `L05` p8 — Scalar Logical Clock: example
- [ ] `L05` p9 — Limits of Scalar Logical Clock
- [ ] `L05` p10 — Vector Clock : definition
- [ ] `L05` p11 — Vector Clock : an implementation
- [ ] `L05` p12 — Vector Clock: an example
- [ ] `L05` p13 — Vector Clock: properties
- [ ] `L05` p14 — A comparison of Vector Clocks
- [ ] `L05` p15 — Logical clock in distributed algorithms
- [ ] `EX1` (Lecture 8 - Exercise sheet 1) — every exercise assigned to this chapter above (pages 1-2)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
