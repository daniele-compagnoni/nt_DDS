# Chapter 4 — Physical Time and Clock Synchronisation

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch04_physical_time_and_clock_synchronisation.tex`
- **Part 2:** Time, Order and Coordination
- **Prerequisites (read their text first):** ch02
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 40 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L04` pages/slides **1-40** — whole lecture *(file: `material/DDS-Lecture4-2025-2026.pdf`)*
- `EX1` pages/slides **1** — Ex1: internal/external synchronisation and Cristian accuracy with two channels *(file: `material/DDS-Lecture8-Exercises1.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain why time matters in a DS and why using it is hard
- Model physical clocks: drift rate, skew, offset, resolution; define a correct clock
- Distinguish internal from external synchronisation and UTC
- Run and analyse Cristian's algorithm (accuracy bound), Berkeley's algorithm, NTP at the level of the slides
- State what is possible in asynchronous systems

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Why time is important (and hard)** — uses of time; events and histories of computations; time in DS (1/3-3/3)
2. **Physical clocks** — computer clocks, drift, parameters affecting synchronisation, UTC
3. **Synchronisation goals** — internal vs external synchronisation; correct clock (monotonicity, bounded drift)
4. **Cristian's algorithm** — time server, message exchange, estimate of one-way delay, accuracy = +/- (RTT/2 - min), worked example, discussion
5. **Berkeley's algorithm** — measuring differences, averaging with fault-tolerant exclusion of outliers, example, accuracy
6. **Network Time Protocol** — hierarchy of servers (strata), synchronisation modes (multicast, procedure call, symmetric), offset/delay computation (eight-sample filter if on slides)
7. **Time in asynchronous systems** — impossibility of precise sync -> motivation for logical clocks (ch05)
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- Formulas: C(t), drift bound (1-rho)(t-t') <= C(t)-C(t') <= (1+rho)(t-t'), skew, Cristian estimate and accuracy, NTP offset theta = ((t2-t1)+(t3-t4))/2 and delay delta (verify against slides!)
- Worked numeric examples for each algorithm (use the numbers of the slides, then new numbers)
- Table: Cristian vs Berkeley vs NTP (architecture, failure assumptions, accuracy)

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: sequence diagram of Cristian's algorithm with t0, t1, T_server
- [ ] TikZ: Berkeley round
- [ ] TikZ: NTP strata tree and the 4 timestamps

## Beyond the slides (the notes must be more complete than the lectures)

- Derive the accuracy bound of Cristian's algorithm explicitly
- Explain monotonicity: why the clock must be slewed not stepped backwards
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Numeric exercise (compute adjusted clock and accuracy) is plausible; definition questions on internal/external sync.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- EX1 Ex1 (Dext and Dint with channel latencies 1 ms and 2 ms)
- Cristian numeric example x2
- Berkeley numeric example with a faulty clock
- Compare internal vs external sync given a scenario
- Compute the maximum skew after tau seconds given rho

## Cross-references

Forward/backward links to: ch05

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L04` p1 — Dependable Distributed Systems
- [ ] `L04` p2 — Introduction
- [ ] `L04` p3-4 — Why Time is so Important?
- [ ] `L04` p5 — Why using time in a DS is difficult?
- [ ] `L04` p6 — System Model
- [ ] `L04` p7 — Computation Model
- [ ] `L04` p8 — History of Computations
- [ ] `L04` p9-11 — Time in Distributed Systems (1/3)
- [ ] `L04` p12-13 — Physical Computer Clocks
- [ ] `L04` p14 — Parameters affecting the Clock Synchronization
- [ ] `L04` p15 — Universal Time Coordinated (UTC)
- [ ] `L04` p16-17 — Internal/External Synchronization
- [ ] `L04` p18 — Physical Clock Synchronization
- [ ] `L04` p19-20 — Correct Clock (1/2)
- [ ] `L04` p21 — Synchronization
- [ ] `L04` p22 — Synchronization by mean of a Time Server
- [ ] `L04` p23-24 — Christian’s Algorithm
- [ ] `L04` p25 — Accuracy
- [ ] `L04` p26 — Christian’s algorithm example
- [ ] `L04` p27 — In the previous scenario
- [ ] `L04` p28 — Discussion
- [ ] `L04` p29 — Berkeley’s Algorithm
- [ ] `L04` p30 — Measuring the difference between
- [ ] `L04` p31 — Synchronization Algorithm
- [ ] `L04` p32-33 — Example
- [ ] `L04` p34 — Berkeley’s algorithm: accuracy
- [ ] `L04` p35 — Berkeley Algorithm
- [ ] `L04` p36 — Network Time Protocol (NTP)
- [ ] `L04` p37 — Network Time Protocol
- [ ] `L04` p38 — NTP – Server Synchronization
- [ ] `L04` p39 — NTP Synchronization Modes
- [ ] `L04` p40 — Time in Asynchronous Systems
- [ ] `EX1` (Lecture 8 - Exercise sheet 1) — every exercise assigned to this chapter above (pages 1)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
