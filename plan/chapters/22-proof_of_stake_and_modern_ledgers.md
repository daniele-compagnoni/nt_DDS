# Chapter 22 — Proof of Stake, Algorand and DAG-Based Ledgers

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch22_proof_of_stake_and_modern_ledgers.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch21, ch17
- **Target size:** ~21 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 67 lecture slides/pages. Fewer than 15 is almost certainly incomplete; more than 29 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B03` pages/slides **105-183** — PoS concepts, Ethereum beacon chain, VRF, Algorand, IOTA tangle, technology choice *(file: `material/3. Consensus.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: slots/epochs/committees
- [x] TikZ: Tangle DAG with tips and cumulative weight
- [x] TikZ: Algorand committee selection pipeline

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

- [x] `B03` s97 — A cryptographic proof
- [x] `B03` s98 — PoS Key concepts
- [x] `B03` s99 — (untitled / figure only)
- [x] `B03` s100 — POW
- [x] `B03` s101 — (untitled / figure only)
- [x] `B03` s102 — Beacon Chain: Slots and Epochs
- [x] `B03` s103 — Roles: POW Miners → PoS Validators
- [x] `B03` s104 — Committees
- [x] `B03` s105 — Randomness
- [x] `B03` s106 — From Pow to PoS
- [x] `B03` s107 — The “essence” of PoW
- [x] `B03` s108 — From Pow to PoS: eliminate the nonce
- [x] `B03` s109 — From Pow to PoS: eliminate the merkle root
- [x] `B03` s110 — From Pow to PoS: add a timestamp ts to avoid stalls
- [x] `B03` s111 — Wait a moment … no Merkle root?
- [x] `B03` s112 — How to ensure that the blockchain is tamper-resistant?
- [x] `B03` s113 — What if the adversary corrupt all honest nodes?
- [x] `B03` s114 — Winners are known in advance!
- [x] `B03` s115 — Verifiable Random Functions (VRFs)
- [x] `B03` s116 — VRF
- [x] `B03` s117 — Nothing at Stake (NaS)
- [x] `B03` s118 — Could a different attack succeed with even smaller adversarial hash power?
- [x] `B03` s119 — Remember
- [x] `B03` s120 — Key Idea: convert permissioned BFT to permissionless
- [x] `B03` s121 — Randomly select
- [x] `B03` s122 — However, it is difficult to elect a fixed committee size in a distributed verifi
- [x] `B03` s123 — Simple Committee Selection
- [x] `B03` s124 — Algorand Committee Selection
- [x] `B03` s125 — Algorand Protocol: concept
- [x] `B03` s126 — Efficient Byzantine agreement on a bit (0,1)
- [x] `B03` s127 — Analysis
- [x] `B03` s128 — Termination
- [x] `B03` s129 — Implementing the common coin c
- [x] `B03` s130-131 — Algorand Network Architecture
- [x] `B03` s132 — https://algorand.foundation/faq
- [x] `B03` s133 — Algorand Specifications
- [x] `B03` s134 — https://people.csail.mit.edu/nickolai/papers/gilad-algorand-eprint.pdf
- [x] `B03` s135 — Blockchain
- [x] `B03` s136 — https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=9907014
- [x] `B03` s137 — IOTA
- [x] `B03` s138 — https://blog.iota.org/the-tangle-an-illustrated-introduction-4d5eae6fe8d4/
- [x] `B03` s139 — TANGLE: a DAG
- [x] `B03` s140 — Essentially, a transaction votes on the validity of the transactions it is attac
- [x] `B03` s141 — TANGLE: a DAG
- [x] `B03` s142 — Simple example: Random choice of tips
- [x] `B03` s143 — Avoid lazy tips
- [x] `B03` s144 — More advanced tip selection: Unweighted Random Walk
- [x] `B03` s145 — Bias our random walk, so we are less likely to choose lazy tips
- [x] `B03` s146 — Discouraging lacy behaviors?
- [x] `B03` s147 — Why it works?
- [x] `B03` s148 — Do we need randomness?
- [x] `B03` s149 — Risk
- [x] `B03` s150 — A bias α
- [x] `B03` s151 — Double spending
- [x] `B03` s152 — Confirmation confidence
- [x] `B03` s153 — Once Alice’s transaction reaches some very high confidence threshold, say 95%, i
- [x] `B03` s154 — Attack
- [x] `B03` s155 — PoW as Antispam
- [x] `B03` s156 — The Coordinator
- [x] `B03` s157 — Replacing the Coordinator with a Validator Committee
- [x] `B03` s158 — Blockchain technologies
- [x] `B03` s159 — To what extent permissioned/private blockchain are different from distributed da
- [x] `B03` s160 — Do you need consensus
- [x] `B03` s161 — Blockchain Trilemma
- [x] `B03` s162 — The need of a strategic plan
- [x] `B03` s163 — A rich decentralized ecosystem

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline followed the brief skeleton: PoS/beacon chain; PoW->PoS derivation (eqs. 1.1-1.4); VRF + nothing at stake; Algorand (committee statistics, BA* bit agreement A/B/C, common coin, network); Tangle; choosing a technology; end matter.
- Slide errors/ambiguities: (1) B03 s129 says coin gives prob 1/3 (not 1/2): used, derived as 2/3*1/2. (2) s126 shows only the core step; the three-step loop (defaults 0/1/coin, output in steps 1 and 2) is read from the flowchart of s128 and property C proved. (3) s122 axis label 'X > 2E[N]/3 && X+2Y < 4E[N]/3' interpreted as liveness/safety; derivation of safety condition added; probabilities recomputed with Poisson model (h=0.7) and binomial table recomputed. (4) s117 'e*beta*lambda' depth speed stated by the lecture; derivation only sketched (flagged Beyond). (5) s106 notes: material after 'dynamic stake with s-truncation' is bonus; not covered.
- Extras added: slashing remark, tip-selection exponential formula (Beyond), Algorand weighted sub-users (Beyond), halted-player subtlety, worked examples (lottery stalls, BA run n=7, walks 7/18 vs 5/51), comparison table.
- Omitted deliberately: URL-only slides (s132 FAQ quoted in substance, s134 paper title only), market-cap table s100 and Merge timeline s101 (used only for 'finality enabled' and 99.95% energy figure in exercise solution), s163 logo collage.
- Exercises: removed two drafted numeric ones (stall, choose-technology) to respect size; chapter is ~29 pages incl. ~9 of end matter (slightly above target; trim if desired).
- Not verified: 'one in a trillion' committee claim is quoted from slide s104, not recomputed.

### Review 2026-11-13
Independent review (sources B03 s97-163 re-read; numbers recomputed in Python). Result: no ERROR found.
- Verified: binomial table (0.608/0.779/0.989); Poisson curve values (0.314, 0.526, 0.679, 0.823, 0.943, 0.988 -> text 0.31..0.99 OK); 1/(1+e)=26.894%; Tangle weights [10,9,8,6,5,4,3,2,1,1]; walk probabilities 7/18 and 5/51 (=25/255) and 46/51; BA analysis (A,B,C) and n=7,t=2 trace (h1 sees 5 zeros; others see 3 zeros/4 ones, default 0); common-coin 2/3*1/2=1/3; exe:ch22-coin 69 and 41 iterations; exe:ch22-nas numbers (0.680 vs 0.75; 0.815 vs 0.70).
- Agent-derived claims: Algorand safety condition X+2Y<4E[N]/3 is a reasonable derivation but is the chapter's reading of the plot's axis label; now labelled "derived here". Factor-e remark is correctly flagged Beyond the course (depth of a branching random walk grows at e times the rate: correct). Tip-selection exp(-alpha(...)) formula flagged Beyond: OK. Slashing: the slide s99 does show "slashed", so the first mention is course-supported; the remark only covers precise conditions: OK.
- WARN: chapter is ~29 pp vs 21 target (limit 29). No clear padding removed (all sections map to coverage items; end matter ~9 pp); consider cutting 3-4 review questions / the "Counting the beacon-chain time scales" example if the book must shrink.
- WARN: "a validator belongs to exactly one committee per epoch / 225 attestations per day" (ex:pos-time) is not on the slides (true for Ethereum but unflagged); "1 in a trillion" is quoted from s104, not recomputed (already logged).
- NIT: exe:ch22-trace (b) concludes with "(B) only promises ... at end of the third step"; (B) is per core step with the coin; harmless.
- Lint 0/0. No "slide" mentions in prose. Status set to reviewed.

## Material update 26/11/2026 (new PDF `3. Consensus.pdf`; the coverage list and log above use the OLD slide numbers)

- [x] p113 fork choice by stake-weighted votes; p114 checkpoints and supermajority link
- [x] p116-117 32 ETH barrier, liquid staking (Lido), concentration
- [x] p139-143 common coin properties; STRONG_0 / STRONG_1 / FALLBACK; why 2t+1; properties (A), (B)
- [x] p144-147 coin implementation and analysis (marked bonus)
- [x] p148-153 two-layer architecture, concentration, trade-off with Bitcoin
- [x] p155-156 DAG projects; p163 walk steps; p173 transaction approval pipeline

Log:
- The new deck drops the three-step termination loop and property (C): kept, labelled Beyond the course. Also dropped: the one-in-a-trillion bound and the 1600 non-relay figure (first relabelled, second removed).
- Slide errors: p142 "STRONG_1 or STRONG_2" should be STRONG_0 or STRONG_1. p146 "property B holds with prob. 1/3" in the Byzantine case is loose: 1/3 is the overall bound 2/3*1/2. p147 says any Byzantine player with a smaller hash is "impossible": it is not; the book only argues the case where the global minimum is honest.
- Added beyond the material: quorum-intersection argument, supermajority count, justification/finalisation remark (Casper FFG).
- Table of DAG projects is reproduced from p155 and not independently verified.
- Chapter length grew past the target size.

### Review 2026-11-26 (new PDF, B03 pages 105-183 re-read as page images)
Binomial, Poisson, supermajority, liquid-staking and coin numbers recomputed/checked: OK. New T/F 13-15, exe:ch22-finality and its solution: OK.

Found and fixed in this session:
- ERROR omission p118/p153: placement of PoW, PoS, Algorand in the trilemma (added text and fig:ch22-trilemma).
- ERROR omission p128: VRF as sign-then-hash with its two verification checks (added paragraph and fig:ch22-vrf).
- ERROR the course's core step had no trace; the only worked run and the only trace exercise used the extended three-step loop (labelled Beyond). Added ex:core-step, exe:ch22-core with solution, relabelled ex:ba-run and exe:ch22-trace.
- WARN review question/answer 10 still asked for property (C); T/F answer 8 relied on it.
- WARN lemma (B): "probability 1/2" is "at least 1/2".
- WARN omissions: relay operators and decentralisation plan (p149), BA* name (p151), MCMC (p163/p173), obligation to approve two *tips* (p159), recent-versus-old attachment of tip 16 (p167), Lambda = lambda h example (p164).
- WARN old-deck relay details (checks, connectivity) were not labelled as coming from the earlier material.
- WARN fig:ch22-tangle: edge 8->1 ran through node 2 (node 8 moved). RANDAO unpredictability claim was too strong (softened).
- NIT "lecture" wording removed from the prose.

Remaining:
- WARN length about 32 pp against a 21-page target (limit 29). Candidate cut: the extended loop (alg:ch22-ba, lemma C, ex:ba-run, exe:ch22-trace), which is no longer course material.
- WARN appendix C lists alg:ch22-ba as the binary agreement without saying it is beyond the current material (file not edited here).
- NIT not reproduced: BFT message-complexity table (p132), walk percentages 48/4/48 (p170).
- Source errors: p175 "payment to Charlie" should be "to Bob"; p143 "cases 1 and 2 are the only possibilities" omits the case where nobody fires a strong rule (covered in the proof); p146 a Byzantine leader cannot choose its VRF value freely, only whom to send it to; p177 text says milestones every two minutes, its screenshot says every 10 seconds.
- Grey build (make print) not run.

