# Chapter 4 — Physical Time and Clock Synchronisation

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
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

- [x] TikZ: sequence diagram of Cristian's algorithm with t0, t1, T_server
- [x] TikZ: Berkeley round
- [x] TikZ: NTP strata tree and the 4 timestamps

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

- [x] `L04` p1 — Dependable Distributed Systems
- [x] `L04` p2 — Introduction
- [x] `L04` p3-4 — Why Time is so Important?
- [x] `L04` p5 — Why using time in a DS is difficult?
- [x] `L04` p6 — System Model
- [x] `L04` p7 — Computation Model
- [x] `L04` p8 — History of Computations
- [x] `L04` p9-11 — Time in Distributed Systems (1/3)
- [x] `L04` p12-13 — Physical Computer Clocks
- [x] `L04` p14 — Parameters affecting the Clock Synchronization
- [x] `L04` p15 — Universal Time Coordinated (UTC)
- [x] `L04` p16-17 — Internal/External Synchronization
- [x] `L04` p18 — Physical Clock Synchronization
- [x] `L04` p19-20 — Correct Clock (1/2)
- [x] `L04` p21 — Synchronization
- [x] `L04` p22 — Synchronization by mean of a Time Server
- [x] `L04` p23-24 — Christian’s Algorithm
- [x] `L04` p25 — Accuracy
- [x] `L04` p26 — Christian’s algorithm example
- [x] `L04` p27 — In the previous scenario
- [x] `L04` p28 — Discussion
- [x] `L04` p29 — Berkeley’s Algorithm
- [x] `L04` p30 — Measuring the difference between
- [x] `L04` p31 — Synchronization Algorithm
- [x] `L04` p32-33 — Example
- [x] `L04` p34 — Berkeley’s algorithm: accuracy
- [x] `L04` p35 — Berkeley Algorithm
- [x] `L04` p36 — Network Time Protocol (NTP)
- [x] `L04` p37 — Network Time Protocol
- [x] `L04` p38 — NTP – Server Synchronization
- [x] `L04` p39 — NTP Synchronization Modes
- [x] `L04` p40 — Time in Asynchronous Systems
- [x] `EX1` (Lecture 8 - Exercise sheet 1) — every exercise assigned to this chapter above (pages 1)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan: sec 1 why time/model/histories; sec 2 clocks (skew, drift, UTC, int/ext theorem, correct clock, D/2rho, monotonicity); sec 3 Cristian (derived accuracy); sec 4 Berkeley; sec 5 NTP (+ four-timestamp remark flagged Beyond the course); sec 6 asynchronous impossibility.
- SLIDE ERROR (L04 p30-33): Berkeley defines Delta=(t1+t3)/2-t2 (master minus slave) but the example computes slave minus master (3:05-2:55 is written as -10). Book uses Delta=t2-(t1+t3)/2 so that Adj=avg-Delta is correct; noted in a remark.
- Slide p25 "Case 1/Case 2" sign conventions are muddled; replaced by an explicit derivation epsilon=RTT/2-d_rep.
- EX1 Ex1: min delay unknown, so min=0 assumed: D_ext=2 ms, D_int=3 ms (sharp) / 4 ms (general 2D). Intended answer may be 2 and 4; both given.
- NTP formulas (theta, delta, eight-sample filter) are NOT on the slides: flagged Beyond the course. Slide p5/p9-11 purely motivational; p36 'security' reflected only generally.

### Review 2026-11-13
Sources re-read (L04 p1-40 text, p24-35 images; EX1 p1). Recomputed all numerics (Cristian x3, Berkeley x2, resync intervals, skew, NTP example/exercise, ms conversions): all correct. Lint 0/0; private build clean (only cross-chapter refs undefined in single-chapter build).
- WARN (fixed) EX1 Ex1 solution: gave "D_int = 3 ms (at most 4)". Course-expected answer is D_ext = 2 ms (RTT<=2*max latency, min unknown -> 0: errors 1 and 2 ms) and D_int = 2*D_ext = 4 ms by the theorem; 3 ms is a sharper individual-bound value. Rewritten: primary 2/4, sharper 3 noted. Also added remark: if the latencies are read as per-direction upper bounds, exe:ch04-proof(a) gives (max-min)/2 = 0.5 and 1 ms, i.e. D_ext = 1 ms, D_int <= 1.5 ms. No official solution exists in the sources; the assumption on min must be stated in an exam answer.
- Berkeley sign convention: verified on slide images p30-33. Slide formula Delta=(t1+t3)/2-t2 (master minus slave) contradicts its own example (values -10,-5,+20 are slave minus master) and Adj=avg-Delta only works with slave minus master. Book's convention and remark are correct.
- OK: Cristian accuracy derivation, slide example (165/190, +-5, +-15), monotonicity/slewing, hide-interrupt example, NTP flagged Beyond the course (formulas verified).
- NIT: slide p20 says 31/1/1999 (Y2K), book corrected to 31/12/1999 silently; fine.
- Status set to reviewed.
