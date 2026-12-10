# Chapter 15 — Byzantine Faults: Authenticated Links and Byzantine Broadcast

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch15_byzantine_broadcast.tex`
- **Part 5:** Byzantine Fault Tolerance
- **Prerequisites (read their text first):** ch08
- **Target size:** ~12 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 20 lecture slides/pages. Fewer than 6 is almost certainly incomplete; more than 20 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L19` pages/slides **1-20** — Byzantine processes, authenticated perfect links, Byzantine consistent and reliable broadcast *(file: `material/DDS-Lecture19-2025-2026.pdf`)*
- `L26` pages/slides **1-68** — reliable communication on graph networks *(file: `material/DDS-Lecture26-2026-2027.pdf`)*
- `XA` pages/slides **3** — Ex4 items on Byzantine faults (f=1) *(file: `material/DDS-Lecture23-Compito_A.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: equivocating sender with 4 processes (different values to different receivers)
- [x] TikZ: echo/ready phases with thresholds
- [x] TikZ: quorum intersection with 3f+1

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

- [x] `L19` p1 — Dependable Distributed Systems
- [x] `L19` p2 — Recap on Byzantine processes
- [x] `L19` p3 — Basic step to fight Byzantine
- [x] `L19` p4 — Correct and faulty state
- [x] `L19` p5 — Authenticated Perfect Link
- [x] `L19` p6-8 — Byzantine consistent broadcast
- [x] `L19` p9-10 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct
- [x] `L19` p11 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty 
- [x] `L19` p12-14 — Byzantine Reliable Broadcast
- [x] `L19` p15 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct
- [x] `L19` p16-19 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty 
- [x] `L19` p20 — References
- [x] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan: sections byz / al / bcb / brb / 3f / flooding; modules al, bcb, brb; algs auth-filter (MAC/sig sketch), echo, double-echo; proofs of all BCB/BRB properties + lemma 'Ready messages agree'; necessity of N>3f by 3-run indistinguishability; thresholds table; XA Ex4 solved (also verified by simulation of all fault placements).
- Slide/exam issues: XA Ex4 topology labels two different nodes 'G' (named G1 centre, G2 bottom in the book); the exam statement 'f=2 crash' item 1 is false even with no failures (threshold f+1=3 deadlocks). L19 slides 9-11 and 15-19: slide 11 keeps leftover labels from the correct-sender slide (echos_1 = [m,...]); redrawn consistently. Slide 17/18 show 'echos_3=[m3,...]' (typo for m1).
- Extras: MAC vs signature remark, Bracha attribution (bracha1987asynchronous appended to references.bib), BCB-without-totality run, amplification-threshold counterexample (N=7,f=2), crash vs Byzantine table.
- Omitted: slide 20 reference list (textbook ch.2.4.6, 3.10-3.11 cited via cachin2011introduction).
- Doubt: exercise 'Which broadcast' counts the crashed p4 as faulty (f=2).

### Review 2026-11-13
Sources re-read (L19 p5-7, 12-14 page images; XA page 2 -- Ex4 is on page 2, page 3 is Ex5 -- topology/algorithm re-read at 250 dpi; the 14 edges and all five XA verdicts re-derived by hand: 1 F, 2 F, 3 T, 4 T, 5 F). Modules AL, BCB, BRB and Algorithms echo/double-echo match the course verbatim; thresholds table, N=7/f=2 and exercise numbers recomputed; proofs (BCB1-4, Ready lemma, BRB1-5, 3-run necessity) valid. Lint 0/0; private build clean (only cross-chapter refs undefined in partial build; labels exist).
- FIXED (WARN) walk-through cited a hand-typed "line 14": replaced by rule names.
- FIXED (WARN) Example ch15-brb closing sentence ("if p4 had been the Byzantine one instead...") was incoherent (p1 is the faulty one): rewritten.
- FIXED (WARN) exe:ch15-robust solution: the last sentence on why N=4,f=1 hides the bug was garbled: rewritten (deliverer certifies one correct Ready + its own = 2 < f+1 for f>=2).
- FIXED (NIT) XA4 item 5 closing note about a faulty D was confusing; solution of exe:ch15-which now says what happens if the algorithm is instantiated with f=1.
- OPEN (NIT) BCB3/BRB3 proofs use "more than f echoes" without noting (N+f)/2 >= f under N>3f; trivial.
- OPEN (NIT) Necessity proof relies on "unbounded delays" although the three-run argument also holds with timeouts (view identity); harmless. In partial builds the flooding algorithm float splits across pages; check in the full build.
- Corrected statement in log above: the XA page is 2 (the brief says 3).

**Update 10/12/2026 (2026-2027 material).** Added section on reliable communication on partially connected networks (`sec:ch15-rc`): RC module, Dolev, CPA, minimum k-level ordering, from L26 pp. 1-68. Slide problems: Dolev pseudocode keeps one `paths` set (must be per content) and has no cycle check (both corrected); p49 calls connectivity the maximum number of disjoint paths (it is the minimum over pairs); p6 illustration of a 1-locally bounded system is wrong (a node has two Byzantine neighbours); the graph of p67 lacks edge 2-5 of p66 (drawn as two different graphs, claims checked by script). Added beyond the course: 2f+1 connectivity is also necessary over all placements (Dolev 1982). This section has not had an independent review.
