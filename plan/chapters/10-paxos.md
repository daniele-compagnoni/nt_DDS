# Chapter 10 — Paxos

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch10_paxos.tex`
- **Part 3:** Agreement among Crash-Prone Processes
- **Prerequisites (read their text first):** ch09
- **Target size:** ~15 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 35 lecture slides/pages. Fewer than 9 is almost certainly incomplete; more than 23 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L12` pages/slides **3-37** — Paxos: roles, choosing a value, two phases, liveness *(file: `material/DDS-Lecture12-2025-2026.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Describe Paxos roles (proposer, acceptor, learner), system model and safety/liveness properties
- Derive the protocol from the requirement 'choose at most one value' (P1-P2 invariants step by step as on the slides)
- Execute Phase 1 (prepare/promise) and Phase 2 (accept/accepted) on examples, including dueling proposers
- Explain why Paxos is safe always and live only with a stable leader (Omega)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Setting and properties** — system model, actors, safety (only proposed value chosen, only one chosen, learners learn only chosen), liveness
2. **Choosing a value: derivation** — single acceptor fails; majority quorums; accept first proposal? no; proposal numbers; invariants P2, P2a, P2b, P2c; why prepare is needed
3. **Learning the chosen value** — distinguished learner(s), acceptor reporting, sets of learners
4. **The protocol** — Phase 1a/1b, Phase 2a/2b, acceptor state (promised, accepted), message formats, full pseudocode
5. **Worked executions** — happy path; competing proposers; proposer failure; value constraint after prepare (higher-numbered accepted value must be proposed)
6. **Liveness** — livelock of dueling proposers; leader election via Omega; timeouts
7. **From Paxos to Multi-Paxos / state machine replication** — one paragraph, flagged as beyond the slides; connection to ch11/ch12
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module box: Paxos consensus properties
- proposer/acceptor/learner pseudocode
- proof of safety (the key invariant) written carefully
- worked example tables of acceptor state per step

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: messages of Phase 1 and Phase 2 with 3 acceptors (several variants)
- [x] TikZ: dueling proposers livelock
- [x] TikZ: quorum intersection Venn

## Beyond the slides (the notes must be more complete than the lectures)

- Rigorous safety proof via quorum intersection
- Why 2 phases are necessary; counterexample with one phase
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Be able to execute Paxos on a scenario and justify safety/liveness.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Trace Paxos with 2 proposers, 5 acceptors
- Which value is chosen if ... ?
- What if an acceptor forgets its state (crash-recovery)?
- Prove: two different values cannot both be chosen

## Cross-references

Forward/backward links to: ch09, ch07, ch11

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L12` p3 — Paxos
- [x] `L12` p4 — Paxos – recap about properties
- [x] `L12` p5 — Paxos – System model and basic
- [x] `L12` p6 — Paxos - Actors
- [x] `L12` p7-18 — Paxos: choosing a value
- [x] `L12` p19 — Paxos: how to ensure to choose a
- [x] `L12` p20-21 — Paxos: learning about proposed
- [x] `L12` p22 — Paxos
- [x] `L12` p23 — Paxos: Phase 1
- [x] `L12` p24 — Paxos
- [x] `L12` p25 — Paxos: Phase 1
- [x] `L12` p26 — Paxos
- [x] `L12` p27 — Paxos: Phase 1
- [x] `L12` p28 — Paxos
- [x] `L12` p29 — Paxos: Phase 2
- [x] `L12` p30-31 — Paxos
- [x] `L12` p32 — Paxos: Phase 2
- [x] `L12` p33 — Paxos
- [x] `L12` p34 — Paxos: liveness
- [x] `L12` p35-36 — Paxos
- [x] `L12` p37 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: 1 setting (model, roles, module S1-S3/L1, comparison table); 2 derivation (single acceptor, quorum intersection thm, P1, proposal numbers/P2, P2a, P2b, P2c, proof P2c=>P2b, why prepare; one-phase counterexample); 3 learning; 4 protocol (message table, acceptor state, proposer/acceptor/learner algorithms, line-by-line, cost); 5 executions (happy path, value constraint with 5 acceptors and state table, overridden unchosen value, many acks, proposer failures); 6 safety proof (monotonicity lemma, P2c maintained, theorem); 7 liveness (livelock table/figure, Omega, stable-leader theorem); 8 Multi-Paxos (Beyond).
- Slide ambiguities: slides name both the proposer request and the acceptor-to-learner message (ACCEPT, n, v); the book uses ACCEPTED for the latter. Slide says proposer sends prepare to a majority; book sends to all and waits for a majority. Slide 24 "highest number less than n accepted": shown to be automatic since accN <= promised < n. Slide 26 NACK when n lower than answered prepare; equal n handled as refusal (n > promised strict) -- numbers are unique so equality only by duplicates. Slide 35 "2-phase commit becoming 3-phase when leader fails" kept as an informal analogy (remark). Slide 33 run example (7 processes) summarised in Example 'Many acks'. Slide 36 (Google lock server, ZooKeeper) included in the Beyond remark, attributed as on the slide.
- Extras: proof of P2c=>P2b, safety theorem, liveness theorem sketch, one-phase and no-stable-storage counterexamples, quorum sizes, comparison tables, Multi-Paxos paragraph (flagged Beyond).
- Doubts: liveness theorem is a proof sketch (timing assumptions informal). Exercise 'Which value is chosen' (b) asks to recognise an unreachable state.
- Cross-chapter: references ch:replication, ch:ordered_broadcast, ch09 labels sec:ch09-circumvent, mod:consensus (exist after ch09 written).


### Review 2026-11-13
Sources re-read (L12 3-37 text + page images of 3-8, 15-26; 27-37 via digest); linter 0/0; private build clean. Bib entries lamport2001paxos and lamport1998parttime verified. Derivation P1/P2/P2a/P2b/P2c, proof P2c=>P2b, protocol, safety theorem, livelock table vs figure, exercise solutions recomputed.
- FIXED (ERROR): Ex. "Which value is chosen" (c) listed only 3 acks for 7 acceptors (not a majority, needs 4); added a_7: bottom.
- FIXED (WARN): proposer Ack handler did not check that the ack belongs to the current prepare number (stale acks of an older round could be mixed); handler now matches Ack,m,.. with m = n.
- FIXED (WARN): the "ask then tell" intuition box sat under P1 where it was out of context; moved to after the prepare-phase derivation.
- WARN (not changed): liveness theorem is a sketch (timing informal), as logged. S1-S3 names are the book's (slides list the three properties unnumbered): fine.
