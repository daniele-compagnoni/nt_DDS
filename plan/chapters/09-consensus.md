# Chapter 9 — Consensus and the FLP Impossibility

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch09_consensus.tex`
- **Part 3:** Agreement among Crash-Prone Processes
- **Prerequisites (read their text first):** ch07, ch08
- **Target size:** ~14 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 31 lecture slides/pages. Fewer than 8 is almost certainly incomplete; more than 22 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L11` pages/slides **1-20** — consensus, flooding consensus, uniform consensus *(file: `material/DDS-Lecture11-2025-2026.pdf`)*
- `L12` pages/slides **1-2** — impossibility result *(file: `material/DDS-Lecture12-2025-2026.pdf`)*
- `B03` pages/slides **15-23** — consensus in synchronous/asynchronous systems, FLP, circumventing FLP *(file: `material/DDS-3-Consensus.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify (regular and uniform) consensus: validity, agreement/uniform agreement, integrity, termination
- Run and prove flooding consensus (decide(3), decide(5) examples) and the uniform variant (N rounds)
- State and explain the FLP impossibility and the ways to circumvent it (FD, timeouts, randomisation)
- Relate consensus to atomic broadcast (ch11)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **The consensus problem** — motivation example, definition, specification, regular vs uniform
2. **Consensus in synchronous systems** — flooding consensus: algorithm, executions (decide(3)), correctness (agreement via a crash-free round), performance (f+1 rounds)
3. **Uniform consensus** — spec, why flooding is not uniform, uniform flooding with N rounds, executions (decide(5)), correctness and performance
4. **FLP impossibility** — statement, intuition (bivalent configurations), proof idea; what 'circumvent' means: failure detectors (<>P/Omega), timeouts, randomisation; so far recap
5. **Consensus in blockchains (preview)** — why Nakamoto consensus is different (ch21)
6. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module boxes: consensus, uniform consensus
- algorithm listings: flooding consensus, hierarchical/uniform variants as on slides
- proofs of termination/validity/agreement
- tables: round complexity f+1 vs N

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: flooding rounds with crash (decide(3))
- [ ] TikZ: valency diagram for FLP intuition
- [ ] redraw executions L11 9-11, 13, 17-18

## Beyond the slides (the notes must be more complete than the lectures)

- Full intuition for FLP: bivalent initial configuration; critical step; no process can distinguish
- Lower bound f+1 rounds (statement)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Specification of consensus/uniform consensus, trace flooding consensus, discuss FLP.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Trace flooding consensus with given crash pattern
- Show an execution where flooding is not uniform
- Why does FLP not contradict flooding consensus?
- Spec questions on which property a variation violates

## Cross-references

Forward/backward links to: ch10, ch11, ch17, ch21

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L11` p1 — Dependable Distributed Systems
- [ ] `L11` p2 — Consensus Problem
- [ ] `L11` p3 — Consensus Example
- [ ] `L11` p4 — Consensus Definition
- [ ] `L11` p5 — Consensus Specification
- [ ] `L11` p6 — FLP Impossibility Result
- [ ] `L11` p7-8 — A Consensus Implementation in Synchronous
- [ ] `L11` p9-11 — Decide(3)
- [ ] `L11` p12 — Correctness and Performance
- [ ] `L11` p13 — Decide(5)
- [ ] `L11` p14 — Uniform Consensus Specification
- [ ] `L11` p15 — Uniform Consensus and Flooding
- [ ] `L11` p16 — Uniform Consensus Implementation in
- [ ] `L11` p17-18 — Decide(5)
- [ ] `L11` p19 — Correctness and Performance
- [ ] `L11` p20 — References
- [ ] `L12` p1 — Dependable Distributed Systems
- [ ] `L12` p2 — Impossibility Result
- [ ] `B03` s15 — A step back: no failures, synchronous communications
- [ ] `B03` s16 — Crash failures, synchronous communications
- [ ] `B03` s17 — Intuition
- [ ] `B03` s18 — A general consensus algorithm
- [ ] `B03` s19 — Consensus in Asynchronous systems: Fischer, Lynch, and Paterson (aka FLP) imposs
- [ ] `B03` s20 — FLP Main Result
- [ ] `B03` s21 — Circumvent FLP
- [ ] `B03` s22 — Circumvent FLP: Timeouts
- [ ] `B03` s23 — So far …

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
