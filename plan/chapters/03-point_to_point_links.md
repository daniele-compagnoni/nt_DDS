# Chapter 3 — Point-to-Point Links

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch03_point_to_point_links.tex`
- **Part 1:** Foundations of Dependable Distributed Systems
- **Prerequisites (read their text first):** ch02
- **Target size:** ~12 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 12 lecture slides/pages. Fewer than 6 is almost certainly incomplete; more than 20 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L02` pages/slides **35-46** — fair-loss, stubborn and perfect point-to-point links *(file: `material/DDS-Lecture2&3-2025-2026.pdf`)*
- `EX1` pages/slides **3** — Ex5: perfect link between non-adjacent processes on a line (multi-hop) *(file: `material/DDS-Lecture8-Exercises1.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify fair-loss, stubborn and perfect links (all properties: validity/delivery, no duplication, no creation)
- Explain and prove the implementations stubborn from fair-loss and perfect from stubborn
- Discuss why perfect links are 'perfect' only for correct processes and the cost of stubborn retransmission
- Know the system model under which each abstraction is built (crash-stop)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Link abstractions under crash failures** — generic link interface, system model
2. **Fair-loss point-to-point links** — specification (FLL1-3), issues
3. **Stubborn point-to-point links** — specification, implementation by retransmission, issues (unbounded retransmission, memory)
4. **Perfect point-to-point links** — specification (PL1-3), implementation with duplicate filtering, correctness proof
5. **Beyond crash failures** — authenticated perfect links (forward ref ch15); links in crash-recovery (brief)
6. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- three module boxes (events + properties)
- three algorithm listings with line-by-line explanation
- correctness proofs of each implementation (validity, no duplication, no creation)
- comparison table of the three links

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: execution of stubborn link with retransmissions
- [x] TikZ: layered stack fair-loss -> stubborn -> perfect

## Beyond the slides (the notes must be more complete than the lectures)

- Intuition for why duplicate filtering needs unbounded memory and how sequence numbers help (marked as practical remark)
- Relation to TCP
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Usually assumed as building block; understand the properties to reason about algorithms; exercise sheets EX1 Ex5 and EX2 Ex1 use link types in design questions.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- EX1 Ex5 (build a perfect link over a line topology)
- Prove 'no creation' for the perfect link implementation
- What happens if sender crashes during stubborn sending?

## Cross-references

Forward/backward links to: ch07, ch08

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L02` p35 — Dependable Distributed Systems
- [x] `L02` p36 — Link Abstraction
- [x] `L02` p37 — Link Abstractions under crash
- [x] `L02` p38 — System Model
- [x] `L02` p39 — A generic link interface
- [x] `L02` p40 — Fair-loss Point-to-Point Link:
- [x] `L02` p41 — Fair-loss Point-to-Point Link: Issues
- [x] `L02` p42-43 — Stubborn Point-to-Point Link:
- [x] `L02` p44-45 — Perfect Point-to-Point Link:
- [x] `L02` p46 — References
- [x] `EX1` (Lecture 8 - Exercise sheet 1) — every exercise assigned to this chapter above (pages 3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Algorithms follow the slides (timer-based Retransmit Forever with `sent` set; Eliminate Duplicates). The exemplar's `while true` loop was NOT used.
- Added: run-classification table (7 runs), delivered-set lemma, quiescent/ack-based perfect link (exercise), sequence-number compaction, TCP relation and authenticated/crash-recovery links as Beyond remarks, multi-hop link over line (EX1 Ex5) as section + exercise.
- FLL2 classified as liveness-type (differs from exemplar's 'safety').
- Algorithm line numbers in text count Implements/Uses as lines 1-2.
- Labels others may reuse: ch:point_to_point_links, mod:fll, mod:sl, mod:pl, alg:ch03-retransmit, alg:ch03-eliminate, alg:ch03-line, def:receive-deliver, def:quiescent, def:link-model, tab:ch03-links, tab:ch03-runs, sec:ch03-quiescent.

### Review 2026-11-13
Re-read L02 35-46 (page images; specs FLL1-3, SL1-2, PL1-3 and Alg 2.1/2.2 identical to the chapter), EX1 Ex5. Lint 0/0, private build clean; algorithm line numbers in the text (3-5, 6-9, 10-12, 13-14; 5-6, 9-10; line 7 of Alg line) verified on the rendered pages.
- ERROR (FIXED): Example ch03-sendercrash and solution exe:ch03-crash(b) used FLL2 to conclude that a CRASHED sender's message is delivered finitely often. FLL2's hypothesis is 'a correct process p sends...', so it does not apply to a faulty sender; only FLL3 holds. Rewritten: at least 0 deliveries, finite on any physical network, but not bounded by the spec; PL2 still gives at most one pl-delivery.
- Classification of FLL2 as liveness-type CONFIRMED (see ch02 review); ch01-03 mutually consistent (labels, def:messages, def:crash-stop, correct/faulty).
- Numbers recomputed: 0.3^k, 0.3^10=5.9e-6, exercise cost (600 sent, 6000 fll-sends/s, sum 180300, k=6) correct; runs table R1-R7 and exe:ch03-run answers re-derived: correct. Quiescent ack link proof valid.
- WARN: brief mentions EX2 Ex1 (channels A/B, perfect failure detector) as a link-type exercise; it is not in ch03 (belongs to ch07; ensure it is covered there).
