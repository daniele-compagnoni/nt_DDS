# Chapter 21 — Proof of Work and Nakamoto Consensus

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch21_proof_of_work_and_nakamoto_consensus.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch09, ch20
- **Target size:** ~23 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 73 lecture slides/pages. Fewer than 17 is almost certainly incomplete; more than 31 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B03` pages/slides **40-96** — consensus in blockchain: forks, longest chain, difficulty, PoW, attacks, incentives, sustainability, scalability *(file: `material/DDS-3-Consensus.pptx`)*
- `B03S` pages/slides **1-16** — safety and liveness of Bitcoin (Nakamoto analysis) *(file: `material/DDS-3.5-Safety&Liveness_Bitcoin.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain why classical consensus does not directly apply and what Nakamoto consensus achieves
- Describe PoW as leader election by computational puzzle; fork creation and resolution (longest chain)
- Explain difficulty adjustment, timeouts, network partitions, 51% attack, selfish/other attacks at slide level
- Discuss incentives, mining pools, sustainability, scalability and the trilemma
- Explain finality, safety and liveness in Bitcoin (Poisson mining, tailgaters, loners) and the intuition of the Nakamoto analysis

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Consensus in a blockchain** — what must be agreed, why not a random election, simplest consensus, single proposer works, simultaneous proposals -> forks
2. **Fork resolution** — longest chain, how much time (timeouts), adjusting difficulty, network partitions
3. **Proof of work** — computational power as scarce resource, leader election, the puzzle, reversing hashes, why it works; validation rules; the longest chain wins
4. **Attacks and security** — what if a computer cheats, 51% attack, discussion
5. **Incentives and ecosystem** — why miners participate, community work, sustainability, concentration of mining pools, scalability, empty blocks, trilemma
6. **Safety and liveness of Bitcoin** — finality definition, assumptions of Nakamoto consensus, mining as Poisson process, tailgaters, loners, adversary bound, links to the paper
7. **Comparison with classical consensus** — table: Paxos/PBFT vs Nakamoto (membership, finality, fault bound, throughput)
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- definition boxes: fork, finality, confirmation, difficulty
- probability calculations as given in B03S with all steps spelled out
- comparison table
- argument: why longest chain gives eventual agreement

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: forks and longest-chain resolution
- [ ] TikZ: block arrival as Poisson process with tailgaters/loners
- [ ] TikZ: 51% double-spend race
- [ ] extract: mining-concentration charts (B03 s86-89) only if text-readable

## Beyond the slides (the notes must be more complete than the lectures)

- Confirmation-probability table (Nakamoto's attacker catch-up probability): include formula only if on slides, else flag as optional
- Relate to FLP (probabilistic termination)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Explain PoW and fork resolution; discuss security/liveness; compare with PBFT.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Why can two miners find a block at the same time? What happens?
- Explain the 51% attack
- How is difficulty adjusted and why?
- Safety vs liveness in Bitcoin

## Cross-references

Forward/backward links to: ch09, ch17, ch22

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `B03` s40 — What is consensus in blockchain?
- [ ] `B03` s41 — Why not a random election
- [ ] `B03` s42 — Simplest consensus algorithm
- [ ] `B03` s43-45 — Simplest
- [ ] `B03` s46 — Works if a single node make the proposal
- [ ] `B03` s47-48 — If “simultaneous” proposals → fork!
- [ ] `B03` s49-51 — fork resolution
- [ ] `B03` s52 — Instead of every node agreeing on a value, all the nodes agree on the probabilit
- [ ] `B03` s53 — However
- [ ] `B03` s54 — Solution
- [ ] `B03` s55-57 — fork resolution: longest chain
- [ ] `B03` s58-60 — How much time ? Choosing a timeout
- [ ] `B03` s61 — How to adjust difficulty
- [ ] `B03` s62 — Network Partitions
- [ ] `B03` s63-64 — Network Paritions
- [ ] `B03` s65-66 — What if a computer cheats
- [ ] `B03` s67 — computational power is a scarce resource
- [ ] `B03` s68 — Leader election
- [ ] `B03` s69 — A nice resource
- [ ] `B03` s70 — The puzzle
- [ ] `B03` s71 — Do we trust in something?
- [ ] `B03` s72 — Can we reverse hashes?
- [ ] `B03` s73 — Ipse dixit
- [ ] `B03` s74 — Discussion
- [ ] `B03` s75 — Reach an agreement (i.e. consensus) on the candidate block (i.e. the proposal ma
- [ ] `B03` s76 — BITCOIN transaction validation rules
- [ ] `B03` s77 — 2. The longest chain win
- [ ] `B03` s78 — 51% attack
- [ ] `B03` s79-82 — (untitled / figure only)
- [ ] `B03` s83 — Why should miners participate?
- [ ] `B03` s84 — A lot of work by the community, most of which apparently lost!
- [ ] `B03` s85 — Sustainability
- [ ] `B03` s86 — https://ccaf.io/cbeci/index
- [ ] `B03` s87 — Concentration of mining pools
- [ ] `B03` s88 — https://ccaf.io/cbnsi/cbeci/mining_map
- [ ] `B03` s89 — https://mempool.space/graphs/mining/pools#1y
- [ ] `B03` s90 — (untitled / figure only)
- [ ] `B03` s91 — Scalability
- [ ] `B03` s92 — Source: Seibold and Samman 2016, fig. 2
- [ ] `B03` s93 — What happens if no transactions are proposed for a long time? … namely, what if 
- [ ] `B03` s94 — https://bitcoin.org/bitcoin.pdf
- [ ] `B03` s95 — Blockchain Trilemma
- [ ] `B03` s96 — https://images.prismic.io/algorandcom/69339ed2-4e64-453c-86df-e96cfa9e41e8_block
- [ ] `B03S` s1 — Safety and Liveness of Bitcoin … and their relationship with dependability
- [ ] `B03S` s2 — Dependability in Distributed Systems
- [ ] `B03S` s3 — Dependability Evaluation
- [ ] `B03S` s4 — Liveness and Security in Blockchain
- [ ] `B03S` s5 — Distributed Systems Dependability
- [ ] `B03S` s6 — Finality: the guarantee that a transaction cannot be reversed.
- [ ] `B03S` s7 — https://decentralizedthoughts.github.io/2019-11-29-Analysis-Nakamoto/
- [ ] `B03S` s8 — Proof IntuitionAssumptions - Nakamoto consensus
- [ ] `B03S` s9 — Mining as a Poisson Process
- [ ] `B03S` s10 — Tailgaters ⏹
- [ ] `B03S` s11 — What fraction of honest blocks are tailgaters vs. non-tailgaters?
- [ ] `B03S` s12 — Looners ⏹
- [ ] `B03S` s13 — The adversary does not mines more blocks than honest nodes mine loners
- [ ] `B03S` s14 — (untitled / figure only)
- [ ] `B03S` s15 — https://arxiv.org/pdf/2203.06357
- [ ] `B03S` s16 — Nakamoto Analysis

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
