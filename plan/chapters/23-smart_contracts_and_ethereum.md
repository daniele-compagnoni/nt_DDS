# Chapter 23 — Smart Contracts and the Ethereum Virtual Machine

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch23_smart_contracts_and_ethereum.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch20
- **Target size:** ~24 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 79 lecture slides/pages. Fewer than 18 is almost certainly incomplete; more than 32 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B04` pages/slides **1-69** — Ethereum: accounts, transactions, state tree, EVM, gas, ABI, vulnerabilities *(file: `material/4. Smart Contracts_ Beyond transactions.pdf`)*
- `B01` pages/slides **44-50** — smart contracts, world computer, DApps, oracles *(file: `material/1. Blockchain Intro.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: EVM architecture (stack, memory, storage, calldata)
- [x] TikZ: MPT with branch/extension/leaf nodes
- [x] extract: Etherscan screenshots (B04 s13-16) if informative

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

- [x] `B04` s1 — SMART CONTRACTS: Beyond Transactions … with transactions!
- [x] `B04` s2 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [x] `B04` s3 — Resources
- [x] `B04` s4 — Ethereum EVM illustrated
- [x] `B04` s5 — (untitled / figure only)
- [x] `B04` s6 — 1. Introduction
- [x] `B04` s7 — References : [E1] Ch.2, [E3]
- [x] `B04` s8-9 — References : [E1] Ch.2, Ch.4, [E2], [E3]
- [x] `B04` s10-11 — References : [E1] Ch.4, [E2]
- [x] `B04` s12 — References : [E1] Ch.4
- [x] `B04` s13 — Explore Ethereum with Etherscan: etherscan.io
- [x] `B04` s14 — References : [E1] Ch.4
- [x] `B04` s15 — Nonce
- [x] `B04` s16 — https://etherscan.io/tx/0xa021cb3dd8f1ece7bd9f1540a92f073974e698f789289468cde372
- [x] `B04` s17 — References : [E1] Ch.4, Ch.7, [E2]
- [x] `B04` s18 — (untitled / figure only)
- [x] `B04` s19 — Transaction
- [x] `B04` s20 — References : [E1] Ch.2, Ch.4, [E2]
- [x] `B04` s21 — References : [E1] Appendix A
- [x] `B04` s22-23 — References : [E1] Ch.4
- [x] `B04` s24 — https://remix.ethereum.org/
- [x] `B04` s25 — (untitled / figure only)
- [x] `B04` s26 — References : [E1] Ch.7
- [x] `B04` s27 — (untitled / figure only)
- [x] `B04` s28 — References : [E1] Ch.4
- [x] `B04` s29 — (untitled / figure only)
- [x] `B04` s30 — What is the current state?
- [x] `B04` s31 — State Tree
- [x] `B04` s32 — Modified Merkle Patricia trie
- [x] `B04` s33 — Merkle Patricia trie: Naive Tree
- [x] `B04` s34 — Optimized Tree
- [x] `B04` s35 — Insertion
- [x] `B04` s36 — Update
- [x] `B04` s37 — Modified Merkle Patricia trie
- [x] `B04` s38 — Message
- [x] `B04` s39 — World state
- [x] `B04` s40-41 — References : [E1] Ch.8
- [x] `B04` s42 — References : [E1] Ch.9, Appendix H
- [x] `B04` s43 — EVM (Ethereum Virtual Machine)
- [x] `B04` s44 — References : [E1] Ch.9, Appendix H, [E4]
- [x] `B04` s45 — References : [E1] Ch.9, Appendix H, [E3], [E7], [W2]
- [x] `B04` s46-48 — References : [E1] Ch.9, Appendix H, [E7], [W2]
- [x] `B04` s49 — References : [E1] Ch.9, Appendix H
- [x] `B04` s50 — https://ethereum.org/en/developers/docs/evm/opcodes/
- [x] `B04` s51-54 — (untitled / figure only)
- [x] `B04` s55 — EVM
- [x] `B04` s56 — World state
- [x] `B04` s57 — Gas and fee
- [x] `B04` s58 — Gas refers to the unit that measures the amount of computational effort required
- [x] `B04` s59 — World state
- [x] `B04` s60 — References : [E1] Ch.5, Ch.9, Appendix G
- [x] `B04` s61 — https://ethereum.github.io/yellowpaper/paper.pdf
- [x] `B04` s62 — Let's say Alice had to pay Bob 1 ETH. In the transaction, the gas limit is 21,00
- [x] `B04` s63 — LLL source
- [x] `B04` s64 — EVM
- [x] `B04` s65 — https://remix.ethereum.org
- [x] `B04` s66 — EVM bytecode(Bytecode)
- [x] `B04` s67 — ABI and Bytecode
- [x] `B04` s68 — source: https://hackernoon.com/hn-images/1*Sz1a7G2pQ62UnkHoieve4w.jpeg
- [x] `B04` s69 — https://docs.soliditylang.org/en/latest/abi-spec.html
- [x] `B04` s70-71 — https://abi.hashex.org/
- [x] `B04` s72 — VULNERABILITIES
- [x] `B04` s73 — Some useful resources
- [x] `B01` s52 — Smart Contracts
- [x] `B01` s53 — The "world computer" a P2P consensus-based state machine
- [x] `B01` s54 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [x] `B01` s55 — From App to Dapp the "world computer": Web3
- [x] `B01` s56 — The need for a specific component: oracles
- [x] `B01` s57 — Can I prove what is in the chain is genuine (it is true)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline followed the brief skeleton (world computer, accounts/transactions/messages, MPT, EVM+ABI, gas, vulnerabilities+oracles).
- Etherscan screenshot (B04 s16 image) extracted to assets/figures/ch23/etherscan-tx.png (REGISTRY logged); fee arithmetic recomputed (22,536 x 88 gwei = 0.001983168 ETH; 88 - 69.740286321 = tip 18.26 gwei).
- Keccak-256 implemented in a scratch script and checked (empty-string hash): baz(uint32,bool) -> cdcd77c0 (matches slide s70), store(uint256) -> 6057361d and retrieve() -> 2e64cec1 (both appear in the bytecode of s67), transfer(address,uint256) -> a9059cbb.
- MPT example (a7 extension, branch, leaves) read from the image of s37 and redrawn; naive/optimised/insert/update from s33-36 (insert CAR splits CAT into CA{R,T}; update PPLE 2->6).
- Slide notes: s62 is 'prior to London'; s67 ABI marks store as 'payable' although the Solidity source (B01 s52) does not: ignored. The slide's 'Viper' = Vyper.
- Slides s72 is a figure only (re-entrancy DAO); Solidity listing, walk-through, remedy and list of other classes are Beyond material (flagged). 'not-so-smart-contracts' catalogue not read; classes named are generic.
- Gas costs of PUSH (3) and SWAP (3) are not on the slide excerpt (only ADD/MUL etc.); standard values from the opcode reference, used in exercises.
- Contract-address derivation and Keccak address derivation flagged Beyond.
- LLL: slide only lists it as a compiler source language; described as Lisp-like, low-level.
- Chapter length ~25 pages.

### Review 2026-11-13
Independent review (B04 and B01 re-read; Etherscan image viewed; computations redone in Python). Result: no ERROR found.
- Verified: fee 22,536 x 88 gwei = 0.001983168 ETH; 22,900 limit, 98.41%; tip 88-69.740286321 = 18.26 gwei; selectors via an independent Keccak-256 implementation (checked on empty string): baz(uint32,bool)=cdcd77c0, store(uint256)=6057361d, retrieve()=2e64cec1; Remix gas hints 22490/2409 appear on slide s66; MPT example (a7 ext, branch 1/7/f, d3 ext, leaves 7) with prefixes 0/2/3 correct; naive tree has 13 nodes + root; all exercise solutions (trie insert/update, hex trie 4 nodes, EVM trace 20 gas, ABI 36 bytes, re-entrancy 11 ETH, gas numerics, T/F 6 = 0.00021 ETH) recomputed OK.
- Etherscan figure: REGISTRY row (figures/ch23/etherscan-tx.png, B04 s016_k1) matches the file; `figure.py check` = OK; \includegraphics{ch23/etherscan-tx.png} with explicit extension works with graphicspath assets/figures/ (other chapters have no raster yet; the CLAUDE.md convention omits the extension: optional NIT).
- ch23 vs ch24: ch24 line ~989 contains a different Storage contract (exercise solution with struct/mapping), not the ch23 listing: no harmful duplication.
- Fixed: exe:ch23-etherscan (c) overclaimed "recipient is a contract" from gas alone; now hedged.
- Unflagged/minor: contract-account nonce semantics (counts contracts created) not stated; slide s67 marks store as payable (chapter ignores, logged). ABI/dispatcher bytecode details (5f 35 60e0 1c) come from the image of s67, plausible; the re-entrancy listing/other vulnerability classes are flagged Beyond. Lint 0/0. Status set to reviewed.

## Material update 26/11/2026 (new PDF; the list above uses the OLD slide numbers)

- [x] p35 insertion-order example (Merkle tree versus Patricia trie)
- [x] re-entrancy defence is now course material (Beyond label removed)
- Slide issue p35: the drawn leaves repeat the digits 2 and 9 already consumed by the branch slots; the book omits them.
- Etherscan figure: page 16 of the new PDF shows the same screen, registry unchanged.

## New deck 1 (`1. Blockchain Intro.pdf`, 53 pages) added 26/11/2026

- [x] p44-50 smart contracts, world computer, DApps, oracles: same content as before, ranges updated
