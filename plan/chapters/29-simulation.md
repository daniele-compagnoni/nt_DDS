# Chapter 29 — System Simulation and Discrete-Event Simulation Tools

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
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

- [ ] TikZ: DES flow (initialisation, timing routine, event routines)
- [ ] TikZ: trace timeline
- [ ] extract: OMNeT++ GUI screenshots only if informative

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

- [ ] `Q23B` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [ ] `Q23B` s2 — Recall: Very Basics for Dependability Evaluation
- [ ] `Q23B` s3 — When analytical models are not enough?
- [ ] `Q23B` s4 — System Simulation Intro
- [ ] `Q23B` s5 — Simulation Model
- [ ] `Q23B` s6-7 — Discrete-Event Simulation
- [ ] `Q23B` s8-9 — Components and Organization of a Discrete-Event Simulation Model
- [ ] `Q23B` s10 — How Simulation Evolves: next-event time progression
- [ ] `Q23B` s11-20 — Example: Simulation of a Single-server Queueing System
- [ ] `Q23B` s21 — Discrete Event Simulation Softwares
- [ ] `Q23B` s22-23 — SimPy
- [ ] `Q23B` s24 — Simply Simple Example
- [ ] `Q23B` s25 — Simply Process Interaction
- [ ] `Q23B` s26 — SimPy Resources
- [ ] `Q23B` s27 — SimPy Queues Example
- [ ] `Q23B` s28-30 — OMNeT++
- [ ] `Q23B` s31 — OMNeT++ : Building a Simulation
- [ ] `Q23B` s32 — OMNeT++: Parameters
- [ ] `Q23B` s33 — Simple Modules
- [ ] `Q23B` s34 — Starting an OMNeT++ Simulations
- [ ] `Q23B` s35 — Plugins
- [ ] `Q23B` s36 — Many other simulators
- [ ] `Q23B` s37-40 — Dependability Study Example
- [ ] `Q23B` s41 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
