# Chapter 13 — Shared Registers: Safe, Regular and Atomic

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch13_shared_registers.tex`
- **Part 4:** Replication, Registers and Consistency
- **Prerequisites (read their text first):** ch08, ch07
- **Target size:** ~23 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 77 lecture slides/pages. Fewer than 17 is almost certainly incomplete; more than 31 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L16` pages/slides **1-77** — register specifications and algorithms *(file: `material/DDS-Lecture16-2025-2026.pdf`)*
- `XA` pages/slides **1-2** — Ex3 *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **1-2** — Ex3 *(file: `material/DDS-Lecture23-Compito_B.pdf`)*
- `EX4` pages/slides **2-3** — Ex3: atomic register algorithm analysis; Ex4: atomic register on a ring; Ex5: values returned by reads *(file: `material/DDS-Lecture20-Exercises4.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

- Define the register abstraction, operations, precedence/concurrency of operations
- Specify (1,N) regular and atomic registers (and their relationship with safe registers in ch16)
- Implement regular registers (read-one-write-all with P; majority quorum, fail-silent) and atomic registers (read-impose write-all; read-impose write-majority; from regular via (1,1) atomic)
- Decide for a given history which values each read may return under regular and atomic semantics (exam Ex3)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **The register abstraction** — operations read/write, assumptions, notation, precedence and concurrency between operations
2. **Register semantics** — serial/no failures; concurrency; failures; both
3. **Specifications** — (1,N) regular; (1,N) atomic; scenarios 1-5
4. **Regular register algorithms** — fail-stop read-one-write-all with P: algorithm, example, problem; fail-silent majority-voting: algorithm, example, correctness, necessity of majority
5. **From regular to atomic** — (1,N) regular -> (1,1) atomic (timestamp at reader) -> (1,N) atomic; write-back; why read-impose is needed (new/old inversion)
6. **Atomic algorithms** — read-impose write-all (fail-stop); read-impose write-majority (fail-silent): pseudocode, examples, correctness
7. **Exam skills: reading register histories** — procedure: for each read list concurrent writes + last preceding write; regular rule; atomic rule (order consistency); many worked examples; solved XA Ex3 and XB Ex3
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module boxes: regular register, atomic register
- algorithm listings and correctness proofs
- new/old inversion example
- 10+ worked histories with dsop diagrams
- full solution of XA Ex3 and XB Ex3 items 1-10

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: register histories with dsop (regular allows inversion, atomic does not)
- [x] TikZ: majority quorum read/write
- [x] TikZ: write-back phase

## Beyond the slides (the notes must be more complete than the lectures)

- Quorum intersection proof for majority
- Relationship atomic = linearizable register
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Ex3 in every exam: 10 T/F on a read/write history (regular vs atomic).

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XA Ex3
- XB Ex3
- EX4 Ex3 (what if P is only <>P; what if line 12 changes)
- EX4 Ex4 (atomic register over a ring with P)
- EX4 Ex5 (all possible read values, regular vs atomic)
- Trace read-impose write-majority with a slow replica
- Why does regular -> atomic need write-back? counterexample
- Design quorum sizes if f=2

## Cross-references

Forward/backward links to: ch12, ch14, ch16

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L16` p1 — Dependable Distributed Systems
- [x] `L16` p2 — Register: definition
- [x] `L16` p3 — Distributed Systems: register abstraction
- [x] `L16` p4 — Register operations
- [x] `L16` p5 — Register: Assumption
- [x] `L16` p6 — Register: Notation
- [x] `L16` p7 — Operations
- [x] `L16` p8 — Precedence between Operations
- [x] `L16` p9 — Example
- [x] `L16` p10 — Register Semantics: Serial System, No failures
- [x] `L16` p11 — Register semantics: Concurrency
- [x] `L16` p12 — Register semantics: failures
- [x] `L16` p13 — Register Semantics: Concurrency & Failures
- [x] `L16` p14 — Register Specification
- [x] `L16` p15 — (1,N) Regular Register: Specification
- [x] `L16` p16 — (1,N) Regular Register: Scenario
- [x] `L16` p17 — (1,N) Atomic Register: Specification
- [x] `L16` p18-19 — (1,N) Atomic Register: scenario
- [x] `L16` p20-24 — Scenario 1
- [x] `L16` p25 — Regular Register
- [x] `L16` p26 — (1,N) Regular Register: Interface
- [x] `L16` p27 — Fail-Stop Algorithm:
- [x] `L16` p28 — Read-One-Write-All RR: Communication Primitives
- [x] `L16` p29 — Fail-Stop Algorithm, Read-One-Write-All: (1,N)
- [x] `L16` p30-31 — (1,N) regular register
- [x] `L16` p32-37 — Example
- [x] `L16` p38 — (1,N) regular register
- [x] `L16` p39 — Read-One-Write-All RR: problem
- [x] `L16` p40-41 — Fail-silent algorithm:
- [x] `L16` p42 — (1,N) regular register
- [x] `L16` p43 — (1, N) Regular Register:
- [x] `L16` p44 — (1,N) regular register:
- [x] `L16` p45 — Functioning Scenario
- [x] `L16` p46-47 — Example
- [x] `L16` p48 — (1,N) regular register
- [x] `L16` p49 — Atomic Register Implementation
- [x] `L16` p50 — (1,N) Atomic Register: Interface
- [x] `L16` p51 — From (1,N) Regular to (1,N) Atomic Register
- [x] `L16` p52 — (1,N) Atomic Register
- [x] `L16` p53 — (1,N) Regular Register→(1,1) Atomic Register: PHASE 1
- [x] `L16` p54 — (1,N)Regular Register→ (1,1)Atomic Register
- [x] `L16` p55 — (1,N) Regular Register → (1,1) Atomic Register
- [x] `L16` p56-57 — <v ts> = <0, 0>
- [x] `L16` p58-60 — (1,1)Atomic Register → (1,N) Atomic Register:
- [x] `L16` p61 — reader
- [x] `L16` p62-63 — writer reader pw pr1 pr2
- [x] `L16` p64 — (1,1) Atomic Register→ (1,N) Atomic Register
- [x] `L16` p65 — (1,N) Atomic Register: Fail-Stop Algorithm
- [x] `L16` p66 — Read-Impose Write-All Algorithm
- [x] `L16` p67 — Read-Impose Write-All (1,N) Atomic Register
- [x] `L16` p68 — Read-Impose Write-All (1,N)
- [x] `L16` p69 — Correct = {p1, p2, p3, p4} Writeset={p2}
- [x] `L16` p70 — Read-Impose Write-All (1,N) Atomic Register
- [x] `L16` p71 — (1,N) Atomic Register: Fail-Silent Algorithm
- [x] `L16` p72-76 — Read-Impose Write-Majority (1,N) Atomic Register
- [x] `L16` p77 — References
- [x] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 1-2)
- [x] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 1-2)
- [x] `EX4` (Lecture 20 - Exercise sheet 4) — every exercise assigned to this chapter above (pages 2-3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline followed the brief: abstraction, semantics, specs (modules RR/AR, reading rule, scenarios 1-5, inversion), ROWA + majority regular (quorum theorem, necessity of majority), regular->atomic (phase 1 timestamps, phase 2 N^2 registers, write-back), RIWA and RIWM, exam method + worked histories, 10 exercises with full solutions.
- XA/XB Ex3 verdicts verified by brute force (script enumerating admissible read values and atomic combinations). XA: T,T,T,F,T,F,F,F,T,F. XB: F,F,T,F,F,F,F,F,F,T. EX4 Ex5: regular sets r1{1,2} r2{0,1,2} r3{1,2,3} r4{2,3} r5{2,3}; 44 of 72 combinations atomic.
- Read the figure coordinates from the exam PDFs; XB: the crash star overlaps the end of write(b); treated as failed write; verdicts do not depend on it. XB read4 ends where read1 starts: not asked, irrelevant.
- Slide notes: slide algorithms of (1,1)->(1,N) use indices ooar.reader.writer (inferred from the code); the textbook initialises val=bottom, the book uses 0 (initial value of the register); slide 47 shows an example for the majority algorithm with crashes (black dots) not reproduced, own examples used instead. Slides 32-37 ROWA example redrawn with own scenario.
- Extras: quorum intersection theorem, necessity of majority (indistinguishability proof), asymmetric quorums (Beyond), safe register remark (Beyond), thresholds table, ring algorithm (EX4 Ex4) own design with proof, EX4 Ex3 analysis.
- Doubts: length ~34 pages incl. end matter, above the brief's 31 max (dense figures/solutions). The EX4 Ex4 ring solution is an original design (no official solution).
- Cross-chapter: references ch:replication, ch:byzantine_registers, ch:cap_and_consistency, ch:failure_detectors_and_leader_election, ch:broadcast_abstractions, ch:point_to_point_links, ch:logical_time chapter-level only.

### Review 2026-11-13
- Verdicts independently re-derived from the exam page images (pixel geometry of every box): Exam A Ex3 = T,T,T,F,T,F,F,F,T,F; Exam B Ex3 = F,F,T,F,F,F,F,F,F,T; EX4 Ex5 regular sets and 44/72 atomic combinations (recomputed by script). All match the chapter. L16 module specs, ROWA, majority voting, phase 1/2, RIWA, RIWM re-read on page images: match.
- ERROR (fixed) EX4 Ex4 ring solution: termination was wrong. The invoker relaunched a lap on its own crash notification, but the predecessor of the crashed process may detect the crash later and send the new lap into the crashed process (lost forever). Rewrote the algorithm: each process keeps the last message per origin and resends it to its new `next` on crash of its successor; added trace and termination proof; single-process case handled by self-send.
- ERROR (fixed) Phase 1 algorithm initialised val to bottom: a first read returning the initial pair (0,0) would return bottom. Now (0,0), with a note on the textbook's convention.
- WARN (fixed) Exercise EX4 Ex3 referred to "line 12" but the book's algorithm numbers its lines differently: wording clarified. `\chaptersources` mentioned Lecture 17: removed.
- Not changed: length (~34 pp) above cap; no clear padding found (figures and solutions are dense). Minor: in the 'faulty optimisation' solution the first ack may be the reader's own, so the imposed value may be at one process only.
- Lint 0/0, private build clean (only cross-chapter refs undefined in the partial build; labels exist), figure check OK.

**Update 10/12/2026 (2026-2027 material).** Added the sample exam question of L01 p7 as `exe:ch13-statements` with solutions. Item 7 is read as two sequential reads (False).
