# Chapter 6 — Distributed Mutual Exclusion

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch06_distributed_mutual_exclusion.tex`
- **Part 2:** Time, Order and Coordination
- **Prerequisites (read their text first):** ch05
- **Target size:** ~21 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 63 lecture slides/pages. Fewer than 15 is almost certainly incomplete; more than 29 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L05` pages/slides **16-46** — problem, Lamport's and Ricart-Agrawala's algorithms *(file: `material/DDS-Lecture5-2025-2026.pdf`)*
- `L06` pages/slides **1-32** — coordinator, token ring, quorum-based algorithms *(file: `material/DDS-Lecture6-2025-2026.pdf`)*
- `EX2` pages/slides **3-5** — Ex4: make mutual-exclusion algorithms crash-tolerant (leader-based solution given) *(file: `material/DDS-Lecture10-Exercices2.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify mutual exclusion (safety: ME1, liveness: no deadlock/no starvation, fairness/ordering) and the system model
- Describe, execute and compare Lamport's, Ricart-Agrawala's, coordinator-based, token-ring and quorum-based algorithms
- Compute message complexity, synchronisation delay and failure behaviour of each
- Prove safety of Lamport's algorithm

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **The mutual exclusion problem** — critical section, abstraction (enter/exit events), properties, performance metrics (messages per CS, synchronisation delay, response time), failure assumptions; taxonomy: timestamp-based, coordinator-based, token-based, quorum-based
2. **Lamport's algorithm** — request queue, REQUEST/REPLY/RELEASE, entry condition, long worked example, safety proof, properties (fairness FIFO by timestamp), performance 3(n-1)
3. **Ricart-Agrawala** — deferred replies, implementation, example, 2(n-1) messages, comparison with Lamport
4. **Coordinator-based** — centralised algorithm, example, discussion (single point of failure, 3 messages)
5. **Token ring** — logical ring, token circulation, example, discussion (token loss, idle traffic)
6. **Quorum-based** — voting sets, intersection property, example, WARNING slide (deadlock / failure assumptions) - read carefully
7. **Comparison** — table: messages/entry, delay, failure tolerance, fairness, bottleneck
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module box for mutual exclusion
- algorithm listings for each protocol in course notation
- message-sequence worked examples for Lamport and Ricart-Agrawala on the same scenario so the reader can compare
- comparison table

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: Lamport algorithm, 3 processes, step by step (several snapshots with queues)
- [ ] TikZ: Ricart-Agrawala same scenario
- [ ] TikZ: token ring and quorum structure (grid quorums)

## Beyond the slides (the notes must be more complete than the lectures)

- Derive minimal quorum size ~ sqrt(n) for grid quorums
- Prove Ricart-Agrawala safety
- Discuss starvation/deadlock for quorum-based and how Maekawa's idea is used
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Run the algorithm on a scenario, count messages, discuss failures.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- EX2 Ex4 (crash-tolerant coordinator-based mutex with P: understand the given solution; then adapt Ricart-Agrawala and token ring)
- Simulate Lamport for 3 processes requesting concurrently
- Same for Ricart-Agrawala
- Message counts for n=10
- Which algorithm survives a crash of one process? Justify
- Design quorums for n=9

## Cross-references

Forward/backward links to: ch05, ch07

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L05` p16 — Distributed Mutual
- [ ] `L05` p17 — The Mutual Exclusion Problem
- [ ] `L05` p18 — System Model
- [ ] `L05` p19 — The Mutual Exclusion abstraction
- [ ] `L05` p20 — Different Approaches to
- [ ] `L05` p21 — Timestamp-based algorithm: Lamport’s Distributed
- [ ] `L05` p22-23 — Lamport’s algorithm: implementation
- [ ] `L05` p24-29 — Lamport’s algorithm: example
- [ ] `L05` p30 — Lamport’s algorithm: safety proof
- [ ] `L05` p31 — Lamport’s algorithm: properties
- [ ] `L05` p32 — Lamport’s algorithm: performances
- [ ] `L05` p33 — Ricart-Agrawala’s algorithm: implementation
- [ ] `L05` p34-46 — Ricart-Agrawala’s algorithm: example
- [ ] `L06` p1 — Dependable Distributed Systems
- [ ] `L06` p2 — Recap - The Mutual Exclusion
- [ ] `L06` p3 — Recap - System Model
- [ ] `L06` p4 — Recap - The Mutual Exclusion
- [ ] `L06` p5 — Recap - Different Approaches to
- [ ] `L06` p6 — Coordinator-based Distributed
- [ ] `L06` p7-15 — Example
- [ ] `L06` p16 — Example ok()
- [ ] `L06` p17 — Discussion
- [ ] `L06` p18-23 — Token-based Algorithm on Logical Ring
- [ ] `L06` p24 — Token-based Algorithm on Logical
- [ ] `L06` p25 — Discussion
- [ ] `L06` p26-28 — Quorum-based Algorithm –
- [ ] `L06` p29-30 — Example
- [ ] `L06` p31 — WARNING!
- [ ] `L06` p32 — Reference
- [ ] `EX2` (Lecture 10 - Exercise sheet 2) — every exercise assigned to this chapter above (pages 3-5)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
