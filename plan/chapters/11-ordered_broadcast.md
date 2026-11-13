# Chapter 11 — Ordered Broadcast: FIFO, Causal and Total Order

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch11_ordered_broadcast.tex`
- **Part 3:** Agreement among Crash-Prone Processes
- **Prerequisites (read their text first):** ch08, ch09, ch05
- **Target size:** ~23 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 74 lecture slides/pages. Fewer than 17 is almost certainly incomplete; more than 31 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L13` pages/slides **1-40** — FIFO, causal, total order broadcast; relationships; exercises *(file: `material/DDS-Lecture13-2025-2026.pdf`)*
- `L14` pages/slides **1-34** — total order specification family and implementation with consensus *(file: `material/DDS-Lecture14-2025-2026.pdf`)*
- `EX4` pages/slides **1-3** — Ex1, Ex2, Ex6: causal order / TO sequences and completions *(file: `material/DDS-Lecture20-Exercises4.pdf`)*
- `EX3` pages/slides **1,3** — Ex1: causal sequences; Ex5: FIFO broadcast algorithm property analysis *(file: `material/DDS-Lecture17-Exercises3.pdf`)*
- `XA` pages/slides **1-3** — Ex2 items 6-10 *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **1-3** — Ex2 items 6-10 *(file: `material/DDS-Lecture23-Compito_B.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify FIFO, causal-order, and the family of total-order broadcasts TO(agreement type, ordering type) (UA/NUA, SUTO/WUTO/SNUTO/WNUTO)
- Implement FIFO broadcast and waiting/non-waiting causal broadcast and total-order broadcast (consensus-based)
- Prove safety (induction) and liveness of causal broadcast
- Decide which specifications a given run satisfies and enumerate all valid delivery sequences
- Understand the relationship between consensus (uniform/non-uniform) and total order (ch09/Section 'Consensus and TO')

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Why ordering** — advantages of ordered communication; the hierarchy of guarantees
2. **FIFO broadcast** — spec, implementation with sequence numbers, examples 1-3
3. **Causal-order broadcast** — spec, waiting implementation (vector clock/past), non-waiting implementation, examples, safety proof (K=0 and inductive), liveness
4. **Total-order broadcast: the specification family** — agreement property (uniform/non-uniform), ordering property (strong/weak, uniform/non-uniform), all combinations, how to read TO(A,O) names; L14 slides 3-16
5. **Implementing total-order broadcast** — consensus-based algorithm, example, interplay of uniform/non-uniform consensus and URB/NURB (L14 25-33)
6. **Relationships among broadcast specifications** — diagram of strengths; 'let's identify' executions 1-4 (L13 31-36)
7. **Exam skills** — step-by-step procedure to decide which TO variant a run satisfies; enumerate causal-order sequences; hypothetical modification questions
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- modules for FIFO, CO, TO variants; table of TO variants with a one-line meaning and a minimal counterexample each
- algorithm listings and proofs
- 10+ worked history examples
- Full solved XA Ex2 items 6-10, XB Ex2 items 6-10, EX3 Ex1, EX4 Ex1

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: FIFO violation, causal violation, total-order violation minimal examples
- [x] TikZ: lattice of TO variants
- [x] TikZ: waiting causal broadcast example

## Beyond the slides (the notes must be more complete than the lectures)

- Clear statement of the difference between weak and strong uniform total order (with an explicit 'process delivers message that no one else delivers' scenario)
- Why total order implies replicated state machines (forward ref ch12)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Highest-yield topic: exams A and B Ex2 items 6-10 are about TO(.,.) names.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XA Ex2 items 6-10
- XB Ex2 items 6-10
- EX4 Ex1, Ex2, Ex6 (all delivery sequences / completions)
- EX3 Ex1 and Ex5 (FIFO algorithm over perfect vs fair-loss links)
- Construct a run satisfying TO(NUA,WNUTO) but not TO(UA,WNUTO)

## Cross-references

Forward/backward links to: ch08, ch09, ch12

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L13` p1 — Dependable Distributed Systems
- [x] `L13` p2 — Ordered Communication
- [x] `L13` p3 — Advantages of ordered communication
- [x] `L13` p4 — FIFO Broadcast - Specification
- [x] `L13` p5-7 — Example
- [x] `L13` p8 — FIFO Broadcast - Implementation
- [x] `L13` p9-11 — Example 1
- [x] `L13` p12-14 — Causal Order Broadcast
- [x] `L13` p15-17 — Example 1
- [x] `L13` p18 — Causal Order Broadcast
- [x] `L13` p19 — Waiting Causal Broadcast example
- [x] `L13` p20 — Causal Order Broadcast: Safety
- [x] `L13` p21 — Proof – basic case (K=0)
- [x] `L13` p22 — Case 1 – brodacast produced by the same
- [x] `L13` p23 — Case 2 – brodacast produced by distinct
- [x] `L13` p24 — Proof – Inductive step(k>0)
- [x] `L13` p25 — Causal Order Broadcast: Liveness
- [x] `L13` p26 — Causal Order Broadcast
- [x] `L13` p27 — Non-Waiting Causal Broadcast
- [x] `L13` p28 — Advantages of Ordered Communication
- [x] `L13` p29-30 — Total Order Broadcast
- [x] `L13` p31 — Relationship between Broadcast Specifications
- [x] `L13` p32 — Let’s Identify
- [x] `L13` p33-36 — Execution 1
- [x] `L13` p37-39 — Exercise
- [x] `L13` p40 — References
- [x] `L14` p1 — Dependable Distributed Systems
- [x] `L14` p2 — System model
- [x] `L14` p3-7 — TO specifications
- [x] `L14` p8-9 — The Agreement property
- [x] `L14` p10 — The Ordering Property
- [x] `L14` p11-12 — The Order Property
- [x] `L14` p13 — The Order property (2)
- [x] `L14` p14 — TO specifications
- [x] `L14` p15 — TO specifications (2)
- [x] `L14` p16 — TO specifications (3)
- [x] `L14` p17 — Total Order Implementation
- [x] `L14` p18 — Total Order Algorithm
- [x] `L14` p19-23 — Example
- [x] `L14` p24 — Exercice
- [x] `L14` p25 — Example 1 (UC and URB)
- [x] `L14` p26 — Example 2 (UC and URB)
- [x] `L14` p27 — Uniform Consensus (UC) and
- [x] `L14` p28 — Example (NUC and URB)
- [x] `L14` p29 — Non Uniform Consensus (NUC) and
- [x] `L14` p30 — Example (NUC and NURB)
- [x] `L14` p31 — Non Uniform Consensus (NUC) and
- [x] `L14` p32 — Consensus
- [x] `L14` p33 — Exercice
- [x] `L14` p34 — References
- [x] `EX4` (Lecture 20 - Exercise sheet 4) — every exercise assigned to this chapter above (pages 1-3)
- [x] `EX3` (Lecture 17 - Exercise sheet 3) — every exercise assigned to this chapter above (pages 1,3)
- [x] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 1-3)
- [x] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 1-3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline followed: Why ordering (bank/reservation anomalies, hierarchy) / FIFO (module, Alg. with sequence numbers, 3 traces, proof) / Causal (def, module, CO=FIFO+local order, waiting alg + trace, safety proof via two lemmas, liveness, non-waiting alg + trace) / TO spec family (NUV, UI, UA/NUA, SUTO/WUTO/SNUTO/WNUTO, prefix lemma, lattice, separating-run table) / consensus-based TO (alg, trace, 2x2 matrix, UC+NURB cell solved) / relationships (Venn, Executions 1-4) / exam skills (3 method boxes, fresh what-if example).
- Slide issues: (1) L14 slides 29 and 31 say "assuming both Consensus and Reliable Broadcast uniform" but the titles/results refer to NUC+URB and NUC+NURB (typo). (2) L13 Execution 3 is labelled just "Total": it is only TO(UA,WUTO) (SUTO fails: p2 delivers m1 without m3, a hole). (3) L14 lattice omits SNUTO; derived (Thm in text) that SNUTO = WNUTO under agreement. (4) L14 slide 32 UC+NURB cell is blank: answered (NUA,SUTO). (5) EX3 Ex5 code increments lsn after sending while next=[1]^N: literal reading breaks validity/FIFO; analysed both readings. (6) FRB5 says "no correct process", CRB5 says "no process": kept and used in exam hypotheticals.
- Exam histories re-derived independently: XA items 6-10 = F,F,T,T,T; XB items 6-10 = F,F,F,F,F (m1 delivered only by correct p2 makes NUA fail). XB picture reading (p2 delivers m1, p3 delivers only m5) should be double-checked by the reviewer against the PDF.
- Convention for "all possible sequences" exercises: linear extensions of the causal order drawn; per-process drawn deliveries and real-time placement discussed in solutions (EX4 Ex6: 3 sequences, 2 if SUTO and real time).
- Extras: prefix lemma for SUTO, SNUTO/WNUTO coincidence theorem, causal safety proof via vector lemmas, CO=FIFO+local order theorem, vector trace exercise. Length is above target (~45 pages incl. 17 pages of solutions) because of 13 exam-style exercises with figures.
- Omitted: reference slides (L13 p40, L14 p34).

### Review 2026-11-13 (independent reviewer)
- Verified against page images: XA Ex2 items 6-10 = F,F,T,T,T (confirmed independently); XB Ex2 items 6-10 = F,F,F,F,F (picture re-read: p2 delivers m1 alone, p3 delivers only m5; confirmed, also items 1-5 = T,F,F,F,F); EX3 Ex1 (4 causal sequences, completion p3 = m3 m4 m1 m2) and Ex5 (lsn/next off-by-one: literal reading breaks validity/FIFO, intended reading analysed) correct; EX4 Ex1 (2 sequences m1m3m2m4, m3m1m2m4), Ex2 (3 sequences), Ex6 (3 sequences; 2 if a common sequence must also fit the faulty p3 and real time: m3m1m2m4 impossible because p3 delivers m1 before m3 is broadcast) correct; Ex1(3)/Ex6(2,3) completions verified as essentially the only ones (correct processes are forced to share m1<m2<m4, so the causal violation must be at the faulty p3).
- Checked OK: TO(A,O) definitions vs L14 slides 3-16; lattice (6 nodes, edges), SNUTO=WNUTO under agreement (sound), 2x2 table incl. UC+NURB = (NUA,SUTO) (L14 slide 32 blank cell: derived), Executions 1-4 vs L13, algorithms FRB / WCB / NWCB / TO vs L13 and L14 slides.
- ERROR fixed: remark claiming WUTO/WNUTO "correspond to the uniform/regular total-order properties of the textbook" was unsupported (the textbook property is of the strong kind); replaced by a plain citation of the Cimmino-Marchetti-Baldoni taxonomy.
- Trim: chapter reduced from about 36 to 32 pages (private build): removed exercises ucnurb (duplicate of the matrix theorem), vectors, fifo-from-vc and their solutions; removed Example uc-urb, the waiting-vs-non-waiting table, the garbage-collection and Chandra-Toueg remarks, fig:ch11-cp, one proof paragraph; shrank the FIFO gallery. All exam-derived items and every verdict kept. Fixed the 6.8pt overfull (TO example table now scriptsize). 9 exercises remain (lint 0 errors).
- WARN (left): Ex4 Ex6 and Ex4 Ex1 part 3 (and Ex6 part 2) use WUTO as "total order" and a faulty process for the causal violation; stated in the solution. Slide-33 exercise of L14 asks (UA,WUTO) not SUTO: solved.
- NIT: still marginally above the 31-page cap (32 incl. a part-filled last page).
