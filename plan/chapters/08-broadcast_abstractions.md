# Chapter 8 — Broadcast Abstractions: BEB, Reliable and Uniform Reliable Broadcast

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch08_broadcast_abstractions.tex`
- **Part 3:** Agreement among Crash-Prone Processes
- **Prerequisites (read their text first):** ch03, ch07
- **Target size:** ~15 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 34 lecture slides/pages. Fewer than 9 is almost certainly incomplete; more than 23 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L09` pages/slides **1-34** — BEB, RB, URB, probabilistic broadcast *(file: `material/DDS-Lecture9&10-2025-2026.pdf`)*
- `EX2` pages/slides **3** — Ex3: complete runs for URB / RB-not-URB / BEB-not-RB *(file: `material/DDS-Lecture10-Exercices2.pdf`)*
- `EX3` pages/slides **1-3** — Ex3: URB on a ring; Ex4: RRB under transient failures; Ex5 is FIFO broadcast (see ch11) *(file: `material/DDS-Lecture17-Exercises3.pdf`)*
- `XA` pages/slides **1-3** — Ex2 items 1-5, Ex4 *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **1-3** — Ex2 items 1-5 *(file: `material/DDS-Lecture23-Compito_B.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify BEB, regular RB, uniform RB (validity, no duplication, no creation, agreement/uniform agreement)
- Implement each (lazy/eager RB, URB with acks and majority/perfect FD) and prove correctness
- Judge whether a given execution history satisfies BEB/RB/URB (exam skill)
- Compare message and step complexity; explain ack implosion and probabilistic broadcast/gossip

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Communication in a group** — from point-to-point to group communication; the history diagram notation
2. **Best-effort broadcast** — spec, implementation over perfect links, correctness, limits (sender crash)
3. **Regular reliable broadcast** — spec, lazy implementation with FD, eager implementation, examples, removal of stored messages, performance
4. **Uniform reliable broadcast** — uniform agreement, why regular RB is not uniform (crash after deliver), implementations (all-ack with P; majority-ack in <>P/no FD with f<n/2), examples
5. **BEB vs RB vs URB** — comparison table and the strongest-specification decision procedure
6. **Probabilistic broadcast** — ack implosion/ack tree, gossip dissemination, eager probabilistic broadcast, tradeoffs
7. **Checking histories (exam skill)** — step-by-step method to test BEB/RB/URB on an execution diagram, many worked examples, including the exam-style 'if p3 does not deliver m5 ...' hypotheticals
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module boxes BEB, RB, URB, PB
- algorithm listings + proofs
- decision flowchart: which is the strongest spec satisfied by a run?
- 10+ worked history examples (redrawn in TikZ with dsdiagram)
- Full solved XA Ex2 and XB Ex2 with motivations

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: BEB failure scenario
- [x] TikZ: RB vs URB counterexample (crash after deliver)
- [x] TikZ: lazy RB with FD and retransmission
- [x] TikZ: gossip rounds
- [x] extract/redraw: slide examples L09 11-14, 24-26

## Beyond the slides (the notes must be more complete than the lectures)

- Prove explicitly that URB with majority ack needs f<n/2 (partition argument)
- Show a run satisfying RB but not URB
- Message complexity table O(n), O(n^2)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Every exam has Ex2: 10 T/F on a broadcast history (BEB, URB, TO, FIFO...). This chapter + ch11 are the highest-yield part of the course.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XA Ex2 items 1-5 (BEB/URB part)
- XB Ex2 items 1-5
- EX2 Ex3 (complete the run three ways)
- EX3 Ex3 (URB on a ring with oracle)
- EX3 Ex4 (regular RB under transient failures)
- XA Ex4 (broadcast on a topology with f crash/Byzantine nodes; do the Byzantine items after ch15)

## Cross-references

Forward/backward links to: ch09, ch11, ch15

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L09` p1 — Dependable Distributed Systems
- [x] `L09` p2 — Recap: what we know up to now
- [x] `L09` p3 — Communication in a group:
- [x] `L09` p4-5 — Best Effort Broadcast (BEB)
- [x] `L09` p6 — Correctness
- [x] `L09` p7 — Observations on Best Effort
- [x] `L09` p8 — (Regular) Reliable Broadcast (RB)
- [x] `L09` p9 — BEB vs RB
- [x] `L09` p10 — (Regular) Reliable Broadcast (RB)
- [x] `L09` p11-14 — Example
- [x] `L09` p15 — Example with removal of
- [x] `L09` p16 — Performance of Lazy RB Algorithm
- [x] `L09` p17 — (Regular) Reliable Broadcast (RB)
- [x] `L09` p18 — Performance of Eager RB
- [x] `L09` p19 — BEB vs RB
- [x] `L09` p20 — Uniform Reliable Broadcast (URB)
- [x] `L09` p21-22 — BEB vs RB vs URB
- [x] `L09` p23 — Uniform Reliable Broadcast (URB)
- [x] `L09` p24 — Example
- [x] `L09` p25 — Example ack1[m1]= {p3, p2} ack1[m1]= {p3, p2, p1}
- [x] `L09` p26 — Example
- [x] `L09` p27 — Uniform Reliable Broadcast (URB)
- [x] `L09` p28 — Uniform Reliable Broadcast
- [x] `L09` p29 — Probabilistic broadcast
- [x] `L09` p30 — Ack Implosion and ack tree
- [x] `L09` p31 — Probabilistic Broadcast
- [x] `L09` p32 — Gossip Dissemination
- [x] `L09` p33 — Eager Probabilistic Broadcast
- [x] `L09` p34 — References
- [x] `EX2` (Lecture 10 - Exercise sheet 2) — every exercise assigned to this chapter above (pages 3)
- [x] `EX3` (Lecture 17 - Exercise sheet 3) — every exercise assigned to this chapter above (pages 1-3)
- [x] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 1-3)
- [x] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 1-3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: 1 group communication + notation; 2 BEB (Alg 3.1); 3 RB (lazy Alg 3.2 with P, eager Alg 3.3, trace, cost table, garbage-collection remark); 4 URB (all-ack Alg 3.4 with proof, majority-ack Alg 3.5, theorem f<n/2 needed via partition argument); 5 comparison table + decision flowchart + method box; 6 probabilistic broadcast (ack implosion, gossip Alg 3.9); 7 checking histories: R1-R4 (slides 21-22), EX2 Ex3 partial run, XA/XB Ex2 items 1-5 fully solved, XA Ex4 flooding.
- Slide/exam observations: (i) lazy-RB slides call it 'synchronous' because of P; proof only needs strong completeness (extra, stated). (ii) Slide eager cost 'n BEB per RB': exactly n+1 BEB broadcasts if the sender's initial broadcast is counted; text says about n. (iii) XA Ex2 item 2: strongest spec is RB (not BEB): m5 is delivered only by faulty p3, which breaks URB4 but not RB4; XB Ex2 item 4 is False for the same reason (m5). (iv) XA Ex4 figure labels two vertices G; renamed G and G'. Byzantine items (2,5) solved by silent-Byzantine counterexamples; ch15 should reuse. (v) Ex3 of EX3 (ring URB): solved modularly via ring-BEB + P derived from oracle; token-based optimisation only mentioned. (vi) EX3 Ex4 (transient failures): own analysis, not given in source: flagged as reasoning. Reading of figures R1-R4 (colours) reconstructed from slides 21-22; broadcast events assumed earlier.
- Extras: theorem + proof that URB needs f<n/2 (partition), RB-implies-BEB observation, gossip e^{-k} estimate (marked Beyond the course), decision flowchart.
- Omitted: reference slide. Items 6-10 of XA/XB Ex2 (total order) are left to ch11.
- Label note: modules labelled mod:beb, mod:rb, mod:urb, mod:pb.

### Review 2026-11-13
Independent re-read of L09 (pp. 4-33 images), EX2 Ex3, EX3 Ex3-4, XA/XB page 1-2 at 300 dpi. Modules BEB, RB, URB, PB and Algs 3.1-3.5, 3.9 match; R1-R4 colours/labels match slides 21-22. Lint 0/0; private build clean.
Independently re-derived verdicts (all agree with the chapter):
- XA Ex2: 1 T; 2 F (strongest = RB: m5 delivered only by faulty p3 breaks URB4 but not RB4: writer's claim confirmed); 3 T; 4 F; 5 F. XB Ex2: 1 T; 2 F (strongest = BEB: m1 delivered only by p2); 3 F (m1 untouched); 4 F (m5 still faulty-only, run is RB not URB: confirmed); 5 F. Both history figures re-checked against the 300-dpi exam pages: identical.
- EX2 Ex3: partial-run matrix and the three completions are correct (m6 by p3 is the right device for RB-not-URB).
- XA Ex4: edges of the redrawn topology match the exam; verdicts F,F,T,T,F confirmed (with f=2 nothing beyond A's neighbours ever delivers, even without crashes: sentence added).
- EX3 Ex3 (ring URB): modular solution (ring-BEB + P from oracle + all-ack) is correct; message cost is high but flagged. EX3 Ex4 (transient failures): the analysis is the writer's own, coherent and consistent with the question's choice of ND/validity/agreement in part 3 (No Creation cannot be restored): keep the 'own reasoning' flag. Residual weakness: part 2 'fresh ids cannot be in garbage' assumes ids not guessable by corrupted state.
- Gossip numbers (e^-3=4.98%, e^-5=0.67%, e^-7=0.09%; e^-4=1.83% -> 3.7 processes of 200) recomputed.
Fixes made: (WARN) majority-theorem proof ended with 'contradicts no creation (they cannot know m)': reworded to the indistinguishable run where m was never broadcast. (WARN) the slide's key all-ack scenario (p1 delivers then crashes, p2/p3 still deliver) was missing from the figures: paragraph added before the proof. (NIT) 'ten histories' count corrected.
Remaining remarks (not changed): lazy/eager cost table says 'about n' vs slide 'n BEB'; chapter is right (n+1 incl. initial). Exercise `ch08-design` solution (lazy RB with diamond-P) is correct but wordy. Omega glyph problem is in ch07 only (see its log).
