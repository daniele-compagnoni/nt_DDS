# Chapter 17 — Byzantine Consensus and the Generals Problem

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch17_byzantine_consensus.tex`
- **Part 5:** Byzantine Fault Tolerance
- **Prerequisites (read their text first):** ch09, ch15
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 39 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L21` pages/slides **1-23** — Byzantine consensus (weak/strong), generals problem, oral messages *(file: `material/DDS-Lecture21-2025-2026.pdf`)*
- `B03` pages/slides **24-39** — Byzantine consensus in the blockchain slides: simulation, oral messages and signatures, PBFT *(file: `material/DDS-3-Consensus.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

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

- [ ] TikZ: 3 generals impossibility scenarios
- [ ] TikZ: OM(1) rounds N=4 (loyal commander; traitor commander)
- [ ] TikZ: PBFT normal case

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

- [ ] `L21` p1 — Dependable Distributed Systems
- [ ] `L21` p2 — Byzantine Tolerant Consensus
- [ ] `L21` p3 — Weak Byzantine Consensus
- [ ] `L21` p4 — Strong Byzantine Consensus
- [ ] `L21` p5 — The Byzantine Generals Problem
- [ ] `L21` p6 — An Intuitive Algorithm
- [ ] `L21` p7 — The Byzantine Generals Problem
- [ ] `L21` p8 — An Intuitive Algorithm
- [ ] `L21` p9-13 — The Byzantine Generals Problem
- [ ] `L21` p14 — Byzantine reliable consensus
- [ ] `L21` p15 — Implementing the ”Oral Message”
- [ ] `L21` p16 — Byzantine reliable consensus
- [ ] `L21` p17-20 — Implementing the ”Oral Message”
- [ ] `L21` p21-22 — Byzantine reliable consensus
- [ ] `L21` p23 — References
- [ ] `B03` s24 — Byzantine Consensus: modelling arbitrary failures and attacks
- [ ] `B03` s25 — hp:point-to-point
- [ ] `B03` s26 — How many traitors are tolerable?
- [ ] `B03` s27 — SIMULATION
- [ ] `B03` s28 — “the problem is solvable if and only if more than two thirds of the generals are
- [ ] `B03` s29-31 — Solution (by induction)
- [ ] `B03` s32 — attack
- [ ] `B03` s33 — UNPRACTICAL
- [ ] `B03` s34-35 — Oral messages + signature
- [ ] `B03` s36 — PBFT Practical (i.e. asynchronous) BFT … still scalability issues!
- [ ] `B03` s37 — A long story
- [ ] `B03` s38 — Intuition …. if we can limit consensus to a set of nodes with a bound of the num
- [ ] `B03` s39 — So far …

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
