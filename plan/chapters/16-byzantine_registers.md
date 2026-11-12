# Chapter 16 — Byzantine-Tolerant Registers

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch16_byzantine_registers.tex`
- **Part 5:** Byzantine Fault Tolerance
- **Prerequisites (read their text first):** ch13, ch15
- **Target size:** ~13 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 24 lecture slides/pages. Fewer than 7 is almost certainly incomplete; more than 21 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L20` pages/slides **1-24** — safe, regular register under Byzantine faults, masking quorums *(file: `material/DDS-Lecture20-2025-2026.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify the safe register and explain how it relates to regular/atomic
- Derive the quorum size for a Byzantine-tolerant safe register: masking quorums, N > 4f
- Describe the regular Byzantine register with N > 3f (signed/authenticated values or echo) and explain the role of timestamps
- Work out example executions with a Byzantine replica returning stale or forged values

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Safe registers** — specification, intuition, Byzantine-tolerant (1,N) safe register
2. **How large must quorums be?** — quorum intersection with f faulty members: masking quorum, N>4f derivation, assumption of the algorithm
3. **Byzantine regular registers** — N>3f variant, what the reader must check, intuition, example, exercise (slide 23)
4. **Comparison with crash-fault registers** — majority quorum vs masking quorum table
5. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module boxes: safe register, Byzantine regular register
- algorithms + correctness arguments
- derivation of N>4f and N>3f as short theorems
- table: register type vs fault model vs N

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: masking quorum intersection (|Q1 ∩ Q2| >= 2f+1)
- [ ] TikZ: read with conflicting replies

## Beyond the slides (the notes must be more complete than the lectures)

- Intuition why N>3f suffices when values are authenticated (signatures) but not when they are not
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Conceptual: quorum sizes, why N>4f; execute read/write with one Byzantine replica.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- L20 slide-23 exercise (solve in full)
- Compute min N for f=2 for safe and regular
- Show a Byzantine replica breaking a majority quorum register

## Cross-references

Forward/backward links to: ch13, ch15, ch17

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L20` p1 — Dependable Distributed Systems
- [ ] `L20` p2 — Safe Register Specification
- [ ] `L20` p3 — Safe Register
- [ ] `L20` p4 — Byzantine Tolerant Safe Register (1,n)
- [ ] `L20` p5 — Safe Register Intuition
- [ ] `L20` p6 — How large should the quorum be?
- [ ] `L20` p7 — Masking Quorum
- [ ] `L20` p8 — N>4f
- [ ] `L20` p9 — Assumption
- [ ] `L20` p10 — N>4f
- [ ] `L20` p11 — Regular Registers
- [ ] `L20` p12-13 — Regular Register
- [ ] `L20` p14-15 — N>3f Very
- [ ] `L20` p16-17 — Regular Register
- [ ] `L20` p18 — Intuition
- [ ] `L20` p19-20 — Regular Register
- [ ] `L20` p21 — Example
- [ ] `L20` p22 — Regular Register
- [ ] `L20` p23 — Exercise
- [ ] `L20` p24 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
