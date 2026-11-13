# Chapter 5 — Logical Time: Happened-Before, Lamport and Vector Clocks

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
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

- [x] TikZ: space-time diagrams with scalar timestamps (several)
- [x] TikZ: same diagram with vector timestamps
- [x] TikZ: causal past/future cone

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

- [x] `L05` p2 — Recap
- [x] `L05` p3 — Happened-Before relation
- [x] `L05` p4 — Happened-Before Relation: Definition
- [x] `L05` p5 — Happened-Before Relation
- [x] `L05` p6 — Logical Clock
- [x] `L05` p7 — Scalar Logical Clock: an implementation
- [x] `L05` p8 — Scalar Logical Clock: example
- [x] `L05` p9 — Limits of Scalar Logical Clock
- [x] `L05` p10 — Vector Clock : definition
- [x] `L05` p11 — Vector Clock : an implementation
- [x] `L05` p12 — Vector Clock: an example
- [x] `L05` p13 — Vector Clock: properties
- [x] `L05` p14 — A comparison of Vector Clocks
- [x] `L05` p15 — Logical clock in distributed algorithms
- [x] `EX1` (Lecture 8 - Exercise sheet 1) — every exercise assigned to this chapter above (pages 1-2)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan: sec 1 happened-before (def, concurrency, causal past cone); sec 2 scalar clock (alg, clock condition proof, limits, total order with pid tie-break); sec 3 vector clock (alg, comparison def, meaning-of-components lemma, characterisation theorem with full proof, comparison table); sec 4 preview of uses.
- Own examples (a,b,c,d,e,f,g) used for the running scalar/vector example; the lecture's 3-process diagrams were not redrawn (they only illustrate the same rules); the slide note on e1||e3 equal timestamps is covered by the own run.
- EX1 Ex2: figure read from the PDF; e3 is a broadcast with a self-delivery (curved arrow, e5). Answers: a F, b T, c F (1 vs 1), d F (e8=5), e F (e8=[1,1,4]).
- EX1 Ex4: the exercise's convention (increment only before send, receives merge only) differs from the lecture's rule (increment at every event); solved under the exercise's convention, remark included. Not unique; no silent process possible.
- Beyond the course: matrix clocks/dotted version vectors one remark; Charron-Bost lower bound mentioned without citation. Join/leave exercise is a design discussion (not from the course).
- Lecture p10 says 'Mattern and Fridge'; the usual spelling is Fidge (used).

### Review 2026-11-13
Sources re-read (L05 p2-15 images, EX1 p1-2). Independently timestamped Ex3 and the own exercise with a script (scalar + vector, concurrent pairs): all book values correct (12 concurrent pairs each). Ex2 a-e re-derived: F, T, F, F (e8=5), F (e8=[1,1,4]): correct. Definitions/algorithms/proofs (clock condition, vector characterisation) valid. Lint 0/0; private build clean.
- ERROR (fixed) EX1 Ex4 solution: it read the logged vector (1,2,3,1) as p1's clock after the merge. The log line says "Rcvd Message ... Vector Clock", i.e. the timestamp carried by the message (sender's clock). Rewrote: ts = (1,2,3,1) exactly (sender already knew p1's first message), explicit execution with p2 as sender (p1 m0 -> p2; 3 msgs of p3 and 1 of p4 -> p2; p2 sends (1,1,3,1) then (1,2,3,1) to p1), non-uniqueness (sender p2/p3/p4), and note that the other reading gives ts=(a,2,3,1) with the same conclusions. (2) stays "No" (all components non-zero and increments only before sends => every process sent). Old remark claiming V1[1]>=2 under increment-on-receive replaced: with increment at every event V[j] counts all events, so (2) could change.
- Convention: exercise says "updated increasing before send" -> only-send increments; lecture rule increments at every event. Book solves under the exercise's convention and says so.
- SLIDE ERROR noted: L05 p14 says V(e) != V'(e') implies e || e'; false (should be incomparable). Book correctly uses incomparability. L05 p13 says V_i[j] counts events "p_i can know" - consistent with book's Property.
- NIT: lecture's 3-process diagrams (p8, p12) not redrawn; acceptable, own run covers the rules.
- Status set to reviewed.
