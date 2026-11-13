# Chapter 7 — Failure Detectors and Leader Election

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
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

- [x] TikZ: heartbeat/timeouts with false suspicion and timeout increase
- [x] TikZ: leader election example runs (4 examples)
- [x] TikZ: topologies with channel types for EX2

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

- [x] `L07` p1 — Dependable Distributed Systems
- [x] `L07` p2-3 — Recap on Timing Assumptions
- [x] `L07` p4 — Failure Detector Abstraction
- [x] `L07` p5-7 — Failure Detectors Classification
- [x] `L07` p8-10 — Perfect Failure detectors (P)
- [x] `L07` p11 — Correctness
- [x] `L07` p12-13 — Eventually perfect failure
- [x] `L07` p14 — Basic constructions rules of an eventually
- [x] `L07` p15 — Eventually perfect failure
- [x] `L07` p16 — Correctness
- [x] `L07` p17 — References
- [x] `L07` p18 — Dependable Distributed Systems
- [x] `L07` p19-20 — Recap on Timing Assumptions
- [x] `L07` p21 — An alternative
- [x] `L07` p22 — Leader Election Specification
- [x] `L07` p23 — Leader Election Implementation
- [x] `L07` p24-27 — Example
- [x] `L07` p28 — Correctness
- [x] `L07` p29 — Eventual leader election ()
- [x] `L07` p30 — Observation on 
- [x] `L07` p31 — Eventual leader election ()
- [x] `L07` p32 —  Implementation
- [x] `L07` p33-34 — Example
- [x] `L07` p35 — Eventual leader election ()
- [x] `L07` p36-37 —  With crash-recovery, fair lossy links and timeouts
- [x] `L07` p38 — Example
- [x] `L07` p39 — candidates1={<1, 2>, <1, 3>, <2, 1>}
- [x] `L07` p40 — References
- [x] `EX2` (Lecture 10 - Exercise sheet 2) — every exercise assigned to this chapter above (pages 1-2)
- [x] `EX3` (Lecture 17 - Exercise sheet 3) — every exercise assigned to this chapter above (pages 1)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline followed: sec 1 FD abstraction + classes table (Chandra-Toueg flagged Beyond); 2 P (Alg 2.5, proof, timing delta/sigma made explicit); 3 diamond-P (Alg 2.7, proof via finitely-many-suspicions lemma, delay-jump trace); 4 LE (Alg 2.6, 4 runs, proofs); 5 Omega (Alg 2.8, runs, model answer for Exam B Ex1); 6 crash-recovery Omega (Alg 2.9, epochs/candidates, slide 38-39 examples); 7 EX2 Ex1 channels A/B + line oracle (EX2 Ex2, EX3 Ex2).
- Slide/book inconsistencies: (i) slide 38 example draws initial Trust(p1) while Alg 2.9 Recovery says leader := maxrank(Pi) (with highest id = p3 that would be Trust(p3)); initial value is arbitrary, overwritten at first timeout; noted in text. (ii) LE2 read globally can fail for Alg 2.6 (different crash-detection order at different processes); proof is per-process; flagged as Beyond the course remark. (iii) EX2 Ex2 solution has typos (get_lright) and relies on ids increasing left to right; restated cleanly. (iv) EX2 Ex1 figure has unlabelled nodes: named p1..p4 (TL,TR,BL,BR); in System 2 the only node with all-A channels is bottom-left (p3).
- Extras: Chandra-Toueg table; proof of EPFD2; Omega vs LE comparison; impossibility proof for channels B by indistinguishable runs; PFD on a line algorithm (EX3 Ex2) written from scratch.
- Omitted deliberately: reference slides (textbook chapter/URL list). Bibliography: chandra1996unreliable (already present), chandra1996weakest (added).
- Chapter is long (about 26 pages incl. end matter) due to many exam-style items; cross refs to ch02/03/09/10/08 are chapter-level only.

### Review 2026-11-13
Independent re-read of L07 (module/algorithm images 9-10, 13-15, 22-27, 29-39), EX2 Ex1-2, EX3 Ex2. Modules P, diamond-P, LE, Omega and Algorithms 2.5-2.9 match the course; the four LE runs and the crash-recovery runs match the slides. Lint 0/0; private build clean.
- ERROR (fixed) Example `epfd-trace`, last sentence: "p2 crashes at 12 -> reply to request of 10 never comes, suspected at 14" was wrong (reply due at 11 arrives; correct: suspected at 18). Rewritten.
- ERROR (fixed) Rendering bug: `\ev{\Omega}` / `\evn{\Omega}` printed `< , Trust | p >` (math-italic Omega U+1D6FA missing in Libertinus italic/upright text fonts) in module, Alg 2.8/2.9 and captions. Replaced with `\text{Ω}` in this chapter. SHARED-STYLE ISSUE: `\ev`/`\evn` use `\mathit{#1}`; any other chapter that passes `\Omega` (or other Greek capitals) as module name has the same silent glyph loss; check `Missing character` in the full build log.
- WARN (fixed) T/F 2 "unbounded number of times" ambiguous; now "infinitely many times in the same run".
- WARN (fixed) Complexity paragraph "2*Delta+delta-ish" replaced by the derived bound t_q+delta+2*Delta; example numbers updated (110 ms).
- NIT (fixed) crash-recovery figure: candidate note was drawn before the recovery event; moved after it.
- Verified independently (no change): PFD/EPFD proofs; EPFD trace and exercise trace (suspect at 4, restore at 8, delay 4); LE traces (le-trace exercise: p1 p4,p3,p2; p2 p4,p2); crash-recovery exercise; classify exercise (S/eventual-S/W, not P/Q); EX2 Ex1 verdicts (yes/no/no) and the indistinguishability argument; EX2 Ex2 and EX3 Ex2 solutions (ids assumed increasing along the line, stated). EX2 Ex1 figure: System 2 solid = TL-BL, BL-BR, BL-TR (only bottom-left has all-A channels), matches p3.
- Bib `chandra1996weakest` (Chandra, Hadzilacos, Toueg, JACM 43(4), 685-722, 1996) is correct.
- Remaining remarks: (a) LE2 global-reading remark is the writer's own analysis (sound: Beyond-the-course flag is right). (b) Model answer item (iii) 'stubborn-link layer' sentence is loose but harmless. (c) crash-recovery correctness is only a sketch (as on the slides).
