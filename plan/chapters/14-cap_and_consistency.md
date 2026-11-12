# Chapter 14 — Scaling Data Systems: CAP, PACELC and Weaker Consistency

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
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

- [ ] TikZ: CAP triangle/Venn with systems
- [ ] TikZ: partition proof diagram (two sides)
- [ ] TikZ: version vector evolution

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

- [ ] `L18` p1 — Dependable Distributed Systems
- [ ] `L18` p2 — Agenda
- [ ] `L18` p3 — A little bit of History
- [ ] `L18` p4 — Relational Databases History
- [ ] `L18` p5 — Scaling Up
- [ ] `L18` p6 — Scaling RDBMS – Master/Slave
- [ ] `L18` p7 — Scaling RDBMS - Sharding
- [ ] `L18` p8 — Other ways to scale RDBMS
- [ ] `L18` p9 — Today…
- [ ] `L18` p19 — Context
- [ ] `L18` p20 — Fundamental Properties
- [ ] `L18` p21 — CAP Theorem
- [ ] `L18` p22 — Proof Intuition
- [ ] `L18` p23 — consistency
- [ ] `L18` p24 — The CAP Theorem
- [ ] `L18` p25 — Forfeit Partitions
- [ ] `L18` p26 — Observations
- [ ] `L18` p27 — Forfeit Availability
- [ ] `L18` p28 — Forfeit Consistency
- [ ] `L18` p29 — Consistency Boundary Summary
- [ ] `L18` p30 — (untitled / figure only)
- [ ] `L18` p31-33 — CAP, ACID and BASE
- [ ] `L18` p34 — Warning!
- [ ] `L18` p35 — 2 out of 3 is misleading
- [ ] `L18` p36 — 2 of 3 is misleading
- [ ] `L18` p37-38 — Consistency/Latency Trade Off
- [ ] `L18` p39 — PACELC
- [ ] `L18` p40 — Partition
- [ ] `L18` p41 — Partitions Management
- [ ] `L18` p42-43 — Partition Detection
- [ ] `L18` p44 — Which Operations Should
- [ ] `L18` p45 — Partition Recovery
- [ ] `L18` p46 — Basic Techniques: Version Vector
- [ ] `L18` p47 — Version Vectors: example
- [ ] `L18` p48 — Basic Techniques: Version Vector
- [ ] `L18` p49 — Basic Techniques: CRDT
- [ ] `L18` p50 — Basic Techniques:
- [ ] `L18` p51 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
