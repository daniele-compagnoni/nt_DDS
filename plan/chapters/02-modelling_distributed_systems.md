# Chapter 2 — Abstractions and System Models

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch02_modelling_distributed_systems.tex`
- **Part 1:** Foundations of Dependable Distributed Systems
- **Prerequisites (read their text first):** ch01
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 42 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L02` pages/slides **1-34** — abstractions, composition model, processes, safety/liveness, failure and timing models *(file: `material/DDS-Lecture2&3-2025-2026.pdf`)*
- `B03` pages/slides **7-14** — distributed: graph model, concurrency, lack of global clock, failures, message passing *(file: `material/DDS-3-Consensus.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain why abstractions (specification vs implementation) are the road to building DS
- Use the composition model: modules, events (request/indication), handlers, layering
- Write a module specification (interface + properties) and an event-driven algorithm in the course notation
- Distinguish safety from liveness and classify a given property
- Define crash-stop, crash-recovery, omission and Byzantine failures and the notion of correct process
- Define synchronous, asynchronous and partially synchronous systems and what can be built in each

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Why abstractions** — system deployment, layers, the road to build a DS
2. **The composition model** — components, events, handlers, programming interface, worked examples (job handler, layering)
3. **Modelling processes and algorithms** — processes, interactions, distributed algorithm definition, steps and executions
4. **Safety and liveness** — definitions, 'something bad never happens' vs 'something good eventually happens', Alpern-Schneider decomposition (beyond slides, brief), how to classify, proof obligations
5. **Failure models** — crash (crash-stop vs crash-recovery with stable storage and the 'unstable'/'eventually up'/'eventually down' classification if on slides), omission, Byzantine (forward ref ch15), dependability implications
6. **Timing assumptions** — synchronous, asynchronous, partially (eventually) synchronous; what each gives (timeouts, bounds); what we expect from partial synchrony; summary table
7. **Graph/message-passing view of a network** — global clock absence, concurrency, message passing (from B03 7-14)
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- definition boxes: process, correct process, safety, liveness, crash-stop, crash-recovery, synchronous, asynchronous, partially synchronous
- The notation guide for pseudocode (also summarised in the Notation chapter of front matter)
- summary table: model vs assumptions vs what can/cannot be solved
- worked example: classify 6 properties as safety/liveness with justification

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: layered composition (application / broadcast / links)
- [ ] TikZ: event flow between two modules (request down, indication up)
- [ ] TikZ: failure-model hierarchy (crash < omission < Byzantine)
- [ ] TikZ: timing models timeline (bounds Delta, GST)

## Beyond the slides (the notes must be more complete than the lectures)

- Show the proof technique for safety (invariant, by contradiction on finite prefix) vs liveness (fairness, progress)
- Explain why 'correct' is a property of an execution, not of a process in general
- Clarify the pitfall: eventually synchronous != synchronous, GST unknown
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

T/F questions on safety vs liveness and on which assumptions an algorithm needs; 'discuss the system model' is explicitly asked in exam B Ex1.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Classify properties safety/liveness
- Which timing model is needed for ... ?
- Write a module specification for a given primitive
- Trace an event-driven algorithm on a given execution

## Cross-references

Forward/backward links to: ch03, ch07, ch08, ch15

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L02` p1 — Dependable Distributed Systems
- [ ] `L02` p2 — Recap
- [ ] `L02` p3 — System deployment
- [ ] `L02` p4 — More about this
- [ ] `L02` p5 — Why abstractions are so
- [ ] `L02` p6 — The road to build a distributed
- [ ] `L02` p7 — Composition Model
- [ ] `L02` p8-9 — Composition Model and its code
- [ ] `L02` p10 — Programming Interface
- [ ] `L02` p11 — Example - Job handler
- [ ] `L02` p12-13 — Example – Job handler
- [ ] `L02` p14-15 — Example - Layering
- [ ] `L02` p16 — Modelling Distributed
- [ ] `L02` p17 — Processes
- [ ] `L02` p18 — Processes’ interactions and
- [ ] `L02` p19 — Distributed Algorithms
- [ ] `L02` p20 — Safety and Liveness
- [ ] `L02` p21 — Failure Models
- [ ] `L02` p22 — Crash Fault
- [ ] `L02` p23 — Dependability and crash fault
- [ ] `L02` p24 — Crash-stop vs crash-recovery
- [ ] `L02` p25-26 — Crash-recovery fault
- [ ] `L02` p27 — Timing Assumptions
- [ ] `L02` p28 — Synchronous System
- [ ] `L02` p29 — Services provided in Synchronous
- [ ] `L02` p30 — Asynchronous Systems
- [ ] `L02` p31 — Partial (eventual) synchrony
- [ ] `L02` p32 — What do we expect from partial
- [ ] `L02` p33 — Summary on Timing Assumptions
- [ ] `L02` p34 — References
- [ ] `B03` s7 — Distributed
- [ ] `B03` s8 — Some relevant questions
- [ ] `B03` s9 — A simple model: graph
- [ ] `B03` s10 — Concurrency and lack of a global clock
- [ ] `B03` s11 — Failures
- [ ] `B03` s12 — It’s time to remove the simplistic assumption! Let’s talk about consensus
- [ ] `B03` s13 — Message passing
- [ ] `B03` s14 — In its essence

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
