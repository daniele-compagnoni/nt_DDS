# Chapter 17 — Byzantine Consensus and the Generals Problem

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch17_byzantine_consensus.tex`
- **Part 5:** Byzantine Fault Tolerance
- **Prerequisites (read their text first):** ch09, ch15
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 39 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L21` pages/slides **1-23** — Byzantine consensus (weak/strong), generals problem, oral messages *(file: `material/DDS-Lecture21-2025-2026.pdf`)*
- `B03` pages/slides **24-42** — Byzantine consensus in the blockchain slides: simulation, oral messages and signatures, PBFT *(file: `material/3. Consensus.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

- Specify weak and strong Byzantine consensus (and the generals formulation: interactive consistency)
- Execute the oral-messages algorithm OM(m) and prove N >= 3m+1 is necessary and sufficient
- Explain how signed messages change the bound
- Outline PBFT (practical Byzantine fault tolerance): phases, view change at slide level, why it is practical
- Know why Byzantine consensus matters to permissioned blockchains

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Byzantine-tolerant consensus** — weak Byzantine consensus; strong Byzantine consensus; differences in validity
2. **The Byzantine generals problem** — story, constraints (IC1/IC2), intuitive algorithm (and why it fails), 3 generals impossibility, 4 generals solution
3. **Oral messages OM(m)** — recursive algorithm, majority function, executions m=1 (N=4), proof by induction, message complexity
4. **Signed messages** — SM(m), any number of traitors tolerated if connectivity, caveats
5. **PBFT** — pre-prepare/prepare/commit, quorum 2f+1, view change, 'a long story' slide; why it is used in permissioned ledgers
6. **Byzantine consensus vs blockchain consensus** — pointer to ch21-22
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module boxes: weak BC, strong BC, interactive consistency
- OM(1) and OM(2) tables
- proof of N>=3m+1 impossibility (reduction from 3 generals)
- PBFT phase diagram + threshold table

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: 3 generals impossibility scenarios
- [x] TikZ: OM(1) rounds N=4 (loyal commander; traitor commander)
- [x] TikZ: PBFT normal case

## Beyond the slides (the notes must be more complete than the lectures)

- Complexity of OM(m): O(n^(m+1)) messages and why unpractical
- Why partial synchrony is needed for PBFT liveness
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Run OM(1); justify the 3m+1 bound; compare weak/strong consensus.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Run OM(1) with traitorous lieutenant, N=4
- Run OM(1) with traitorous commander
- Prove 3 generals can't tolerate 1 traitor (oral)
- Which validity does strong consensus guarantee when inputs differ?

## Cross-references

Forward/backward links to: ch09, ch15, ch21, ch22

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L21` p1 — Dependable Distributed Systems
- [x] `L21` p2 — Byzantine Tolerant Consensus
- [x] `L21` p3 — Weak Byzantine Consensus
- [x] `L21` p4 — Strong Byzantine Consensus
- [x] `L21` p5 — The Byzantine Generals Problem
- [x] `L21` p6 — An Intuitive Algorithm
- [x] `L21` p7 — The Byzantine Generals Problem
- [x] `L21` p8 — An Intuitive Algorithm
- [x] `L21` p9-13 — The Byzantine Generals Problem
- [x] `L21` p14 — Byzantine reliable consensus
- [x] `L21` p15 — Implementing the ”Oral Message”
- [x] `L21` p16 — Byzantine reliable consensus
- [x] `L21` p17-20 — Implementing the ”Oral Message”
- [x] `L21` p21-22 — Byzantine reliable consensus
- [x] `L21` p23 — References
- [x] `B03` s24 — Byzantine Consensus: modelling arbitrary failures and attacks
- [x] `B03` s25 — hp:point-to-point
- [x] `B03` s26 — How many traitors are tolerable?
- [x] `B03` s27 — SIMULATION
- [x] `B03` s28 — “the problem is solvable if and only if more than two thirds of the generals are
- [x] `B03` s29-31 — Solution (by induction)
- [x] `B03` s32 — attack
- [x] `B03` s33 — UNPRACTICAL
- [x] `B03` s34-35 — Oral messages + signature
- [x] `B03` s36 — PBFT Practical (i.e. asynchronous) BFT … still scalability issues!
- [x] `B03` s37 — A long story
- [x] `B03` s38 — Intuition …. if we can limit consensus to a set of nodes with a bound of the num
- [x] `B03` s39 — So far …

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan: spec (wbc, bc, table) / generals (bgp module, IC1-IC2, IC->strong consensus derivation, 3-generals proof + simulation) / OM(m) (alg, OM(1) both cases, lemma+theorem by induction, OM(2) N=7 argument, cost table verified by script: 9, 156, 3609) / SM(m) (alg, 3-general example, proof) / PBFT (slide-level + outline flagged Beyond; Castro-Liskov appended to references.bib) / blockchain pointer.
- Slide issues: B03 s33 states O(n^m) messages but its own table shows n^(m+1); book gives Theta(N^(m+1)). L21 uses f for the traitor bound (OM(f)), L21 slide 14 N>=3f+1; B03 uses m. L21 slide 21 says 'message authentication codes' but slide 22 (SM) needs unforgeable, transferable signatures; book says signatures. B03 slides 29-32 (OM(m) animation), 37 (PBFT-family table) are mostly images: only summarised. B03 s40-58 belong to the blockchain chapters (not covered here).
- Extras: IC -> strong-consensus derivation (own, N-f>f counting rule), SM correctness proof, PBFT outline (Beyond the course), counts by script.
- Not verified against paper: exact statement N>=m+2 for SM(m); PBFT outline details from general knowledge.

### Review 2026-11-13
(Entry recorded by the coordinator from the reviewer's hand-back report; the reviewer's own log write did not persist. The chapter edits below were verified present in `ch17_byzantine_consensus.tex`.)
- Sources re-read independently: L21 and B03 slides 24-39. Specifications WBC, BC, IC1/IC2, A1-A4 match.
- Recomputed and correct: OM(m) message counts 9, 156, 3609 (and 144 for N=13, m=1); PBFT counts 24, 84, 180; lemma and theorem proofs, OM(1) and OM(2) traces, all T/F and exercise answers.
- ERROR fixed: the SM(m) theorem, comparison table, Beyond-the-course remark, summary and review answer stated `N>=m+2` as a condition and called it the textbook statement. Unsupported: the proof uses no bound on N relative to m; `N>=m+2` only makes IC1 non-vacuous. All five places rewritten.
- PBFT outline correctly flagged Beyond the course. Bib entries bracha1987asynchronous (Inf. Comput. 75(2):130-143, 1987) and castro1999practical (OSDI 1999) are correct.
- Open NITs: the "1--2" cell of the OM cost table (generals at m=0) is odd; the symmetric third scenario of the three-generals proof is named but not spelled out.

## Material update 26/11/2026 (new PDFs; earlier slide numbers in this file refer to the old decks)

- [x] B03 p40-42 deterministic finality and pointer to ch21
