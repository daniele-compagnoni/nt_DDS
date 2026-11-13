# Chapter 6 — Distributed Mutual Exclusion

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch06_distributed_mutual_exclusion.tex`
- **Part 2:** Time, Order and Coordination
- **Prerequisites (read their text first):** ch05
- **Target size:** ~21 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 63 lecture slides/pages. Fewer than 15 is almost certainly incomplete; more than 29 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L05` pages/slides **16-46** — problem, Lamport's and Ricart-Agrawala's algorithms *(file: `material/DDS-Lecture5-2025-2026.pdf`)*
- `L06` pages/slides **1-32** — coordinator, token ring, quorum-based algorithms *(file: `material/DDS-Lecture6-2025-2026.pdf`)*
- `EX2` pages/slides **3-5** — Ex4: make mutual-exclusion algorithms crash-tolerant (leader-based solution given) *(file: `material/DDS-Lecture10-Exercices2.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Specify mutual exclusion (safety: ME1, liveness: no deadlock/no starvation, fairness/ordering) and the system model
- Describe, execute and compare Lamport's, Ricart-Agrawala's, coordinator-based, token-ring and quorum-based algorithms
- Compute message complexity, synchronisation delay and failure behaviour of each
- Prove safety of Lamport's algorithm

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **The mutual exclusion problem** — critical section, abstraction (enter/exit events), properties, performance metrics (messages per CS, synchronisation delay, response time), failure assumptions; taxonomy: timestamp-based, coordinator-based, token-based, quorum-based
2. **Lamport's algorithm** — request queue, REQUEST/REPLY/RELEASE, entry condition, long worked example, safety proof, properties (fairness FIFO by timestamp), performance 3(n-1)
3. **Ricart-Agrawala** — deferred replies, implementation, example, 2(n-1) messages, comparison with Lamport
4. **Coordinator-based** — centralised algorithm, example, discussion (single point of failure, 3 messages)
5. **Token ring** — logical ring, token circulation, example, discussion (token loss, idle traffic)
6. **Quorum-based** — voting sets, intersection property, example, WARNING slide (deadlock / failure assumptions) - read carefully
7. **Comparison** — table: messages/entry, delay, failure tolerance, fairness, bottleneck
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module box for mutual exclusion
- algorithm listings for each protocol in course notation
- message-sequence worked examples for Lamport and Ricart-Agrawala on the same scenario so the reader can compare
- comparison table

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: Lamport algorithm, 3 processes, step by step (several snapshots with queues)
- [x] TikZ: Ricart-Agrawala same scenario
- [x] TikZ: token ring and quorum structure (grid quorums)

## Beyond the slides (the notes must be more complete than the lectures)

- Derive minimal quorum size ~ sqrt(n) for grid quorums
- Prove Ricart-Agrawala safety
- Discuss starvation/deadlock for quorum-based and how Maekawa's idea is used
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Run the algorithm on a scenario, count messages, discuss failures.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- EX2 Ex4 (crash-tolerant coordinator-based mutex with P: understand the given solution; then adapt Ricart-Agrawala and token ring)
- Simulate Lamport for 3 processes requesting concurrently
- Same for Ricart-Agrawala
- Message counts for n=10
- Which algorithm survives a crash of one process? Justify
- Design quorums for n=9

## Cross-references

Forward/backward links to: ch05, ch07

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L05` p16 — Distributed Mutual
- [x] `L05` p17 — The Mutual Exclusion Problem
- [x] `L05` p18 — System Model
- [x] `L05` p19 — The Mutual Exclusion abstraction
- [x] `L05` p20 — Different Approaches to
- [x] `L05` p21 — Timestamp-based algorithm: Lamport’s Distributed
- [x] `L05` p22-23 — Lamport’s algorithm: implementation
- [x] `L05` p24-29 — Lamport’s algorithm: example
- [x] `L05` p30 — Lamport’s algorithm: safety proof
- [x] `L05` p31 — Lamport’s algorithm: properties
- [x] `L05` p32 — Lamport’s algorithm: performances
- [x] `L05` p33 — Ricart-Agrawala’s algorithm: implementation
- [x] `L05` p34-46 — Ricart-Agrawala’s algorithm: example
- [x] `L06` p1 — Dependable Distributed Systems
- [x] `L06` p2 — Recap - The Mutual Exclusion
- [x] `L06` p3 — Recap - System Model
- [x] `L06` p4 — Recap - The Mutual Exclusion
- [x] `L06` p5 — Recap - Different Approaches to
- [x] `L06` p6 — Coordinator-based Distributed
- [x] `L06` p7-15 — Example
- [x] `L06` p16 — Example ok()
- [x] `L06` p17 — Discussion
- [x] `L06` p18-23 — Token-based Algorithm on Logical Ring
- [x] `L06` p24 — Token-based Algorithm on Logical
- [x] `L06` p25 — Discussion
- [x] `L06` p26-28 — Quorum-based Algorithm –
- [x] `L06` p29-30 — Example
- [x] `L06` p31 — WARNING!
- [x] `L06` p32 — Reference
- [x] `EX2` (Lecture 10 - Exercise sheet 2) — every exercise assigned to this chapter above (pages 3-5)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan: sec1 problem (ME module ME1-ME3, fairness def, metrics, taxonomy); sec2 Lamport (alg, walk-through, slide scenario traced with clocks, safety proof needing FIFO, liveness/fairness, 3(n-1)); sec3 Ricart-Agrawala (alg, trace on concurrent-request scenario, safety proof by cases, 2(n-1), comparison table); sec4 coordinator; sec5 token ring; sec6 Maekawa (alg, safety, grid sets, K bound, deadlock warning); sec7 comparison table. Exercises incl. EX2 Ex4 solved for coordinator (given), RA/Lamport and token ring (own design).
- SLIDE ERRORS/AMBIGUITIES: (1) L05 p23 entry condition says ack from 'any other process'; correct is from every other process. (2) Lamport proof on slides is only a sketch; full proof added, requires FIFO channels (not stated on slides). (3) L06 p28 says |Vi| ~ 2 sqrt(N); exact grid size is 2 sqrt(N)-1 (slide p30 example says 'approx 6' for N=9 but lists 5 members). (4) L06 p27 Maekawa code sends only to Vi\{pi} and waits |Vi|-1 acks, ignoring own vote: unsafe (counter-example with n=4 in a remark); the book counts the own vote (textbook version). (5) L06 p17 says release 'is the delay between two accesses'; the synchronisation delay is REL + GRANT = 2 transmissions. (6) The slides' bound K~sqrt(N) is derived properly: n<=K^2-K+1.
- EX2 Ex4: coordinator solution explained; noticed a possible race (Release sent to crashed coordinator after CHECK_CS ack) and a hardening suggestion, flagged as beyond the sheet. RA and token-ring adaptations are my own design (token ring uses ack-based passing and a freeze census), argued correct under a perfect failure detector.
- Beyond the course: projective planes remark; deadlock-free Maekawa variants (no details). Lamport example uses the lecture's scenario, RA the lecture's concurrent scenario; both also simulated for 3 concurrent requests in exercises.
- Forward refs used: ch:ordered_broadcast, ch:cap_and_consistency (ch05), ch:failure_detectors_and_leader_election.

### Review 2026-11-13
Sources re-read (L05 p16-46 images, L06 p17-31 images, EX2 p3-5). Verified: ME module vs slide p19; Lamport entry rule, timestamps of the slide example (1;4,5;6;9,10;11 / p3: 2,3,6,7,8,9,10) match; safety proof valid (needs FIFO, stated); RA rule/test matches slide p33 and example p34-46 (8 messages); coordinator/token code matches L06; Maekawa grid sets, K bound derivation (n<=K^2-K+1), message counts, deadlock scenarios (figure and exe:ch06-maekawa-dl) correct; Ex lamport-sim 18 msgs, ra-sim 12 msgs, counts (27,18,3,9,12,18,270,180) recomputed. Lint 0/0; private build clean.
- Maekawa own-vote claim: CONFIRMED. L06 p27 code sends REQ to V_i\{p_i} and waits |V_i|-1 ACKs; with V1={1,2,3}, V2={1,2,4} (slide p29 sets) p1 and p2 (state wanted, voted=false) vote for each other, p3/p4 vote for p1/p2: both collect |V|-1=2 votes and enter. Remark in the book is right; keep.
- EX2 Ex4: the given leader-based solution (p3-5) matches the book's description (transition flag, CHECK_CS/ACK/NACK, correct subset of NACK). The race noted by the writer (holder releases to the crashed coordinator after the new coordinator's census ACK, new coordinator keeps current=p_j forever) is real; hardening suggestion is sound. RA and token-ring adaptations are the writer's own design (not in the sheet): reasonable and argued under a perfect failure detector; token-ring census/ack design is plausible but not formally airtight (ack loss while frozen); acceptable as flagged own design. Lamport adaptation sketched.
- WARN (fixed) T/F 9 "idle token ring needs on average fewer messages than coordinator" is not true or false in general (depends on n: average (n-1)/2 vs 3). Restated for n=10 / "never more than 3 messages" (False: up to 9 hops) and answer rewritten.
- WARN (fixed) token-ring response time in the comparison table was "0 to n-1" while the discussion/slide say 0 to n (requester just forwarded the token: full turn of n transmissions). Table now "0 to n". (Synchronisation delay "1 to n-1" holds for a different next requester; it is n if the same process requests again; left as is.)
- NIT (fixed) three prose mentions of "the lecture" replaced by "the course".
- SLIDE notes confirmed: L05 p23 'ack from any other process' (should be every); L06 p29-30 say |V|~6 for N=9 but sets have 5 members, N=4 sets have 3 (2*sqrt(4)=4); L06 p17 says release message is the delay between accesses (sync delay is REL+GRANT).
- Status set to reviewed.
