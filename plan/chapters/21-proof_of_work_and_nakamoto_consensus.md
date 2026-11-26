# Chapter 21 — Proof of Work and Nakamoto Consensus

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch21_proof_of_work_and_nakamoto_consensus.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch09, ch20
- **Target size:** ~23 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 73 lecture slides/pages. Fewer than 17 is almost certainly incomplete; more than 31 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B03` pages/slides **43-104** — consensus in blockchain: forks, longest chain, difficulty, PoW, attacks, incentives, sustainability, scalability *(file: `material/3. Consensus.pdf`)*
- `B03S` pages/slides **1-17** — safety and liveness of Bitcoin (Nakamoto analysis) *(file: `material/3.5 Safety and Liveness of Bitcoin.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: forks and longest-chain resolution
- [x] TikZ: block arrival as Poisson process with tailgaters/loners
- [x] TikZ: 51% double-spend race
- [x] extract: mining-concentration charts (B03 s86-89) only if text-readable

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

- [x] `B03` s40 — What is consensus in blockchain?
- [x] `B03` s41 — Why not a random election
- [x] `B03` s42 — Simplest consensus algorithm
- [x] `B03` s43-45 — Simplest
- [x] `B03` s46 — Works if a single node make the proposal
- [x] `B03` s47-48 — If “simultaneous” proposals → fork!
- [x] `B03` s49-51 — fork resolution
- [x] `B03` s52 — Instead of every node agreeing on a value, all the nodes agree on the probabilit
- [x] `B03` s53 — However
- [x] `B03` s54 — Solution
- [x] `B03` s55-57 — fork resolution: longest chain
- [x] `B03` s58-60 — How much time ? Choosing a timeout
- [x] `B03` s61 — How to adjust difficulty
- [x] `B03` s62 — Network Partitions
- [x] `B03` s63-64 — Network Paritions
- [x] `B03` s65-66 — What if a computer cheats
- [x] `B03` s67 — computational power is a scarce resource
- [x] `B03` s68 — Leader election
- [x] `B03` s69 — A nice resource
- [x] `B03` s70 — The puzzle
- [x] `B03` s71 — Do we trust in something?
- [x] `B03` s72 — Can we reverse hashes?
- [x] `B03` s73 — Ipse dixit
- [x] `B03` s74 — Discussion
- [x] `B03` s75 — Reach an agreement (i.e. consensus) on the candidate block (i.e. the proposal ma
- [x] `B03` s76 — BITCOIN transaction validation rules
- [x] `B03` s77 — 2. The longest chain win
- [x] `B03` s78 — 51% attack
- [x] `B03` s79-82 — (untitled / figure only)
- [x] `B03` s83 — Why should miners participate?
- [x] `B03` s84 — A lot of work by the community, most of which apparently lost!
- [x] `B03` s85 — Sustainability
- [x] `B03` s86 — https://ccaf.io/cbeci/index
- [x] `B03` s87 — Concentration of mining pools
- [x] `B03` s88 — https://ccaf.io/cbnsi/cbeci/mining_map
- [x] `B03` s89 — https://mempool.space/graphs/mining/pools#1y
- [x] `B03` s90 — (untitled / figure only)
- [x] `B03` s91 — Scalability
- [x] `B03` s92 — Source: Seibold and Samman 2016, fig. 2
- [x] `B03` s93 — What happens if no transactions are proposed for a long time? … namely, what if 
- [x] `B03` s94 — https://bitcoin.org/bitcoin.pdf
- [x] `B03` s95 — Blockchain Trilemma
- [x] `B03` s96 — https://images.prismic.io/algorandcom/69339ed2-4e64-453c-86df-e96cfa9e41e8_block
- [x] `B03S` s1 — Safety and Liveness of Bitcoin … and their relationship with dependability
- [x] `B03S` s2 — Dependability in Distributed Systems
- [x] `B03S` s3 — Dependability Evaluation
- [x] `B03S` s4 — Liveness and Security in Blockchain
- [x] `B03S` s5 — Distributed Systems Dependability
- [x] `B03S` s6 — Finality: the guarantee that a transaction cannot be reversed.
- [x] `B03S` s7 — https://decentralizedthoughts.github.io/2019-11-29-Analysis-Nakamoto/
- [x] `B03S` s8 — Proof IntuitionAssumptions - Nakamoto consensus
- [x] `B03S` s9 — Mining as a Poisson Process
- [x] `B03S` s10 — Tailgaters ⏹
- [x] `B03S` s11 — What fraction of honest blocks are tailgaters vs. non-tailgaters?
- [x] `B03S` s12 — Looners ⏹
- [x] `B03S` s13 — The adversary does not mines more blocks than honest nodes mine loners
- [x] `B03S` s14 — (untitled / figure only)
- [x] `B03S` s15 — https://arxiv.org/pdf/2203.06357
- [x] `B03S` s16 — Nakamoto Analysis

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: consensus in blockchain (why not random, simplest algorithm, fork), fork resolution (longest chain, timeouts, difficulty + adjustment, partitions), PoW (cheat-resistant timer, puzzle, reversing hashes, discussion, validity + longest chain, finality, eventual-agreement argument), attacks (cost of rewriting, 51% race, Nakamoto Section 11 catch-up with all steps, confirmation table), incentives (rewards, pools, sustainability, concentration, scalability, taxonomy, empty blocks), safety/liveness (dependability map, finality table, Poisson, tailgaters, loners, theorem g^2 alpha > beta, tolerance table), comparison table with Paxos/PBFT.
- Slide issues: B03 s58-60 'in Bitcoin every 2 weeks' attached to the timeout (it is the difficulty period; block time is 10 min); B03S s6 '6 confirmations = 99.99% safe' depends on attacker power (shown in text); B03 s61 chart title 'difficulty adjusted every 2016 blocks' ok.
- Numbers recomputed with Python: catch-up table matches the whitepaper (q=0.1 z=5: 0.0009137; q=0.3 z=24 first below 0.1%); tolerated-adversary table is my own derivation from g^2 alpha > beta with alpha+beta=lambda (flagged as example, not on the slides).
- B03S s15 chart (probability of safety violation) described qualitatively; its theorem bounds are not reproduced (cited as references). The slides' definition of tailgater/loner was reconstructed from the figures.
- Extraction: B03 s89 pie was extracted then removed (703 px, below 200 dpi); replaced by a pgfplots bar chart with values read from the pie; REGISTRY row removed.
- Selfish mining / eclipse only as Beyond-the-course pointers (no citation). Bitcoin difficulty clamp factor 4 and 2024 halving marked Beyond.
- B03 s7-s39 (distributed systems recap, synchronous crash consensus) belong to ch09; B03 s97-155 belong to ch22.

### Review 2026-11-13
Sources re-read: B03 s40-96 (s86 CBECI image: 15.38 GW, 6.06, 35.85, 134.86 TWh, 53.15-314.25; s89 pie), B03S s1-16 (images s10-s16: tailgater/loner figures, g^2 alpha > beta, confirmation chart).
Recomputed with Python: Nakamoto catch-up table (all entries match to 4 digits; q=0.1 z=5 0.0009137; q=0.3 z=24 first below 0.1%), z-for-0.1% list (5, 8, 11, 15, 24, 41, 89, 340: all correct), q=0.4 curve values, q=0.4 z=6 = 0.504 (T/F 6), Ex 51% (0.0787, 0.3246), tolerated-adversary table (0.4958, 0.499, 0.4584, 0.480, 0.341, 0.156, 0.0194; Ex pow-tol-ex 0.445) , Poisson numbers, pool sums (53.63/67.08/78.05, 'all others' 12.14), difficulty exercises, economics exercise. All correct.
- Slide errors verified: B03 s58-60 'in Bitcoin every 2 weeks' is the difficulty period, not the timeout (chapter handles it correctly); B03S s6 '6 confirmations = 99.99% safe' holds only for small q (chapter shows q=0.1,z=6: 0.024%); B03S/ch21 definitions of tailgater/loner match s10-13.
- Adversary-fraction table (Example pow-tol): own derivation, numerically correct; FIXED: now explicitly marked in the text as not on the slides.
- FIXED (WARN): eventual-agreement argument used e^{-2 alpha Delta} for 'no other block (honest or not)'; corrected to e^{-2(alpha+beta)Delta}.
- FIXED (NIT): pie-chart caption said 'remaining ten pools' (actual: eight pools + 'Other'); 'never exceeds slightly less than 21 million' reworded.
- Not changed (WARN): Fig. fig:ch21-pools values are read from the slide's pie (match s89 labels). B03S s15 safety-violation chart only described qualitatively (acceptable).
- Lint 0/0; private build clean.

## Material update 26/11/2026 (new PDFs; earlier slide numbers in this file refer to the old decks)

- [x] B03 p5/p64 block re-validation; p40-42 from BFT to blockchain; p57 probabilistic finality; B03S p4 safety, liveness, finality
- The linked page 'From BFT to Blockchain' (B03 p41) was read through a text conversion that lost formulas; only its prose and the 50% / 1/3 bounds of its table are used.

### Review 2026-11-26 (independent, after the material update; status stays `written`)

Re-read: B03 p40-104 and B03S p1-17 (page images); the linked page "From BFT to Blockchain" rendered with headless Chrome, so its formulas are now readable (this supersedes the "lost formulas" note above): n >= 3f+1, f < n/3, H_A < H_total/2, W_A < W_total/3, example n=10, f<=3 against 1000 forged identities.
Recomputed: catch-up table, z-for-0.1% list, q=0.4/z=6 (0.504), q=0.3/z=3 (0.3246), Poisson numbers, pool sums. All match.
Checks: lint 0/0, figure check OK, full build into a private directory with no LaTeX errors, undefined or multiply defined labels, or overfull boxes in ch21; 24 pages. `make print` and `lint.py --log` not run (shared build/ not to be used).
Fixed (wording only): four mentions of the lectures/course in the prose.

Open findings (line numbers of the .tex at review time).

ERROR
- [x] E1 tab:ch21-compare (l.578), "gossip, independent of n per block": false, every node must receive each block. Use "gossip: no voting rounds, but each block reaches all n nodes (O(n) copies with constant degree)".
- [x] E2 sec. "How much time?" (l.103-105), B03 p63/p69/p70: the U-shaped curve is missing and misread. y = time until consensus on a block, x = time until the first timer expires (p70: puzzle complexity). Too short a timer: many forks, consensus is slow; too long: no forks but long waiting; the minimum is in between, chosen empirically and re-tuned every 2016 blocks. Add a TikZ curve and replace "Two quantities compete ... forks are rare".
- [x] E3 B03 p71 "How to increase the complexity?" omitted (not in the checklist): with a k-bit hash, demanding j leading zero bits leaves 2^(k-j) of 2^k outputs as solutions (nested solution spaces), success 2^-j per try, 2^j tries on average; one more zero bit doubles the work, one more hex zero multiplies it by 16. Add to the difficulty subsection, with a T/F item.
- [x] E4 Liveness (l.493, l.521; answers to review q.15; solution of exe:pow-sl-ex (a)): "liveness holds whenever g*alpha>0 ... honest transactions are eventually included" does not follow. Chain growth is necessary, not sufficient: with beta much larger than alpha the chain grows but may consist of adversarial blocks that censor. Say that non-tailgaters give a lower bound on chain growth (the course's "lower bound on liveness") and that inclusion of honest transactions is guaranteed under the theorem's condition g^2 alpha > beta.

WARN
- [x] W1 B03 p60-61 timer run omitted: timers 30 s, 10 s, 6 s; after 6 s node3 expires (remaining 24, 4, 0), proposes on its branch, the others abandon their timers, adopt the longer chain and orphan the other block. Add as a worked example.
- [x] W2 B03 p104 omitted: PoW is placed on the security-decentralisation side of the trilemma triangle, i.e. it gives up scalability. Add one sentence in "Scalability and the trilemma" and a T/F or review item.
- [x] W3 B03S p17 chart omitted: minimum z against q for attacker success 0.001, 0.01, 0.1, 0.5 (arXiv 1701.03977, "Eq. 36"). Mention it beside ex:pow-conf. Its values differ from the Nakamoto Poisson formula used here (chart at q=0.1, 0.001: z=4; formula: z=5), so say they come from that paper's expression.
- [x] W4 sec:ch21-bft against the linked page: (a) state n >= 3f+1 and give tab:ch21-power the inequalities f < n/3, H_A < H_total/2, W_A < W_total/3; (b) add the n=10, f<=3 against 1000 identities example (the subsection has none); (c) its safety and liveness rows are missing: BFT safety holds under the protocol assumptions, PoW safety depends on adversarial hash power and network assumptions; BFT liveness needs sufficient communication and synchrony, PoW liveness sufficient honest power and propagation; (d) "threshold signatures" next to aggregation; trade-offs: overhead, latency, throughput, participants per consensus instance. Add one T/F on partitions (BFT may stop, PoW grows branches).
- [x] W5 "Finality" (l.394) is plain prose although the brief requires a definition box: box it (label def:pow-finality, \term{finality}) with deterministic/probabilistic.
- [x] W6 Eventual-agreement argument (l.207): "All blocks found before t-Delta have reached every honest node" is false for withheld adversarial blocks. State "all honest or published blocks; assume for this step that the adversary withholds nothing", then keep the closing remark on private chains.
- [x] W7 ex:pow-partition (l.135): "50/50 split ... the first block found after the merge settles which side survives" only if the two branches have equal length; otherwise the longer one wins at once.
- [x] W8 tab:ch21-compare "Under partition: the minority stops" for PBFT: a side without a quorum stops, possibly both sides.
- [x] W9 fig:ch21-tail: the caption calls N' a loner although no successor is shown (true only if the next honest block comes more than Delta later). Arrowheads end inside the squares (join node borders) and T should be offset vertically to show it has N's height. Add the one-line proof that gaps > Delta before and after make a block the only honest one at its height.
- [x] W10 B03 p65 new wording missing: solving the puzzle is like letting a timer run out; the solver is then entitled to propose the next block and anyone can verify the entitlement by checking the proof. Add after l.149.

NIT
- [x] tab:ch21-finality: B03S p5 names Dogecoin and older Ethereum (probabilistic), Cosmos and Solana "mostly" (deterministic); the chain halts if more than a third of validators are offline.
- [x] "honest transactions" in review answer 13 and the exam tip (l.588): use the new wording "valid transactions submitted by honest users".
- [x] tab:ch21-taxonomy omits the N2N (e.g. Corda) and proprietary-ledger sectors of B03 p100.
- [x] l.224: B03 p89 counts 18 blocks (74-90 plus 91); add "18 counting the new block 91".
- [x] B03S p3 places this analysis among the analytical models of dependability evaluation: one sentence with \cref to ch28/ch30.
- Source slips to keep in mind: B03 p63 "every 2 weeks" attached to the timeout; B03S p15 boxed "e^{-alpha Delta} >> Delta" is not meaningful (the intended condition is block interval much larger than Delta, correctly used in the chapter).
- Omissions that are acceptable: dollar figures under the halving chart (B03 p91, unlabelled), demo site (p76), photos and URL pages.

All findings above applied by the writer on 26/11/2026 (nits included). Not independently re-reviewed.
