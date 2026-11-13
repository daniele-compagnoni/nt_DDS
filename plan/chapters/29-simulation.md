# Chapter 29 — System Simulation and Discrete-Event Simulation Tools

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch29_simulation.tex`
- **Part 8:** Quantitative Evaluation of Dependability and Performance
- **Prerequisites (read their text first):** ch28
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 41 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `Q23B` pages/slides **1-41** — simulation intro, DES components, next-event time advance, M/M/1 simulation example, SimPy, OMNeT++, dependability study example *(file: `material/DDS-Lecture23-BUILDING_A_PERFORMANCE_MODEL-2.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain when analytical models are not enough and what a simulation model is
- Describe discrete-event simulation: state, event list, clock, event routines, next-event time advance
- Trace a single-server queue simulation by hand
- Write basic SimPy processes/resources/queues; describe OMNeT++ structure (modules, parameters, ned, simulations) and other simulators
- Describe the dependability study example

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **When analytics fail** — simulation introduction, simulation model
2. **Discrete-event simulation** — components and organisation, next-event time advance
3. **Worked example: single-server queue** — 10 slides of hand simulation: reproduce with a clean table
4. **Software** — SimPy (processes, interaction, resources, queues), OMNeT++ (building a simulation, parameters, simple modules, starting a simulation, plugins), other simulators
5. **A dependability study** — Example 1 (3 slides)
6. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- event-list trace table for M/M/1
- SimPy listings (listings package, language=Python)
- comparison: SimPy vs OMNeT++

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: DES flow (initialisation, timing routine, event routines)
- [x] TikZ: trace timeline
- [x] extract: OMNeT++ GUI screenshots only if informative

## Beyond the slides (the notes must be more complete than the lectures)

- Confidence intervals and warm-up period (short, flagged)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Trace a DES by hand; explain components.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Hand-simulate 6 arrivals with given interarrival/service times
- Write a SimPy process for a server with queue
- Explain next-event time advance vs fixed increment

## Cross-references

Forward/backward links to: ch28, ch30

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `Q23B` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [x] `Q23B` s2 — Recall: Very Basics for Dependability Evaluation
- [x] `Q23B` s3 — When analytical models are not enough?
- [x] `Q23B` s4 — System Simulation Intro
- [x] `Q23B` s5 — Simulation Model
- [x] `Q23B` s6-7 — Discrete-Event Simulation
- [x] `Q23B` s8-9 — Components and Organization of a Discrete-Event Simulation Model
- [x] `Q23B` s10 — How Simulation Evolves: next-event time progression
- [x] `Q23B` s11-20 — Example: Simulation of a Single-server Queueing System
- [x] `Q23B` s21 — Discrete Event Simulation Softwares
- [x] `Q23B` s22-23 — SimPy
- [x] `Q23B` s24 — Simply Simple Example
- [x] `Q23B` s25 — Simply Process Interaction
- [x] `Q23B` s26 — SimPy Resources
- [x] `Q23B` s27 — SimPy Queues Example
- [x] `Q23B` s28-30 — OMNeT++
- [x] `Q23B` s31 — OMNeT++ : Building a Simulation
- [x] `Q23B` s32 — OMNeT++: Parameters
- [x] `Q23B` s33 — Simple Modules
- [x] `Q23B` s34 — Starting an OMNeT++ Simulations
- [x] `Q23B` s35 — Plugins
- [x] `Q23B` s36 — Many other simulators
- [x] `Q23B` s37-40 — Dependability Study Example
- [x] `Q23B` s41 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: 1 why simulate (measures figure, classification) / 2 DES (clock, time advance, components, main-loop algorithm) / 3 single-server queue (event routines algorithm, 13-event trace table, Q(t)/B(t) plots, checks) / 4 SimPy (4 verified listings + JSQ), OMNeT++, comparison table / 5 dependability study / end matter (15 review, 10 T/F, 7 exercises).
- All SimPy listings were executed with SimPy 4.1.2; trace re-computed in Python: d(6)=0.95, q(6)=9.9/8.6=1.151, u(6)=7.7/8.6=0.895 (matches slide 20 counters at t=2.4).
- Slide errors: slide 15 timeline labels contain t=2.8 and t=3.0 which are inconsistent with the data (departures 3.1 and 3.3); slide 15 labels 'S4 S4' (should be S1..S5); slide 1 says Lecture 25 (file is Lecture 23). Slide 14 lists only S1..S6 (S6 never used before stopping).
- Extras: confidence intervals/warm-up remark (Beyond), OMNeT++ NED mini-example (Beyond, illustrative, standard tutorial style), next-event vs fixed-increment cost example, two-server design exercise, counters exercise.
- Omitted: URL lists (slides 21, 34, 41), the Wikipedia list of simulators, Google Drive example link.
- Doubt: OMNeT++ slides give no code; the NED snippet is from general knowledge and should be checked by a reviewer. Chapter is ~23 pages incl. front matter overhead (target 16 +-25%): slightly long because of listings.

### Review 2026-11-13 (independent reviewer)
- Verified: 13-event trace re-simulated in Python (all 13 rows, every counter match; d(6)=0.95, q(6)=9.9/8.6=1.151, u(6)=7.7/8.6=0.895); exercise 1 trace (6 arrivals) re-simulated, all rows and d=0.333, q=0.465, u=0.767 correct; all 6 SimPy listings run with SimPy 4.1.2 and print exactly the documented output (parking 0/5/7/12/14; BCS trace; mm1 listing clock 8.6, delays, d(6)=0.95; N=3 gives clock 3.1, d(3)=0.60); JSQ and ex. SimPy solution run (M/M/1 rho=0.8 gives d~5.1, u~0.79 vs theory 4 and 0.8: single noisy run, fine). Slide images for 11-20, 24-27 and text of 28-41 compared: faithful. NED snippet is valid NED syntax (simple/network, @unit, default, channel delay in connection).
- FIXED: Example ch29-cost claimed arrivals at 3.8 and 4.0 fall in the same 0.1 slice (they do not); rewritten with a correct example.
- Slide errors confirmed: slide 15 labels (t=2.8, t=3.0, 'S4 S4'); slide 1 'Lecture 25'.
- NIT (not fixed): TF 5 could mention that the identity holds with the partial waits of queued customers added; fine as is. Length ~23 pp. incl. end matter vs target 16: acceptable (listings).
- Lint 0/0; private build clean (only cross-chapter refs undefined in partial build; all labels exist globally).
- Status set to reviewed.
