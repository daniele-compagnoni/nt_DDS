# Chapter 16 — Byzantine-Tolerant Registers

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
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

- [x] TikZ: masking quorum intersection (|Q1 ∩ Q2| >= 2f+1)
- [x] TikZ: read with conflicting replies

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

- [x] `L20` p1 — Dependable Distributed Systems
- [x] `L20` p2 — Safe Register Specification
- [x] `L20` p3 — Safe Register
- [x] `L20` p4 — Byzantine Tolerant Safe Register (1,n)
- [x] `L20` p5 — Safe Register Intuition
- [x] `L20` p6 — How large should the quorum be?
- [x] `L20` p7 — Masking Quorum
- [x] `L20` p8 — N>4f
- [x] `L20` p9 — Assumption
- [x] `L20` p10 — N>4f
- [x] `L20` p11 — Regular Registers
- [x] `L20` p12-13 — Regular Register
- [x] `L20` p14-15 — N>3f Very
- [x] `L20` p16-17 — Regular Register
- [x] `L20` p18 — Intuition
- [x] `L20` p19-20 — Regular Register
- [x] `L20` p21 — Example
- [x] `L20` p22 — Regular Register
- [x] `L20` p23 — Exercise
- [x] `L20` p24 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan: model+safe spec; masking quorums (N>4f derivation, lemma, alg 4.14, proof); regular spec; signed-data (alg 4.15) with proof; double-write (alg 4.16/4.17) with walk-through, why one phase fails, finite-write termination, slide-21 example, slide-23 exercise solved (NOT atomic, explicit new/old inversion); comparison tables.
- Slide notes: slide 6 uses 'N>3f, quorum (N+f)/2' to show insufficiency (formalised); slide 13 annotates (N+f)/2 as '> 2f' for N=3f+1 (true only for that N). Slide 14/15 show quorum '(N+2f)/2' label (leftover from the safe-register slides) although the signed algorithm uses (N+f)/2; book uses (N+f)/2.
- Reconstructed from memory of the textbook (Cachin et al., Alg. 4.14-4.17): the 'authentic'/'selectedmax' predicates and the retry in the read; verify against textbook if possible.
- Extras: majority-quorum counterexample, quorum-size example, threshold table (k-formula N>=2f+k), write-back remark flagged Beyond the course.
- Doubt: exe:ch16-twophase argument for N=4,f=1 is informal (ambiguity of the N-f view); the slide argument is equally informal.

### Review 2026-11-13
Sources re-read (L20 p2-5, 9-10, 13-15, 19-22 page images). Algorithms 4.14, 4.15, 4.16, 4.17 and the safe/regular modules match the slides; masking-quorum numbers (N=5,f=1: 4; N=9,f=2: 7; 8,2 -> 7>6; 7,1 -> 5), exe minN (9/7/7, 13/10/10), TF 1-10, traces, new/old inversion run (N=4) and the slide-21 example re-derived: correct. Lint 0/0, private build clean.
- FIXED (ERROR) Section "Why the broadcast quorum is not enough": the writer's three acks were said to include "a correct but slow server that did not store the pair" (a slow server has not acked) and "only one correct server holds the pair" (actually two do: f+1). Rewritten with W={s1,s2,s4}, R={s1,s3,s4}.
- FIXED (WARN) Introduction: "reader consults two other servers" impossible with N=3; example rewritten (Byzantine s2 acks without storing; reader meets {s2,s3}).
- FIXED (WARN) Alg. 4.15 read: verifysig was called with q (the replying server); the pair is signed by the writer, so first argument is now w (the slide/textbook line uses q; likely a typo, logged here).
- FIXED (NIT) solution of exe:ch16-trace referred to a nonexistent "reply set s1,s4,s5 with 3 replies" (statement lists four replies): sentence removed.
- OPEN (NIT) Correctness sketch of the double-write register: authenticity of the last written pair relies on the reader continuing to wait until the >=N-2f>=f+1 correct servers of W have answered; add one sentence if space allows. Reconstructed predicates authentic/selectedmax now match slide 20 text.
- OPEN (NIT) Safe-register validity proof treats the initial value as the default v0; fine, but state it in the model.
