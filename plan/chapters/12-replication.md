# Chapter 12 — Replication and Consistency Criteria

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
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

- [ ] TikZ: linearizable vs non-linearizable queue histories
- [ ] TikZ: primary-backup scenarios 1-3
- [ ] TikZ: active replication message flow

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

- [ ] `L15` p1 — Dependable Distributed Systems
- [ ] `L15` p2 — Motivation
- [ ] `L15` p3 — System Model
- [ ] `L15` p4 — Replication: requirements
- [ ] `L15` p5 — Consistency criteria
- [ ] `L15` p6 — Linearizability
- [ ] `L15` p7 — Example: simple variable
- [ ] `L15` p8-9 — Example: FIFO Queue
- [ ] `L15` p10 — A Sufficient Condition for
- [ ] `L15` p11 — Replication Techniques
- [ ] `L15` p12 — Passive Replication
- [ ] `L15` p13 — Primary Backup
- [ ] `L15` p14 — Primary Backup Scenario
- [ ] `L15` p15-16 — Primary Backup:
- [ ] `L15` p17-19 — Scenario 1
- [ ] `L15` p20-24 — Active Replication
- [ ] `L15` p25 — References
- [ ] `L18` p10 — Replication
- [ ] `L18` p11 — Replication as a way to scale up
- [ ] `L18` p12 — Replication Model
- [ ] `L18` p13 — Requirements
- [ ] `L18` p14 — Consistency: Linearizability
- [ ] `L18` p15 — Linearizability: Idea
- [ ] `L18` p16 — Basic Replication Techniques
- [ ] `L18` p17 — Passive Replication
- [ ] `L18` p18 — Active Replication
- [ ] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
