# Chapter 12 — Replication and Consistency Criteria

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch12_replication.tex`
- **Part 4:** Replication, Registers and Consistency
- **Prerequisites (read their text first):** ch08, ch11
- **Target size:** ~15 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 34 lecture slides/pages. Fewer than 9 is almost certainly incomplete; more than 23 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L15` pages/slides **1-25** — motivation, linearizability, primary-backup, active replication *(file: `material/DDS-Lecture15-2025-2026.pdf`)*
- `L18` pages/slides **10-18** — replication as a way to scale, models and requirements *(file: `material/DDS-Lecture18-2025-2026.pdf`)*
- `XB` pages/slides **3** — Ex5: linearizable set object *(file: `material/DDS-Lecture23-Compito_B.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain replication goals and the replication model (clients, replicas, operations, request/response)
- Define linearizability and the sufficient condition used by the slides; test histories for linearizability (variable, FIFO queue examples)
- Describe passive (primary-backup) and active (state machine) replication with failure scenarios 1-3
- Write pseudocode for a linearizable replicated object using the primitives of the course (exam B Ex5)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Why replicate** — fault tolerance, performance, scalability; replication requirements and consistency criteria
2. **Linearizability** — definition (real-time order + legal sequential history), simple register example, FIFO queue examples 1-2, a sufficient condition (replicas apply operations in the same total order consistent with real time)
3. **Passive replication (primary-backup)** — protocol, scenarios 1-3 (crash of primary before/after update), requirement of a perfect FD/view change
4. **Active replication** — state machine approach, determinism, total-order broadcast, clients, example, comparison
5. **Passive vs active** — table: latency, cost, determinism, failure transparency
6. **Designing a replicated object (exam skill)** — method + fully solved XB Ex5 (linearizable set with URB and P)
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- definition boxes: linearizability, replica, state machine
- algorithm listings for primary-backup and active replication
- solved XB Ex5 with correctness argument
- worked linearizability checks

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: linearizable vs non-linearizable queue histories
- [x] TikZ: primary-backup scenarios 1-3
- [x] TikZ: active replication message flow

## Beyond the slides (the notes must be more complete than the lectures)

- Sequential consistency vs linearizability (short, flagged as comparison)
- Idempotency / duplicate requests handling
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Exam B Ex5 asks to write the pseudocode of a linearizable replicated set.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XB Ex5
- Is this history linearizable? (3 histories)
- Design a replicated counter and a replicated queue
- Scenario analysis: primary crashes after replying

## Cross-references

Forward/backward links to: ch11, ch13, ch14

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L15` p1 — Dependable Distributed Systems
- [x] `L15` p2 — Motivation
- [x] `L15` p3 — System Model
- [x] `L15` p4 — Replication: requirements
- [x] `L15` p5 — Consistency criteria
- [x] `L15` p6 — Linearizability
- [x] `L15` p7 — Example: simple variable
- [x] `L15` p8-9 — Example: FIFO Queue
- [x] `L15` p10 — A Sufficient Condition for
- [x] `L15` p11 — Replication Techniques
- [x] `L15` p12 — Passive Replication
- [x] `L15` p13 — Primary Backup
- [x] `L15` p14 — Primary Backup Scenario
- [x] `L15` p15-16 — Primary Backup:
- [x] `L15` p17-19 — Scenario 1
- [x] `L15` p20-24 — Active Replication
- [x] `L15` p25 — References
- [x] `L18` p10 — Replication
- [x] `L18` p11 — Replication as a way to scale up
- [x] `L18` p12 — Replication Model
- [x] `L18` p13 — Requirements
- [x] `L18` p14 — Consistency: Linearizability
- [x] `L18` p15 — Linearizability: Idea
- [x] `L18` p16 — Basic Replication Techniques
- [x] `L18` p17 — Passive Replication
- [x] `L18` p18 — Active Replication
- [x] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: Why replicate (availability 1-p^n numeric example, model, requirements, criteria) / Linearizability (def, variable + queue examples, method, sufficient condition as property) / Passive replication (scenarios 1-3 figure, full primary-backup algorithm with URB + perfect FD, linearizability proof, why acks, idempotence) / Active replication (state machine, algorithm with TO including clients, linearizability proof from WUTO, pitfalls) / comparison table / design method + XB Ex5 solved / end matter (7 exercises).
- Design choices (not on the slides, flagged): the primary-backup pseudocode is my own design consistent with the slide description; updates carry the whole state + reply table + version (epoch = primary rank, counter) so a new primary can overwrite partial updates; acknowledgements are needed even with URB (URB gives only eventual delivery).
- Slide issues: L15 sufficient-condition slide says replicas "handle" invocations (atomicity/ordering) without stating the real-time requirement; proved it for active replication via TO. L15 does not say how atomicity in Scenario 3 is obtained; solved via URB + versions.
- Beyond the course: sequential consistency/causal consistency remark; idempotence discussion.
- Not done: L18 slides add no content beyond L15 (replication model, requirements, linearizability idea): merged. Grey build (make print) not run (concurrent builds forbidden); checked partial private build only.

### Review 2026-11-13 (independent reviewer)
- Checked vs L15/L18 slide images: linearizability definition, variable and queue examples (S=O2,O1,O3,O4; both deq->b not legal), sufficient condition, passive scenarios 1-3, active replication; XB Ex5 statement matches the exam page (clients/replicas partition, P for all, URB for replicas). Exercise answers re-derived: hist (1) not lin., (2) first part lin. extended part not, (3) not lin.; numeric n=4 (0.05^3=1.25e-4 > 1e-5 >= 6.25e-6); seq. consistency exercise correct.
- ERROR fixed (own-design primary-backup, linearizability): a new primary answered duplicates and Gets from its state without making that state known to all replicas. Counter-run: p1 crashes during Add(v) after p2 adopted the update; p2 (new primary) answers the client's retransmission, crashes; p3, which has not yet URB-delivered the update, becomes primary and serves a Get without v after Add(v) completed. Fix: a new primary first runs a synchronisation round (broadcast of its current state under a fresh version, wait for acks of all non-crashed replicas) before serving anything; added variable synced and rules to Alg. ch12-pb, to the proof (in-flight paragraph rewritten), to the XB Ex5 correctness text and the solution code. Proof remains a sketch.
- Remaining design notes: the algorithm is the writer's own (flagged); version=(rank,counter) is sound because primaries are lowest-alive and hence have increasing ranks; active-replication theorem needs TO(UA,WUTO) and is correct.
- WARN: grey build (make print) not run (private builds only); ch12 is about 17 pages (within cap 23). Lint 0 errors, no overfull.
