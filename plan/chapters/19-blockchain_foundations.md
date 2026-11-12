# Chapter 19 — Blockchain Foundations: Trust, Transactions and Ledgers

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch19_blockchain_foundations.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch01, ch09
- **Target size:** ~24 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 79 lecture slides/pages. Fewer than 18 is almost certainly incomplete; more than 32 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B00` pages/slides **1-13** — dependability in decentralised systems, status quo *(file: `material/Intro DDS_ Blockchain and Dependability.pptx`)*
- `B01` pages/slides **1-60** — blockchain introduction *(file: `material/DDS-1-Blockchain_Intro.pptx`)*
- `B03` pages/slides **1-6** — what is a blockchain; delay; technologies; keep it simple *(file: `material/DDS-3-Consensus.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain a transaction, assets/money, ledger and why double spending is the core problem
- Contrast trust in individuals/servers with consensus from a distributed protocol
- Define blockchain (distributed ledger), permissioned vs permissionless, public vs private
- Explain the blockchain trilemma and censorship resistance; compare DB and blockchain; discuss privacy
- Judge when a blockchain is actually needed (do we need blockchain?)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **From trust to consensus** — evolution of money, trust in servers, consensus from society/networking/governance
2. **Transactions and ledgers** — creation, payments, correctness (account = public key), atomic transactions, ledger centralised (easy) vs distributed
3. **What is a blockchain?** — definition, simple experiment (delay or miss), order of events, validators, how a transaction enters the chain, how to achieve consensus
4. **Classification and properties** — permissioned/permissionless, public/private, trilemma, censorship resistance, DB vs blockchain, privacy, digital currency vs cryptocurrency
5. **The technologies at a glance** — asymmetric encryption, hash functions, Merkle trees, key-value DBs, P2P, consensus (map to ch20-22)
6. **Reality check** — unmet narrative, do we need blockchain? current situation (Italy), personal-opinion slides: summarise neutrally as 'the lecturer's view'
7. **Smart contracts and the world computer (teaser)** — from App to DApp; oracle problem; proving that on-chain data is genuine
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- definition boxes: transaction, ledger, blockchain, permissioned/permissionless, trilemma
- comparison tables: DB vs blockchain; permissioned vs permissionless
- decision flow: do you need a blockchain?

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: centralised vs decentralised ledger
- [ ] TikZ: trilemma triangle
- [ ] extract: screenshots/charts from B01 only if informative (e.g. slides 41, 45)

## Beyond the slides (the notes must be more complete than the lectures)

- Double-spending example stepwise
- Relate to CAP/FLP: why blockchain consensus is hard
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Conceptual definitions; compare permissioned/permissionless; explain trilemma.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Define blockchain and list its technologies
- Does use case X need a blockchain? (3 cases)
- Explain double spending and how consensus prevents it
- Trilemma trade-offs for given systems

## Cross-references

Forward/backward links to: ch20, ch21

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `B00` s1 — Introduction to DDS: Blockchain and Dependability
- [ ] `B00` s2 — Network Architectures
- [ ] `B00` s3 — Dependability in “Distributed” Systems
- [ ] `B00` s4 — Dependability Evaluation
- [ ] `B00` s5 — Examples of dominant distributed systems
- [ ] `B00` s6 — (untitled / figure only)
- [ ] `B00` s7 — Fact
- [ ] `B00` s8 — The server is a black box
- [ ] `B00` s9 — Consequence
- [ ] `B00` s10 — https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-inf
- [ ] `B00` s11 — Status quo in centralized services
- [ ] `B00` s12 — Can we overcome the need of trust in third parties intrinsic in centralized serv
- [ ] `B00` s13 — Note
- [ ] `B01` s1 — Blockchain Introduction
- [ ] `B01` s2 — Organization
- [ ] `B01` s3 — GOAL
- [ ] `B01` s4 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [ ] `B01` s5 — A transaction: the exchange (or agreement for an exchange) of an asset
- [ ] `B01` s6 — Financial Assets: the evolution of Money
- [ ] `B01` s7-8 — (untitled / figure only)
- [ ] `B01` s9 — Trust “individuals” … or servers ;-)
- [ ] `B01` s10 — Consensus from the “society” … or a distributed protocol!
- [ ] `B01` s11 — In the networking world
- [ ] `B01` s12 — In governance
- [ ] `B01` s13 — Creation
- [ ] `B01` s14 — Payments
- [ ] `B01` s15 — Correctness
- [ ] `B01` s16 — Account: public key PKa
- [ ] `B01` s17 — Privacy: Digital Currency
- [ ] `B01` s18 — Privacy: Cryptocurrencies
- [ ] `B01` s19 — SOURCE https://www.paymentscardsandmobile.com/wp-content/uploads/2016/03/Figure-
- [ ] `B01` s20 — Transaction
- [ ] `B01` s21 — Atomic
- [ ] `B01` s22 — Ledger of transactions
- [ ] `B01` s23 — Ledger of transactions: WHERE
- [ ] `B01` s24 — WHERE CENTRALIZED EASY
- [ ] `B01` s25 — WHERE DISTRIBUTED
- [ ] `B01` s26 — What is blockchain?
- [ ] `B01` s27-28 — VS
- [ ] `B01` s29 — SIMPLE EXPERIMENT: what do you observe?
- [ ] `B01` s30 — DELAY or MISS or …
- [ ] `B01` s31 — Order of events
- [ ] `B01` s32 — Order the events
- [ ] `B01` s33 — Transaction
- [ ] `B01` s34 — Ipse dixit
- [ ] `B01` s35 — How to select what blocks are recorded in the blockchain and what is their order
- [ ] `B01` s36 — A Blockchain Validator performs validation by verifying that transactions are le
- [ ] `B01` s37 — How does a transaction get into the blockchain
- [ ] `B01` s38 — How to achieve consensus
- [ ] `B01` s39 — source: https://images.squarespace-cdn.com/content/v1/57cafc06893fc06c8c430b02/1
- [ ] `B01` s40 — Blockchain Trilemma
- [ ] `B01` s41 — SOURCE https://cdn.howmuch.net/articles/crypto-transactions-compared-ce3b.jpg
- [ ] `B01` s42 — Technologies of a Blockchain
- [ ] `B01` s43 — https://img.phemex.com/wp-content/uploads/2021/11/01103851/the-properties-of-dis
- [ ] `B01` s44 — Censorship Resistant
- [ ] `B01` s45 — DB vs Blockchain
- [ ] `B01` s46 — Privacy and Blockchain
- [ ] `B01` s47 — A rich, but in many case unmet narrative
- [ ] `B01` s48 — Do WeneedBlockchain?
- [ ] `B01` s49 — Current situation … at least in Italy
- [ ] `B01` s50 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [ ] `B01` s51 — https://inevitableeth.com/home/ethereum/evm/state-machine
- [ ] `B01` s52 — Smart Contracts
- [ ] `B01` s53 — The "world computer" a P2P consensus-based state machine
- [ ] `B01` s54 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [ ] `B01` s55 — From App to Dapp the "world computer": Web3
- [ ] `B01` s56 — The need for a specific component: oracles
- [ ] `B01` s57 — Can I prove what is in the chain is genuine (it is true)
- [ ] `B01` s58-59 — Personal Opinion
- [ ] `B01` s60 — https://www.youtubeeducation.com/watch?v=HzxKs-Jd0H4
- [ ] `B03` s1 — Consensus
- [ ] `B03` s2 — What is blockchain?
- [ ] `B03` s3 — DELAY
- [ ] `B03` s4 — Technologies of a Blockchain
- [ ] `B03` s5 — Before: Keep It Simple
- [ ] `B03` s6 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
