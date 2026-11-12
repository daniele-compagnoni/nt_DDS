# Chapter 10 — Paxos

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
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

- [ ] TikZ: messages of Phase 1 and Phase 2 with 3 acceptors (several variants)
- [ ] TikZ: dueling proposers livelock
- [ ] TikZ: quorum intersection Venn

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

- [ ] `L12` p3 — Paxos
- [ ] `L12` p4 — Paxos – recap about properties
- [ ] `L12` p5 — Paxos – System model and basic
- [ ] `L12` p6 — Paxos - Actors
- [ ] `L12` p7-18 — Paxos: choosing a value
- [ ] `L12` p19 — Paxos: how to ensure to choose a
- [ ] `L12` p20-21 — Paxos: learning about proposed
- [ ] `L12` p22 — Paxos
- [ ] `L12` p23 — Paxos: Phase 1
- [ ] `L12` p24 — Paxos
- [ ] `L12` p25 — Paxos: Phase 1
- [ ] `L12` p26 — Paxos
- [ ] `L12` p27 — Paxos: Phase 1
- [ ] `L12` p28 — Paxos
- [ ] `L12` p29 — Paxos: Phase 2
- [ ] `L12` p30-31 — Paxos
- [ ] `L12` p32 — Paxos: Phase 2
- [ ] `L12` p33 — Paxos
- [ ] `L12` p34 — Paxos: liveness
- [ ] `L12` p35-36 — Paxos
- [ ] `L12` p37 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
