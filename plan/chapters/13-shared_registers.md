# Chapter 13 — Shared Registers: Safe, Regular and Atomic

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch13_shared_registers.tex`
- **Part 4:** Replication, Registers and Consistency
- **Prerequisites (read their text first):** ch08, ch07
- **Target size:** ~23 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 77 lecture slides/pages. Fewer than 17 is almost certainly incomplete; more than 31 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L16` pages/slides **1-77** — register specifications and algorithms *(file: `material/DDS-Lecture16-2025-2026.pdf`)*
- `XA` pages/slides **1-2** — Ex3 *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **1-2** — Ex3 *(file: `material/DDS-Lecture23-Compito_B.pdf`)*
- `EX4` pages/slides **2-3** — Ex3: atomic register algorithm analysis; Ex4: atomic register on a ring; Ex5: values returned by reads *(file: `material/DDS-Lecture20-Exercises4.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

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

- [ ] TikZ: register histories with dsop (regular allows inversion, atomic does not)
- [ ] TikZ: majority quorum read/write
- [ ] TikZ: write-back phase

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

- [ ] `L16` p1 — Dependable Distributed Systems
- [ ] `L16` p2 — Register: definition
- [ ] `L16` p3 — Distributed Systems: register abstraction
- [ ] `L16` p4 — Register operations
- [ ] `L16` p5 — Register: Assumption
- [ ] `L16` p6 — Register: Notation
- [ ] `L16` p7 — Operations
- [ ] `L16` p8 — Precedence between Operations
- [ ] `L16` p9 — Example
- [ ] `L16` p10 — Register Semantics: Serial System, No failures
- [ ] `L16` p11 — Register semantics: Concurrency
- [ ] `L16` p12 — Register semantics: failures
- [ ] `L16` p13 — Register Semantics: Concurrency & Failures
- [ ] `L16` p14 — Register Specification
- [ ] `L16` p15 — (1,N) Regular Register: Specification
- [ ] `L16` p16 — (1,N) Regular Register: Scenario
- [ ] `L16` p17 — (1,N) Atomic Register: Specification
- [ ] `L16` p18-19 — (1,N) Atomic Register: scenario
- [ ] `L16` p20-24 — Scenario 1
- [ ] `L16` p25 — Regular Register
- [ ] `L16` p26 — (1,N) Regular Register: Interface
- [ ] `L16` p27 — Fail-Stop Algorithm:
- [ ] `L16` p28 — Read-One-Write-All RR: Communication Primitives
- [ ] `L16` p29 — Fail-Stop Algorithm, Read-One-Write-All: (1,N)
- [ ] `L16` p30-31 — (1,N) regular register
- [ ] `L16` p32-37 — Example
- [ ] `L16` p38 — (1,N) regular register
- [ ] `L16` p39 — Read-One-Write-All RR: problem
- [ ] `L16` p40-41 — Fail-silent algorithm:
- [ ] `L16` p42 — (1,N) regular register
- [ ] `L16` p43 — (1, N) Regular Register:
- [ ] `L16` p44 — (1,N) regular register:
- [ ] `L16` p45 — Functioning Scenario
- [ ] `L16` p46-47 — Example
- [ ] `L16` p48 — (1,N) regular register
- [ ] `L16` p49 — Atomic Register Implementation
- [ ] `L16` p50 — (1,N) Atomic Register: Interface
- [ ] `L16` p51 — From (1,N) Regular to (1,N) Atomic Register
- [ ] `L16` p52 — (1,N) Atomic Register
- [ ] `L16` p53 — (1,N) Regular Register→(1,1) Atomic Register: PHASE 1
- [ ] `L16` p54 — (1,N)Regular Register→ (1,1)Atomic Register
- [ ] `L16` p55 — (1,N) Regular Register → (1,1) Atomic Register
- [ ] `L16` p56-57 — <v ts> = <0, 0>
- [ ] `L16` p58-60 — (1,1)Atomic Register → (1,N) Atomic Register:
- [ ] `L16` p61 — reader
- [ ] `L16` p62-63 — writer reader pw pr1 pr2
- [ ] `L16` p64 — (1,1) Atomic Register→ (1,N) Atomic Register
- [ ] `L16` p65 — (1,N) Atomic Register: Fail-Stop Algorithm
- [ ] `L16` p66 — Read-Impose Write-All Algorithm
- [ ] `L16` p67 — Read-Impose Write-All (1,N) Atomic Register
- [ ] `L16` p68 — Read-Impose Write-All (1,N)
- [ ] `L16` p69 — Correct = {p1, p2, p3, p4} Writeset={p2}
- [ ] `L16` p70 — Read-Impose Write-All (1,N) Atomic Register
- [ ] `L16` p71 — (1,N) Atomic Register: Fail-Silent Algorithm
- [ ] `L16` p72-76 — Read-Impose Write-Majority (1,N) Atomic Register
- [ ] `L16` p77 — References
- [ ] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 1-2)
- [ ] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 1-2)
- [ ] `EX4` (Lecture 20 - Exercise sheet 4) — every exercise assigned to this chapter above (pages 2-3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
