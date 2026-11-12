# Chapter 7 — Failure Detectors and Leader Election

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch07_failure_detectors_and_leader_election.tex`
- **Part 2:** Time, Order and Coordination
- **Prerequisites (read their text first):** ch03
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 40 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L07` pages/slides **1-40** — failure detector abstraction, P, <>P, leader election, Omega, crash-recovery variant *(file: `material/DDS-Lecture7-2025-2026.pdf`)*
- `EX2` pages/slides **1-2** — Ex1: failure detector with channel types A/B; Ex2: leader election on a line (solution given) *(file: `material/DDS-Lecture10-Exercices2.pdf`)*
- `EX3` pages/slides **1** — Ex2: perfect failure detector on a line with oracle *(file: `material/DDS-Lecture17-Exercises3.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain completeness and accuracy (strong/weak, eventual) and the failure detector classes
- Implement a perfect failure detector (synchronous) and an eventually perfect one (partial synchrony) and prove correctness
- Specify leader election and eventual leader election (Omega), implement them using failure detectors
- Know the crash-recovery version of Omega with fair-lossy links and epoch counters/candidates
- Reason on when failure detection is possible given link types (EX2)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Failure detector abstraction** — why detect failures, interface <Crash|p>, classification by completeness and accuracy, role of timing assumptions
2. **Perfect failure detector (P)** — specification, implementation with heartbeats/timeouts in synchronous systems, correctness proof
3. **Eventually perfect failure detector (<>P)** — specification, timeout-increase rule, example, correctness (eventual strong accuracy)
4. **Leader election** — specification (LE1-LE?), implementation using P, worked examples 1-4, correctness
5. **Eventual leader election (Omega)** — specification, observation on Omega, implementation, example, relation to <>P, why it matters for consensus (Paxos, ch10)
6. **Omega in crash-recovery systems** — fair-lossy links + timeouts, candidates/epochs, example with candidates1={<1,2>,<1,3>,<2,1>} (check slide 39)
7. **Impossibility and design questions** — when can a perfect FD be built given link types A (timely) and B (probabilistic) (EX2 Ex1), oracle-based line detector (EX3 Ex2)
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module boxes: P, <>P, LE, Omega
- algorithms with proofs
- comparison table of detector classes (completeness/accuracy)
- Answer to exam B Ex1: specification of eventual leader election + implementation + system-model discussion (model answer)

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: heartbeat/timeouts with false suspicion and timeout increase
- [ ] TikZ: leader election example runs (4 examples)
- [ ] TikZ: topologies with channel types for EX2

## Beyond the slides (the notes must be more complete than the lectures)

- Chandra-Toueg hierarchy as a one-table overview (S, <>S, W, <>W) flagged as background
- Why Omega is the weakest FD to solve consensus (statement only)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Exam B Ex1 literally asks for the specification and implementation of eventual leader election and a discussion of the system model; very likely recurring.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XB Ex1 model answer
- EX2 Ex1 (three sub-questions)
- EX3 Ex2 (FD on a line with oracle)
- Trace <>P with message delay jump
- Show that Omega can be built from <>P

## Cross-references

Forward/backward links to: ch09, ch10

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L07` p1 — Dependable Distributed Systems
- [ ] `L07` p2-3 — Recap on Timing Assumptions
- [ ] `L07` p4 — Failure Detector Abstraction
- [ ] `L07` p5-7 — Failure Detectors Classification
- [ ] `L07` p8-10 — Perfect Failure detectors (P)
- [ ] `L07` p11 — Correctness
- [ ] `L07` p12-13 — Eventually perfect failure
- [ ] `L07` p14 — Basic constructions rules of an eventually
- [ ] `L07` p15 — Eventually perfect failure
- [ ] `L07` p16 — Correctness
- [ ] `L07` p17 — References
- [ ] `L07` p18 — Dependable Distributed Systems
- [ ] `L07` p19-20 — Recap on Timing Assumptions
- [ ] `L07` p21 — An alternative
- [ ] `L07` p22 — Leader Election Specification
- [ ] `L07` p23 — Leader Election Implementation
- [ ] `L07` p24-27 — Example
- [ ] `L07` p28 — Correctness
- [ ] `L07` p29 — Eventual leader election ()
- [ ] `L07` p30 — Observation on 
- [ ] `L07` p31 — Eventual leader election ()
- [ ] `L07` p32 —  Implementation
- [ ] `L07` p33-34 — Example
- [ ] `L07` p35 — Eventual leader election ()
- [ ] `L07` p36-37 —  With crash-recovery, fair lossy links and timeouts
- [ ] `L07` p38 — Example
- [ ] `L07` p39 — candidates1={<1, 2>, <1, 3>, <2, 1>}
- [ ] `L07` p40 — References
- [ ] `EX2` (Lecture 10 - Exercise sheet 2) — every exercise assigned to this chapter above (pages 1-2)
- [ ] `EX3` (Lecture 17 - Exercise sheet 3) — every exercise assigned to this chapter above (pages 1)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
