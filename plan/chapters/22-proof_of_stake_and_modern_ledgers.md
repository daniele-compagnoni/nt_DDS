# Chapter 22 — Proof of Stake, Algorand and DAG-Based Ledgers

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch22_proof_of_stake_and_modern_ledgers.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch21, ch17
- **Target size:** ~21 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 67 lecture slides/pages. Fewer than 15 is almost certainly incomplete; more than 29 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B03` pages/slides **97-163** — PoS concepts, Ethereum beacon chain, VRF, Algorand, IOTA tangle, technology choice *(file: `material/DDS-3-Consensus.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain PoS key concepts, roles (PoW miners -> PoS validators), slots, epochs, committees, randomness
- Show how a PoS block is obtained by transforming a PoW block (remove nonce, merkle root issues, add timestamp)
- Explain VRFs, nothing-at-stake and other attacks
- Describe Algorand: committee selection, BA* idea, common coin, network architecture
- Describe IOTA's Tangle: DAG, tip selection, double spending, confirmation confidence, coordinator
- Argue which technology fits which need (permissioned vs permissionless; do you need consensus?)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Proof of stake** — key concepts, beacon chain: slots and epochs, roles, committees, randomness
2. **From PoW to PoS** — the essence of PoW, eliminating nonce/merkle root, adding timestamp, how to ensure tamper-resistance, corrupt honest set, winners known in advance
3. **Verifiable random functions** — VRF definition and use; nothing at stake; other attacks
4. **Algorand** — key idea: permissioned BFT -> permissionless via random committees, committee selection, protocol concept, binary Byzantine agreement, analysis, termination, common coin, network architecture, specs
5. **DAG ledgers: IOTA Tangle** — DAG, voting by approval, tip selection (random, MCMC, bias alpha), lazy tips, double spending, confirmation confidence, attacks, PoW as antispam, coordinator and its replacement
6. **Choosing a technology** — permissioned/private blockchains, do you need consensus, trilemma revisited, strategic plan, ecosystem
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- comparison table: PoW vs PoS vs Algorand vs Tangle (leader selection, finality, energy, fault bound, attack surface)
- VRF definition box
- Algorand step-by-step description

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: slots/epochs/committees
- [ ] TikZ: Tangle DAG with tips and cumulative weight
- [ ] TikZ: Algorand committee selection pipeline

## Beyond the slides (the notes must be more complete than the lectures)

- Explain nothing-at-stake with a two-fork example
- Slashing (one line) if not on slides flagged as extra
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Compare consensus mechanisms; explain committees/VRF; explain Tangle.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Compare PoW and PoS for energy, finality, attacks
- Why are winners known in advance a problem and how do VRFs help?
- Explain how Algorand obtains BFT without fixed membership
- Tangle: which tips are lazy?

## Cross-references

Forward/backward links to: ch17, ch21

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `B03` s97 — A cryptographic proof
- [ ] `B03` s98 — PoS Key concepts
- [ ] `B03` s99 — (untitled / figure only)
- [ ] `B03` s100 — POW
- [ ] `B03` s101 — (untitled / figure only)
- [ ] `B03` s102 — Beacon Chain: Slots and Epochs
- [ ] `B03` s103 — Roles: POW Miners → PoS Validators
- [ ] `B03` s104 — Committees
- [ ] `B03` s105 — Randomness
- [ ] `B03` s106 — From Pow to PoS
- [ ] `B03` s107 — The “essence” of PoW
- [ ] `B03` s108 — From Pow to PoS: eliminate the nonce
- [ ] `B03` s109 — From Pow to PoS: eliminate the merkle root
- [ ] `B03` s110 — From Pow to PoS: add a timestamp ts to avoid stalls
- [ ] `B03` s111 — Wait a moment … no Merkle root?
- [ ] `B03` s112 — How to ensure that the blockchain is tamper-resistant?
- [ ] `B03` s113 — What if the adversary corrupt all honest nodes?
- [ ] `B03` s114 — Winners are known in advance!
- [ ] `B03` s115 — Verifiable Random Functions (VRFs)
- [ ] `B03` s116 — VRF
- [ ] `B03` s117 — Nothing at Stake (NaS)
- [ ] `B03` s118 — Could a different attack succeed with even smaller adversarial hash power?
- [ ] `B03` s119 — Remember
- [ ] `B03` s120 — Key Idea: convert permissioned BFT to permissionless
- [ ] `B03` s121 — Randomly select
- [ ] `B03` s122 — However, it is difficult to elect a fixed committee size in a distributed verifi
- [ ] `B03` s123 — Simple Committee Selection
- [ ] `B03` s124 — Algorand Committee Selection
- [ ] `B03` s125 — Algorand Protocol: concept
- [ ] `B03` s126 — Efficient Byzantine agreement on a bit (0,1)
- [ ] `B03` s127 — Analysis
- [ ] `B03` s128 — Termination
- [ ] `B03` s129 — Implementing the common coin c
- [ ] `B03` s130-131 — Algorand Network Architecture
- [ ] `B03` s132 — https://algorand.foundation/faq
- [ ] `B03` s133 — Algorand Specifications
- [ ] `B03` s134 — https://people.csail.mit.edu/nickolai/papers/gilad-algorand-eprint.pdf
- [ ] `B03` s135 — Blockchain
- [ ] `B03` s136 — https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=9907014
- [ ] `B03` s137 — IOTA
- [ ] `B03` s138 — https://blog.iota.org/the-tangle-an-illustrated-introduction-4d5eae6fe8d4/
- [ ] `B03` s139 — TANGLE: a DAG
- [ ] `B03` s140 — Essentially, a transaction votes on the validity of the transactions it is attac
- [ ] `B03` s141 — TANGLE: a DAG
- [ ] `B03` s142 — Simple example: Random choice of tips
- [ ] `B03` s143 — Avoid lazy tips
- [ ] `B03` s144 — More advanced tip selection: Unweighted Random Walk
- [ ] `B03` s145 — Bias our random walk, so we are less likely to choose lazy tips
- [ ] `B03` s146 — Discouraging lacy behaviors?
- [ ] `B03` s147 — Why it works?
- [ ] `B03` s148 — Do we need randomness?
- [ ] `B03` s149 — Risk
- [ ] `B03` s150 — A bias α
- [ ] `B03` s151 — Double spending
- [ ] `B03` s152 — Confirmation confidence
- [ ] `B03` s153 — Once Alice’s transaction reaches some very high confidence threshold, say 95%, i
- [ ] `B03` s154 — Attack
- [ ] `B03` s155 — PoW as Antispam
- [ ] `B03` s156 — The Coordinator
- [ ] `B03` s157 — Replacing the Coordinator with a Validator Committee
- [ ] `B03` s158 — Blockchain technologies
- [ ] `B03` s159 — To what extent permissioned/private blockchain are different from distributed da
- [ ] `B03` s160 — Do you need consensus
- [ ] `B03` s161 — Blockchain Trilemma
- [ ] `B03` s162 — The need of a strategic plan
- [ ] `B03` s163 — A rich decentralized ecosystem

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
