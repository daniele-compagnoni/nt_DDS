# Chapter 14 — Scaling Data Systems: CAP, PACELC and Weaker Consistency

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch14_cap_and_consistency.tex`
- **Part 4:** Replication, Registers and Consistency
- **Prerequisites (read their text first):** ch12, ch13, ch05
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 42 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L18` pages/slides **1-9** — history, scaling relational databases *(file: `material/DDS-Lecture18-2025-2026.pdf`)*
- `L18` pages/slides **19-51** — CAP, ACID/BASE, PACELC, partitions, version vectors, CRDTs *(file: `material/DDS-Lecture18-2025-2026.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain why/how relational systems scale (master/slave, sharding) and where it stops
- State the CAP theorem precisely (C = linearizability, A, P), sketch its proof, and explain the three 'forfeit' options
- Explain why '2 of 3' is misleading; state PACELC and the consistency/latency trade-off
- Describe partition management: detection, operations during partition, recovery
- Use version vectors to detect conflicts and describe CRDTs (state-based/operation-based)
- Relate ACID and BASE

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **A bit of history** — relational databases, scaling up, master/slave, sharding, other ways; today's NoSQL
2. **CAP theorem** — context, fundamental properties, statement, proof intuition (two partitions), forfeit partitions / availability / consistency, consistency boundary summary, observations
3. **CAP, ACID and BASE** — what each acronym means; mapping of systems
4. **Beyond CAP** — 2-of-3 is misleading; consistency/latency trade-off; PACELC
5. **Managing partitions** — detection, which operations to allow, recovery
6. **Reconciling divergent replicas** — version vectors with examples, CRDTs, other techniques (last-writer-wins ... see slide 50)
7. **Putting it together** — table: system choice vs CAP/PACELC classification (use only systems named on slides, others flagged)
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- Theorem box: CAP with precise assumptions + proof
- table: PACELC classes
- version vector worked examples
- CRDT examples (G-counter, OR-set: if slide mentions; otherwise flagged as extra)

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: CAP triangle/Venn with systems
- [x] TikZ: partition proof diagram (two sides)
- [x] TikZ: version vector evolution

## Beyond the slides (the notes must be more complete than the lectures)

- Gilbert-Lynch formalisation, brief
- Eventual consistency & session guarantees as one comparison table (flagged)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Conceptual: explain CAP/PACELC with examples; version vector comparison.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Classify given systems under CAP and PACELC
- Version vector conflict detection (3 replicas)
- Why can't a system be CA in a WAN?
- Design question: shopping cart under partition

## Cross-references

Forward/backward links to: ch12, ch13, ch05

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L18` p1 — Dependable Distributed Systems
- [x] `L18` p2 — Agenda
- [x] `L18` p3 — A little bit of History
- [x] `L18` p4 — Relational Databases History
- [x] `L18` p5 — Scaling Up
- [x] `L18` p6 — Scaling RDBMS – Master/Slave
- [x] `L18` p7 — Scaling RDBMS - Sharding
- [x] `L18` p8 — Other ways to scale RDBMS
- [x] `L18` p9 — Today…
- [x] `L18` p19 — Context
- [x] `L18` p20 — Fundamental Properties
- [x] `L18` p21 — CAP Theorem
- [x] `L18` p22 — Proof Intuition
- [x] `L18` p23 — consistency
- [x] `L18` p24 — The CAP Theorem
- [x] `L18` p25 — Forfeit Partitions
- [x] `L18` p26 — Observations
- [x] `L18` p27 — Forfeit Availability
- [x] `L18` p28 — Forfeit Consistency
- [x] `L18` p29 — Consistency Boundary Summary
- [x] `L18` p30 — (untitled / figure only)
- [x] `L18` p31-33 — CAP, ACID and BASE
- [x] `L18` p34 — Warning!
- [x] `L18` p35 — 2 out of 3 is misleading
- [x] `L18` p36 — 2 of 3 is misleading
- [x] `L18` p37-38 — Consistency/Latency Trade Off
- [x] `L18` p39 — PACELC
- [x] `L18` p40 — Partition
- [x] `L18` p41 — Partitions Management
- [x] `L18` p42-43 — Partition Detection
- [x] `L18` p44 — Which Operations Should
- [x] `L18` p45 — Partition Recovery
- [x] `L18` p46 — Basic Techniques: Version Vector
- [x] `L18` p47 — Version Vectors: example
- [x] `L18` p48 — Basic Techniques: Version Vector
- [x] `L18` p49 — Basic Techniques: CRDT
- [x] `L18` p50 — Basic Techniques:
- [x] `L18` p51 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline followed the brief; history (master/slave, sharding), CAP (definitions, theorem, two-partition proof, forfeit table, triangle), ACID/BASE, beyond CAP (PACELC, latency numeric example), partition management, version vectors/CRDT/compensation, summary table, 8 exercises with solutions.
- Slide errors: the version-vector example slide labels the pair ts(A) < ts(B) but the drawn vectors give B=(1,0,0) < A=(1,1,0) (labels swapped); the same slide says 'ts(A) != ts(B) then A||B', which is wrong as stated (different vectors can be ordered): the book states the entry-wise rule. The ACID slide calls I 'Integrity' (it is Isolation; slide text describes isolation).
- Slide 30 (NoSQL triangle with system names) redrawn in TikZ as a list; flagged as indicative.
- Extras flagged Beyond the course: PACELC classes of named systems (Abadi), state/operation-based CRDTs, grow-only counter (not on slides; labelled 'standard example' in the text). Gilbert-Lynch formalisation kept to the asynchronous-model statement.
- Slides 10-18 (replication) belong to ch12 and are not covered here. Slide 51 lists references only (Brewer, Abadi, Raynal-Schiper): not added to the bibliography (no verified entries added).
- Doubts: the shopping-cart exercise solution describes tombstones/add-wins informally; slide only says Amazon's cart uses a lattice (union).

### Review 2026-11-13
- Re-read L18 slides 25-36, 46-51 on page images: forfeit table, observations, ACID/BASE table, version vectors, CRDT, compensation all match; author's note on swapped ts(A)/ts(B) labels on the version-vector slide is correct. Recomputed: exercise vv (merged (3,1,0), (3,1,1), resolved (4,1,1)), latency (82 ms vs 2 ms = 41x; 124 vs 4 = 31x), CRDT counter (4,7), value 11: all correct.
- No errors found. PACELC remark (Dynamo/Cassandra/Riak PA/EL, BigTable/HBase PC/EC, MongoDB PA/EC, PNUTS PC/EL) agrees with Abadi 2012 and is flagged Beyond the course.
- NIT: the brief asks for a CAP/PACELC classification table; the PACELC classes are given only in the remark (course does not classify), acceptable. Brewer 2000/Gilbert-Lynch 2002 attribution is correct but not in the course material (stated without a Beyond flag).
- Lint 0/0, private build clean.
