# Chapter 15 — Byzantine Faults: Authenticated Links and Byzantine Broadcast

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch15_byzantine_broadcast.tex`
- **Part 5:** Byzantine Fault Tolerance
- **Prerequisites (read their text first):** ch08
- **Target size:** ~12 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 20 lecture slides/pages. Fewer than 6 is almost certainly incomplete; more than 20 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L19` pages/slides **1-20** — Byzantine processes, authenticated perfect links, Byzantine consistent and reliable broadcast *(file: `material/DDS-Lecture19-2025-2026.pdf`)*
- `XA` pages/slides **3** — Ex4 items on Byzantine faults (f=1) *(file: `material/DDS-Lecture23-Compito_A.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Define Byzantine behaviour, correct vs faulty state, and the extra assumptions (authentication)
- Specify authenticated perfect links, Byzantine consistent broadcast (BCB) and Byzantine reliable broadcast (BRB)
- Explain Bracha-style echo/ready (or the slide's algorithm) and why N > 3f is necessary and sufficient
- Execute the algorithms with f=1, N=4 under equivocation by the sender or by a replica

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Byzantine processes** — recap, arbitrary behaviour, basic steps to fight them (authentication, quorums, redundancy), correct and faulty state
2. **Authenticated perfect links** — specification (authenticity added to PL1-3), implementation with MACs/signatures
3. **Byzantine consistent broadcast** — specification (validity, no duplication, integrity, consistency), authenticated echo algorithm, quorum (N+f)/2 reasoning, correctness, executions
4. **Byzantine reliable broadcast** — specification (+ totality), double-echo algorithm (echo, ready, amplification f+1, delivery 2f+1), correctness
5. **Why N > 3f** — executions with f=1, N=4 (slides 9-11, 15-19), intuition: quorum intersection contains a correct process
6. **Application to exam-style problems** — analysing a flooding broadcast on a topology with crash or Byzantine nodes (XA Ex4): connectivity and f+1 duplicates
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module boxes: authenticated link, BCB, BRB
- algorithms + proofs of each property
- table: crash vs Byzantine broadcast (BEB/RB/BCB/BRB) requirements on N, f
- XA Ex4 fully solved (crash and Byzantine items)

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: equivocating sender with 4 processes (different values to different receivers)
- [ ] TikZ: echo/ready phases with thresholds
- [ ] TikZ: quorum intersection with 3f+1

## Beyond the slides (the notes must be more complete than the lectures)

- Proof that N>3f is necessary for BRB (indistinguishability) in intuition
- Compare with crash-fault RB (needs no bound on f)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Ex4 of exam A mixes crash and Byzantine reasoning on a flooding algorithm; T/F with 'f=1 Byzantine'.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XA Ex4 (all five items)
- Run BRB with a faulty sender, N=4
- Why 3 processes cannot tolerate 1 Byzantine for BCB?
- Modify thresholds when N=7, f=2

## Cross-references

Forward/backward links to: ch08, ch16, ch17

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L19` p1 — Dependable Distributed Systems
- [ ] `L19` p2 — Recap on Byzantine processes
- [ ] `L19` p3 — Basic step to fight Byzantine
- [ ] `L19` p4 — Correct and faulty state
- [ ] `L19` p5 — Authenticated Perfect Link
- [ ] `L19` p6-8 — Byzantine consistent broadcast
- [ ] `L19` p9-10 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct
- [ ] `L19` p11 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty 
- [ ] `L19` p12-14 — Byzantine Reliable Broadcast
- [ ] `L19` p15 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct
- [ ] `L19` p16-19 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty 
- [ ] `L19` p20 — References
- [ ] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
