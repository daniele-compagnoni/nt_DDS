# Chapter 9 — Consensus and the FLP Impossibility

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch09_consensus.tex`
- **Part 3:** Agreement among Crash-Prone Processes
- **Prerequisites (read their text first):** ch07, ch08
- **Target size:** ~14 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 31 lecture slides/pages. Fewer than 8 is almost certainly incomplete; more than 22 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L11` pages/slides **1-20** — consensus, flooding consensus, uniform consensus *(file: `material/DDS-Lecture11-2025-2026.pdf`)*
- `L12` pages/slides **1-2** — impossibility result *(file: `material/DDS-Lecture12-2025-2026.pdf`)*
- `B03` pages/slides **15-23** — consensus in synchronous/asynchronous systems, FLP, circumventing FLP *(file: `material/3. Consensus.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: flooding rounds with crash (decide(3))
- [x] TikZ: valency diagram for FLP intuition
- [x] redraw executions L11 9-11, 13, 17-18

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

- [x] `L11` p1 — Dependable Distributed Systems
- [x] `L11` p2 — Consensus Problem
- [x] `L11` p3 — Consensus Example
- [x] `L11` p4 — Consensus Definition
- [x] `L11` p5 — Consensus Specification
- [x] `L11` p6 — FLP Impossibility Result
- [x] `L11` p7-8 — A Consensus Implementation in Synchronous
- [x] `L11` p9-11 — Decide(3)
- [x] `L11` p12 — Correctness and Performance
- [x] `L11` p13 — Decide(5)
- [x] `L11` p14 — Uniform Consensus Specification
- [x] `L11` p15 — Uniform Consensus and Flooding
- [x] `L11` p16 — Uniform Consensus Implementation in
- [x] `L11` p17-18 — Decide(5)
- [x] `L11` p19 — Correctness and Performance
- [x] `L11` p20 — References
- [x] `L12` p1 — Dependable Distributed Systems
- [x] `L12` p2 — Impossibility Result
- [x] `B03` s15 — A step back: no failures, synchronous communications
- [x] `B03` s16 — Crash failures, synchronous communications
- [x] `B03` s17 — Intuition
- [x] `B03` s18 — A general consensus algorithm
- [x] `B03` s19 — Consensus in Asynchronous systems: Fischer, Lynch, and Paterson (aka FLP) imposs
- [x] `B03` s20 — FLP Main Result
- [x] `B03` s21 — Circumvent FLP
- [x] `B03` s22 — Circumvent FLP: Timeouts
- [x] `B03` s23 — So far …

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: 1 problem+C1-C4 modules (consensus, uniform) ; 2 flooding (Alg 5.1, 3 examples, proof via Lemma "sets shrink" + 2-step agreement, f+1/N complexity) ; 3 uniform flooding (Alg 5.3, trace, crash-free-round proof, comparison table) ; 4 FLP (statement, indistinguishability, bivalence sketch, circumvention table, consensus vs TO broadcast) ; 5 blockchain preview.
- Slide errors/ambiguities: B03 s17 says "p2 crashes after it sent its value to p1 but before sending to p2 and p3": the crashing process is the one proposing 0 (p4); redrawn accordingly. L11 slide 12 says worst case N^3 messages, best 2N^2 (kept). Slides L11 p9-11 only show the failure-free/crash variants of decide(3); the crash-while-broadcasting variant is decide(5) (p13), used for non-uniformity.
- Property names C1-C4 follow the textbook (slides do not number them). Hierarchical consensus (textbook 5.2) is not on the slides: omitted deliberately. Slide L11 p6/L12 p2 FLP and B03 s19-23 merged into section 4; B03 s24+ (Byzantine) belongs to ch15/ch17.
- Extras added: agreement proof of flooding (Steps 1-2, relies on synchrony of rounds), lemma on shrinking sender sets, termination in f'+1 rounds, uniform with f+1 rounds, FLP bivalence sketch, equivalence with TO broadcast (flagged), bibliography: chandra1996unreliable, dwork1988partial, benor1983another, lamport2001paxos appended.
- Doubt: the agreement proof of flooding with relay handles the faulty-decider case informally (synchrony of delivery inside a round).
- Notation: Diamond-P typeset with \mdlgwhtdiamond (\Diamond/\lozenge are not defined in this style): note to user.


### Review 2026-11-13
Sources re-read (L11 5-20 page images, L12 3-37, B03 15-23); linter 0/0; private build clean (only cross-chapter refs undefined in a one-chapter build); figure check OK. All four bib entries verified (Chandra-Toueg JACM 43(2) 225-267 1996; DLS JACM 35(2) 288-323 1988; Ben-Or PODC 1983 pp 27-30; Lamport Paxos Made Simple SIGACT News 32(4) 51-58 2001): kept. Specs C1-C4/C4', Alg 5.1/5.3, traces (decide(5), uniform trace, exercises 1,2,5,7), counts and T/F answers recomputed: correct.
- FIXED (WARN): overfull hbox 16pt in Fig. interface (example row); moved the example left.
- FIXED (NIT): Example decide3-crash now also mentions the slide-11 variant (p2 reaches only p1; p3 adopts via DECIDED) with pointer to Ex. trace.
- WARN (not changed): agreement proof Step 2 is informal about faulty deciders (as the writer noted); FLP Step 2 is only a sketch (flagged as such). Acceptable for exam scope.
- WARN: length ~22 pp vs 14 target (upper limit); no clear padding found, nothing trimmed (end matter is large: 9 T/F, 12 RQ, 7 exercises).

## Material update 26/11/2026 (new PDFs; earlier slide numbers in this file refer to the old decks)

- [x] source range renumbered only
