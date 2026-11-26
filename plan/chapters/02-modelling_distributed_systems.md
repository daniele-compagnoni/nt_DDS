# Chapter 2 — Abstractions and System Models

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch02_modelling_distributed_systems.tex`
- **Part 1:** Foundations of Dependable Distributed Systems
- **Prerequisites (read their text first):** ch01
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 42 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L02` pages/slides **1-34** — abstractions, composition model, processes, safety/liveness, failure and timing models *(file: `material/DDS-Lecture2&3-2025-2026.pdf`)*
- `B03` pages/slides **8-14** — distributed: graph model, concurrency, lack of global clock, failures, message passing *(file: `material/3. Consensus.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: layered composition (application / broadcast / links)
- [x] TikZ: event flow between two modules (request down, indication up)
- [x] TikZ: failure-model hierarchy (crash < omission < Byzantine)
- [x] TikZ: timing models timeline (bounds Delta, GST)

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

- [x] `L02` p1 — Dependable Distributed Systems
- [x] `L02` p2 — Recap
- [x] `L02` p3 — System deployment
- [x] `L02` p4 — More about this
- [x] `L02` p5 — Why abstractions are so
- [x] `L02` p6 — The road to build a distributed
- [x] `L02` p7 — Composition Model
- [x] `L02` p8-9 — Composition Model and its code
- [x] `L02` p10 — Programming Interface
- [x] `L02` p11 — Example - Job handler
- [x] `L02` p12-13 — Example – Job handler
- [x] `L02` p14-15 — Example - Layering
- [x] `L02` p16 — Modelling Distributed
- [x] `L02` p17 — Processes
- [x] `L02` p18 — Processes’ interactions and
- [x] `L02` p19 — Distributed Algorithms
- [x] `L02` p20 — Safety and Liveness
- [x] `L02` p21 — Failure Models
- [x] `L02` p22 — Crash Fault
- [x] `L02` p23 — Dependability and crash fault
- [x] `L02` p24 — Crash-stop vs crash-recovery
- [x] `L02` p25-26 — Crash-recovery fault
- [x] `L02` p27 — Timing Assumptions
- [x] `L02` p28 — Synchronous System
- [x] `L02` p29 — Services provided in Synchronous
- [x] `L02` p30 — Asynchronous Systems
- [x] `L02` p31 — Partial (eventual) synchrony
- [x] `L02` p32 — What do we expect from partial
- [x] `L02` p33 — Summary on Timing Assumptions
- [x] `L02` p34 — References
- [x] `B03` s7 — Distributed
- [x] `B03` s8 — Some relevant questions
- [x] `B03` s9 — A simple model: graph
- [x] `B03` s10 — Concurrency and lack of a global clock
- [x] `B03` s11 — Failures
- [x] `B03` s12 — It’s time to remove the simplistic assumption! Let’s talk about consensus
- [x] `B03` s13 — Message passing
- [x] `B03` s14 — In its essence

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan followed the brief skeleton: sec 1 abstractions, 2 composition model (jh/th modules, Alg sync/async job handler, buffering TH with M=2 trace), 3 processes/messages/algorithms, 4 safety/liveness (finite-prefix test, proof techniques, 6-property classification), 5 failure models (crash-stop, crash-recovery, omission/Byzantine, resilience table), 6 timing models, 7 graph/message-passing view (B03 7-14, checklist of model questions).
- Slide notes: L02 failure-model slide nests Crash < Omission < Crash&Recovery < Eavesdropping < Arbitrary; followed as drawn. Partial synchrony: professors' reading ("long enough" synchrony, warning on slide 31) differs from textbook (forever after GST); used the professors' with a Beyond remark. Slides 11-15 name TH Alg 1.3 'Job-Transformation by Buffering'; reproduced. Job handler JH1 is a weak spec (flagged as pitfall).
- Correction to exemplar: FLL2 (finite duplication) is NOT safety (no finite prefix violates it); classified liveness-type and proved in exe:ch02-proofs.
- Extras: Alpern-Schneider (Beyond), always-up/eventually-up/eventually-down/unstable (Beyond), resilience table (forward refs), timeout numeric example.
- Omitted: B03 slide 7 image/URL credits; L02 p34 references.
- Labels others may reuse: ch:modelling_distributed_systems, def:process, def:messages, def:distalg, def:safety, def:liveness, def:crash-stop, def:crash-recovery, def:synchronous, def:asynchronous, def:partial-sync, def:event-handler, def:abstraction, mod:jh, mod:th, sec:ch02-safety-liveness, sec:ch02-failures, sec:ch02-timing, tab:ch02-resilience, tab:ch02-model-checklist.

### Review 2026-11-13
Re-read L02 1-34 (page images) and B03 7-14. Lint 0/0, private build clean, figures inspected.
- No ERROR found. Verified: Alg 1.3 (TH) matches slide 15, trace M=2 and exercise trace M=3 recomputed slot by slot (correct); safety/liveness/crash/crash-recovery/timing definitions match; resilience numbers (f_max, N min) correct; failure hierarchy follows slide 21 (Crash<Omission<Crash&Recovery<Eavesdropping<Arbitrary).
- FLL2 classification (liveness-type, not safety) CONFIRMED correct: FLL2 as in the course (hypothesis 'a correct p sends m finitely often') is violated only by an infinite execution, every finite prefix extends to a satisfying run. The exemplar's 'safety' is wrong; exe:ch02-proofs(c) is a valid proof.
- WARN (not fixed): Definition of partial synchrony and Fig. (a) draw 'asynchronous until t, synchronous after', while the pitfall (professors' warning) says the system does not 'start asynchronous and then become synchronous'; the Beyond remark reconciles them but a one-line cross-reference in the pitfall would help.
- WARN: exercise ticket-dispenser solution points to ch06 for a distributed implementation; check that ch06 actually contains a ticket/bakery-style counter, else soften.
- NIT: Table of failure models lists omission under 'links'; fine.

## Material update 26/11/2026 (new PDFs; earlier slide numbers in this file refer to the old decks)

- [x] source range renumbered only
