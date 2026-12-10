# Chapter 19 — Blockchain Foundations: Trust, Transactions and Ledgers

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch19_blockchain_foundations.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch01, ch09
- **Target size:** ~24 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 79 lecture slides/pages. Fewer than 18 is almost certainly incomplete; more than 32 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B00` pages/slides **1-13** — dependability in decentralised systems, status quo *(file: `material/Intro DDS_ Blockchain and Dependability.pptx`)*
- `B01` pages/slides **1-53** — blockchain introduction *(file: `material/1. Blockchain Intro.pdf`)*
- `B03` pages/slides **1-6** — what is a blockchain; delay; technologies; keep it simple *(file: `material/3. Consensus.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: centralised vs decentralised ledger
- [x] TikZ: trilemma triangle
- [x] extract: screenshots/charts from B01 only if informative (e.g. slides 41, 45)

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

- [x] `B00` s1 — Introduction to DDS: Blockchain and Dependability
- [x] `B00` s2 — Network Architectures
- [x] `B00` s3 — Dependability in “Distributed” Systems
- [x] `B00` s4 — Dependability Evaluation
- [x] `B00` s5 — Examples of dominant distributed systems
- [x] `B00` s6 — (untitled / figure only)
- [x] `B00` s7 — Fact
- [x] `B00` s8 — The server is a black box
- [x] `B00` s9 — Consequence
- [x] `B00` s10 — https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-inf
- [x] `B00` s11 — Status quo in centralized services
- [x] `B00` s12 — Can we overcome the need of trust in third parties intrinsic in centralized serv
- [x] `B00` s13 — Note
- [x] `B01` s1 — Blockchain Introduction
- [x] `B01` s2 — Organization
- [x] `B01` s3 — GOAL
- [x] `B01` s4 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [x] `B01` s5 — A transaction: the exchange (or agreement for an exchange) of an asset
- [x] `B01` s6 — Financial Assets: the evolution of Money
- [x] `B01` s7-8 — (untitled / figure only)
- [x] `B01` s9 — Trust “individuals” … or servers ;-)
- [x] `B01` s10 — Consensus from the “society” … or a distributed protocol!
- [x] `B01` s11 — In the networking world
- [x] `B01` s12 — In governance
- [x] `B01` s13 — Creation
- [x] `B01` s14 — Payments
- [x] `B01` s15 — Correctness
- [x] `B01` s16 — Account: public key PKa
- [x] `B01` s17 — Privacy: Digital Currency
- [x] `B01` s18 — Privacy: Cryptocurrencies
- [x] `B01` s19 — SOURCE https://www.paymentscardsandmobile.com/wp-content/uploads/2016/03/Figure-
- [x] `B01` s20 — Transaction
- [x] `B01` s21 — Atomic
- [x] `B01` s22 — Ledger of transactions
- [x] `B01` s23 — Ledger of transactions: WHERE
- [x] `B01` s24 — WHERE CENTRALIZED EASY
- [x] `B01` s25 — WHERE DISTRIBUTED
- [x] `B01` s26 — What is blockchain?
- [x] `B01` s27-28 — VS
- [x] `B01` s29 — SIMPLE EXPERIMENT: what do you observe?
- [x] `B01` s30 — DELAY or MISS or …
- [x] `B01` s31 — Order of events
- [x] `B01` s32 — Order the events
- [x] `B01` s33 — Transaction
- [x] `B01` s34 — Ipse dixit
- [x] `B01` s35 — How to select what blocks are recorded in the blockchain and what is their order
- [x] `B01` s36 — A Blockchain Validator performs validation by verifying that transactions are le
- [x] `B01` s37 — How does a transaction get into the blockchain
- [x] `B01` s38 — How to achieve consensus
- [x] `B01` s39 — source: https://images.squarespace-cdn.com/content/v1/57cafc06893fc06c8c430b02/1
- [x] `B01` s40 — Blockchain Trilemma
- [x] `B01` s41 — SOURCE https://cdn.howmuch.net/articles/crypto-transactions-compared-ce3b.jpg
- [x] `B01` s42 — Technologies of a Blockchain
- [x] `B01` s43 — https://img.phemex.com/wp-content/uploads/2021/11/01103851/the-properties-of-dis
- [x] `B01` s44 — Censorship Resistant
- [x] `B01` s45 — DB vs Blockchain
- [x] `B01` s46 — Privacy and Blockchain
- [x] `B01` s47 — A rich, but in many case unmet narrative
- [x] `B01` s48 — Do WeneedBlockchain?
- [x] `B01` s49 — Current situation … at least in Italy
- [x] `B01` s50 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [x] `B01` s51 — https://inevitableeth.com/home/ethereum/evm/state-machine
- [x] `B01` s52 — Smart Contracts
- [x] `B01` s53 — The "world computer" a P2P consensus-based state machine
- [x] `B01` s54 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [x] `B01` s55 — From App to Dapp the "world computer": Web3
- [x] `B01` s56 — The need for a specific component: oracles
- [x] `B01` s57 — Can I prove what is in the chain is genuine (it is true)
- [x] `B01` s58-59 — Personal Opinion
- [x] `B01` s60 — https://www.youtubeeducation.com/watch?v=HzxKs-Jd0H4
- [x] `B03` s1 — Consensus
- [x] `B03` s2 — What is blockchain?
- [x] `B03` s3 — DELAY
- [x] `B03` s4 — Technologies of a Blockchain
- [x] `B03` s5 — Before: Keep It Simple
- [x] `B03` s6 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: trust vs consensus (black/white box, currency vs cryptocurrency), transactions/ledger/double spending (stepwise), blockchain definition, delay and information asymmetry, order of events/finality, validators vs consensus, classification (permissioned/public, trilemma, censorship resistance, CRAB, privacy/GDPR), technologies map, reality check (decision flow of Wüst-Gervais redrawn in TikZ, Italy, stated positions), smart contracts/oracles teaser.
- Slides omitted deliberately: B01 s2 (organisation/links), s60 and other video/URL-only slides, decorative images (s7-8, s34 portrait, s44); B00 s2-s13 are covered by ch01 (sec:ch01-trust) and referenced, not repeated; B00 s3-s5 (dependability list, dominant systems) are ch01 content.
- Slide issues: B01 s32 shows Fact H both confirmed and pending (picture slip, not reproduced); B03 s2 duplicates B01 s26.
- Extras: stepwise double-spend example, validation-vs-consensus pitfall, CAP/FLP remark, ledger-order exercise (all 6 orders traced), design exercise.
- Doubts: B01 s45 'CRAB' read as Create-Read-Append-Burn (slide shows only the Burn text). Trilemma figure placement of examples is a simplification.
- Prose refers to the lecturer's views only as 'two stated positions'. Cross-refs to ch20-ch24 are by chapter label only.

### Review 2026-11-13
Sources re-read: B01 s5-60 (images s39-48), B00, B03 s1-6. Decision flow (B01 s48), trilemma, throughput chart (B01 s41: Visa 24,000, BTC 7, ETH 20) match the chapter.
- No ERROR found. Definitions, double-spend example, exercise solutions (all six orders of Ex. bc-ledger-ex, f<7/3 -> 2 Byzantine banks) recomputed and correct.
- NIT/WARN (not changed): CRAB = Create-Read-Append-Burn is the standard expansion but only 'Burn' is shown on B01 s45 (already flagged by the writer). The trilemma placement of examples is marked as a simplification (ok).
- Lint 0/0; private build clean, no overfull.

## Material update 26/11/2026 (new PDFs; earlier slide numbers in this file refer to the old decks)

- [x] p53 CBDC versus cryptocurrency; B03 p5 two-stage validation
- Deck 1 (old B01) has no replacement: its content is kept.

## New deck 1 (`1. Blockchain Intro.pdf`, 53 pages) added 26/11/2026

- [x] p9, p11 decentralised versus distributed; p10 consensus properties; p27 honest majority; p41 stablecoins; p42 CBDC (already added)
- p41 chart not reproduced (its general shape is described). p51-53 opinions and video: already covered or omitted as before.

**Update 10/12/2026 (2026-2027 material).** The trust-versus-server subsection was removed; the network-architectures figure moved here from ch01.
