# Chapter 11 — Ordered Broadcast: FIFO, Causal and Total Order

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch11_ordered_broadcast.tex`
- **Part 3:** Agreement among Crash-Prone Processes
- **Prerequisites (read their text first):** ch08, ch09, ch05
- **Target size:** ~23 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 74 lecture slides/pages. Fewer than 17 is almost certainly incomplete; more than 31 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L13` pages/slides **1-40** — FIFO, causal, total order broadcast; relationships; exercises *(file: `material/DDS-Lecture13-2025-2026.pdf`)*
- `L14` pages/slides **1-34** — total order specification family and implementation with consensus *(file: `material/DDS-Lecture14-2025-2026.pdf`)*
- `EX4` pages/slides **1-3** — Ex1, Ex2, Ex6: causal order / TO sequences and completions *(file: `material/DDS-Lecture20-Exercises4.pdf`)*
- `EX3` pages/slides **1,3** — Ex1: causal sequences; Ex5: FIFO broadcast algorithm property analysis *(file: `material/DDS-Lecture17-Exercises3.pdf`)*
- `XA` pages/slides **1-3** — Ex2 items 6-10 *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **1-3** — Ex2 items 6-10 *(file: `material/DDS-Lecture23-Compito_B.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify FIFO, causal-order, and the family of total-order broadcasts TO(agreement type, ordering type) (UA/NUA, SUTO/WUTO/SNUTO/WNUTO)
- Implement FIFO broadcast and waiting/non-waiting causal broadcast and total-order broadcast (consensus-based)
- Prove safety (induction) and liveness of causal broadcast
- Decide which specifications a given run satisfies and enumerate all valid delivery sequences
- Understand the relationship between consensus (uniform/non-uniform) and total order (ch09/Section 'Consensus and TO')

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Why ordering** — advantages of ordered communication; the hierarchy of guarantees
2. **FIFO broadcast** — spec, implementation with sequence numbers, examples 1-3
3. **Causal-order broadcast** — spec, waiting implementation (vector clock/past), non-waiting implementation, examples, safety proof (K=0 and inductive), liveness
4. **Total-order broadcast: the specification family** — agreement property (uniform/non-uniform), ordering property (strong/weak, uniform/non-uniform), all combinations, how to read TO(A,O) names; L14 slides 3-16
5. **Implementing total-order broadcast** — consensus-based algorithm, example, interplay of uniform/non-uniform consensus and URB/NURB (L14 25-33)
6. **Relationships among broadcast specifications** — diagram of strengths; 'let's identify' executions 1-4 (L13 31-36)
7. **Exam skills** — step-by-step procedure to decide which TO variant a run satisfies; enumerate causal-order sequences; hypothetical modification questions
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- modules for FIFO, CO, TO variants; table of TO variants with a one-line meaning and a minimal counterexample each
- algorithm listings and proofs
- 10+ worked history examples
- Full solved XA Ex2 items 6-10, XB Ex2 items 6-10, EX3 Ex1, EX4 Ex1

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: FIFO violation, causal violation, total-order violation minimal examples
- [ ] TikZ: lattice of TO variants
- [ ] TikZ: waiting causal broadcast example

## Beyond the slides (the notes must be more complete than the lectures)

- Clear statement of the difference between weak and strong uniform total order (with an explicit 'process delivers message that no one else delivers' scenario)
- Why total order implies replicated state machines (forward ref ch12)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Highest-yield topic: exams A and B Ex2 items 6-10 are about TO(.,.) names.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XA Ex2 items 6-10
- XB Ex2 items 6-10
- EX4 Ex1, Ex2, Ex6 (all delivery sequences / completions)
- EX3 Ex1 and Ex5 (FIFO algorithm over perfect vs fair-loss links)
- Construct a run satisfying TO(NUA,WNUTO) but not TO(UA,WNUTO)

## Cross-references

Forward/backward links to: ch08, ch09, ch12

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L13` p1 — Dependable Distributed Systems
- [ ] `L13` p2 — Ordered Communication
- [ ] `L13` p3 — Advantages of ordered communication
- [ ] `L13` p4 — FIFO Broadcast - Specification
- [ ] `L13` p5-7 — Example
- [ ] `L13` p8 — FIFO Broadcast - Implementation
- [ ] `L13` p9-11 — Example 1
- [ ] `L13` p12-14 — Causal Order Broadcast
- [ ] `L13` p15-17 — Example 1
- [ ] `L13` p18 — Causal Order Broadcast
- [ ] `L13` p19 — Waiting Causal Broadcast example
- [ ] `L13` p20 — Causal Order Broadcast: Safety
- [ ] `L13` p21 — Proof – basic case (K=0)
- [ ] `L13` p22 — Case 1 – brodacast produced by the same
- [ ] `L13` p23 — Case 2 – brodacast produced by distinct
- [ ] `L13` p24 — Proof – Inductive step(k>0)
- [ ] `L13` p25 — Causal Order Broadcast: Liveness
- [ ] `L13` p26 — Causal Order Broadcast
- [ ] `L13` p27 — Non-Waiting Causal Broadcast
- [ ] `L13` p28 — Advantages of Ordered Communication
- [ ] `L13` p29-30 — Total Order Broadcast
- [ ] `L13` p31 — Relationship between Broadcast Specifications
- [ ] `L13` p32 — Let’s Identify
- [ ] `L13` p33-36 — Execution 1
- [ ] `L13` p37-39 — Exercise
- [ ] `L13` p40 — References
- [ ] `L14` p1 — Dependable Distributed Systems
- [ ] `L14` p2 — System model
- [ ] `L14` p3-7 — TO specifications
- [ ] `L14` p8-9 — The Agreement property
- [ ] `L14` p10 — The Ordering Property
- [ ] `L14` p11-12 — The Order Property
- [ ] `L14` p13 — The Order property (2)
- [ ] `L14` p14 — TO specifications
- [ ] `L14` p15 — TO specifications (2)
- [ ] `L14` p16 — TO specifications (3)
- [ ] `L14` p17 — Total Order Implementation
- [ ] `L14` p18 — Total Order Algorithm
- [ ] `L14` p19-23 — Example
- [ ] `L14` p24 — Exercice
- [ ] `L14` p25 — Example 1 (UC and URB)
- [ ] `L14` p26 — Example 2 (UC and URB)
- [ ] `L14` p27 — Uniform Consensus (UC) and
- [ ] `L14` p28 — Example (NUC and URB)
- [ ] `L14` p29 — Non Uniform Consensus (NUC) and
- [ ] `L14` p30 — Example (NUC and NURB)
- [ ] `L14` p31 — Non Uniform Consensus (NUC) and
- [ ] `L14` p32 — Consensus
- [ ] `L14` p33 — Exercice
- [ ] `L14` p34 — References
- [ ] `EX4` (Lecture 20 - Exercise sheet 4) — every exercise assigned to this chapter above (pages 1-3)
- [ ] `EX3` (Lecture 17 - Exercise sheet 3) — every exercise assigned to this chapter above (pages 1,3)
- [ ] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 1-3)
- [ ] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 1-3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
