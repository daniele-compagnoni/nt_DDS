# Chapter 23 — Smart Contracts and the Ethereum Virtual Machine

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch23_smart_contracts_and_ethereum.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch20
- **Target size:** ~24 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 79 lecture slides/pages. Fewer than 18 is almost certainly incomplete; more than 32 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B04` pages/slides **1-73** — Ethereum: accounts, transactions, state tree, EVM, gas, ABI, vulnerabilities *(file: `material/DDS-4-Smart_Contracts.pptx`)*
- `B01` pages/slides **52-57** — smart contracts, world computer, DApps, oracles *(file: `material/DDS-1-Blockchain_Intro.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain smart contracts and Ethereum's account model (EOAs vs contract accounts), nonce, transactions and messages
- Describe the world state, the modified Merkle Patricia trie (naive tree -> optimised, insertion, update)
- Explain the EVM: stack machine, bytecode, gas and fees, ABI
- Read/understand a transaction on Etherscan
- List classic vulnerabilities and the oracle problem

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **From Bitcoin to Ethereum** — beyond transactions; the world computer; App vs DApp; Ethereum EVM illustrated
2. **Accounts and transactions** — EOA vs contract accounts, nonce, transaction fields, Etherscan walk-through, messages
3. **World state** — state tree, modified Merkle Patricia trie (naive, optimised, insertion, update), state transitions
4. **The EVM** — architecture, opcodes, stack/memory/storage, execution model, bytecode, LLL source, compiling, ABI
5. **Gas and fees** — why gas, gas price/limit, refunds, example of Alice paying Bob 1 ETH, fee market
6. **Vulnerabilities and oracles** — list on slides 72-73 (re-entrancy etc. if present), oracle problem, proving data is genuine
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- table: Bitcoin vs Ethereum (model, scripting, state, consensus)
- Trie insertion worked example
- gas worked example
- ABI encoding example (function selector)

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: EVM architecture (stack, memory, storage, calldata)
- [ ] TikZ: MPT with branch/extension/leaf nodes
- [ ] extract: Etherscan screenshots (B04 s13-16) if informative

## Beyond the slides (the notes must be more complete than the lectures)

- Re-entrancy attack walkthrough with a small Solidity listing (flag as beyond the slides if absent)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Explain accounts, gas, state tree; read a transaction.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Compute gas for a simple transaction
- Insert keys into a Patricia trie
- EOA vs contract: what can each do?
- Why is a nonce needed?

## Cross-references

Forward/backward links to: ch20, ch24

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `B04` s1 — SMART CONTRACTS: Beyond Transactions … with transactions!
- [ ] `B04` s2 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [ ] `B04` s3 — Resources
- [ ] `B04` s4 — Ethereum EVM illustrated
- [ ] `B04` s5 — (untitled / figure only)
- [ ] `B04` s6 — 1. Introduction
- [ ] `B04` s7 — References : [E1] Ch.2, [E3]
- [ ] `B04` s8-9 — References : [E1] Ch.2, Ch.4, [E2], [E3]
- [ ] `B04` s10-11 — References : [E1] Ch.4, [E2]
- [ ] `B04` s12 — References : [E1] Ch.4
- [ ] `B04` s13 — Explore Ethereum with Etherscan: etherscan.io
- [ ] `B04` s14 — References : [E1] Ch.4
- [ ] `B04` s15 — Nonce
- [ ] `B04` s16 — https://etherscan.io/tx/0xa021cb3dd8f1ece7bd9f1540a92f073974e698f789289468cde372
- [ ] `B04` s17 — References : [E1] Ch.4, Ch.7, [E2]
- [ ] `B04` s18 — (untitled / figure only)
- [ ] `B04` s19 — Transaction
- [ ] `B04` s20 — References : [E1] Ch.2, Ch.4, [E2]
- [ ] `B04` s21 — References : [E1] Appendix A
- [ ] `B04` s22-23 — References : [E1] Ch.4
- [ ] `B04` s24 — https://remix.ethereum.org/
- [ ] `B04` s25 — (untitled / figure only)
- [ ] `B04` s26 — References : [E1] Ch.7
- [ ] `B04` s27 — (untitled / figure only)
- [ ] `B04` s28 — References : [E1] Ch.4
- [ ] `B04` s29 — (untitled / figure only)
- [ ] `B04` s30 — What is the current state?
- [ ] `B04` s31 — State Tree
- [ ] `B04` s32 — Modified Merkle Patricia trie
- [ ] `B04` s33 — Merkle Patricia trie: Naive Tree
- [ ] `B04` s34 — Optimized Tree
- [ ] `B04` s35 — Insertion
- [ ] `B04` s36 — Update
- [ ] `B04` s37 — Modified Merkle Patricia trie
- [ ] `B04` s38 — Message
- [ ] `B04` s39 — World state
- [ ] `B04` s40-41 — References : [E1] Ch.8
- [ ] `B04` s42 — References : [E1] Ch.9, Appendix H
- [ ] `B04` s43 — EVM (Ethereum Virtual Machine)
- [ ] `B04` s44 — References : [E1] Ch.9, Appendix H, [E4]
- [ ] `B04` s45 — References : [E1] Ch.9, Appendix H, [E3], [E7], [W2]
- [ ] `B04` s46-48 — References : [E1] Ch.9, Appendix H, [E7], [W2]
- [ ] `B04` s49 — References : [E1] Ch.9, Appendix H
- [ ] `B04` s50 — https://ethereum.org/en/developers/docs/evm/opcodes/
- [ ] `B04` s51-54 — (untitled / figure only)
- [ ] `B04` s55 — EVM
- [ ] `B04` s56 — World state
- [ ] `B04` s57 — Gas and fee
- [ ] `B04` s58 — Gas refers to the unit that measures the amount of computational effort required
- [ ] `B04` s59 — World state
- [ ] `B04` s60 — References : [E1] Ch.5, Ch.9, Appendix G
- [ ] `B04` s61 — https://ethereum.github.io/yellowpaper/paper.pdf
- [ ] `B04` s62 — Let's say Alice had to pay Bob 1 ETH. In the transaction, the gas limit is 21,00
- [ ] `B04` s63 — LLL source
- [ ] `B04` s64 — EVM
- [ ] `B04` s65 — https://remix.ethereum.org
- [ ] `B04` s66 — EVM bytecode(Bytecode)
- [ ] `B04` s67 — ABI and Bytecode
- [ ] `B04` s68 — source: https://hackernoon.com/hn-images/1*Sz1a7G2pQ62UnkHoieve4w.jpeg
- [ ] `B04` s69 — https://docs.soliditylang.org/en/latest/abi-spec.html
- [ ] `B04` s70-71 — https://abi.hashex.org/
- [ ] `B04` s72 — VULNERABILITIES
- [ ] `B04` s73 — Some useful resources
- [ ] `B01` s52 — Smart Contracts
- [ ] `B01` s53 — The "world computer" a P2P consensus-based state machine
- [ ] `B01` s54 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [ ] `B01` s55 — From App to Dapp the "world computer": Web3
- [ ] `B01` s56 — The need for a specific component: oracles
- [ ] `B01` s57 — Can I prove what is in the chain is genuine (it is true)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
