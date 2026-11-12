# Chapter 20 — Cryptographic Building Blocks and the Bitcoin Data Model

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch20_blockchain_building_blocks.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch19
- **Target size:** ~17 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 47 lecture slides/pages. Fewer than 11 is almost certainly incomplete; more than 25 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B02` pages/slides **1-47** — hash functions, chain of blocks, signatures, addresses, UTXO, nodes, Merkle trees *(file: `material/DDS-2-Blockchain_Tech-Ingredients.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- State the properties of cryptographic hash functions and uses (integrity, commitments, PoW)
- Explain how hash pointers make the chain tamper-evident; block structure (header fields)
- Explain digital signatures, addresses as public keys, pseudo-anonymity and transaction-graph analysis
- Explain UTXO vs account model, transaction structure, validation rules, malleability, throughput
- Describe node types (full, light, miners) and compute/verify a Merkle proof

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Hash functions** — definition, cryptographic properties (pre-image, second pre-image, collision resistance), uses
2. **The chain of blocks** — immutability, no-trust verification, block header and body, RPC calls, identifying transactions, malleability, throughput limits
3. **Digital signatures and identities** — sign a transaction, CA not needed, pseudo-anonymity, addresses, graph analysis
4. **The UTXO model** — unspent outputs, example Alice pays Bob 0.6 BTC with change, chained transactions, UTXO vs account, benefits, wallet role, validation rules
5. **Nodes** — types of nodes, miners
6. **Merkle trees** — construction, root computation, proof of inclusion (log n), bandwidth savings, SPV/light clients
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- definitions + property tables
- worked Merkle root computation and proof for 8 transactions
- UTXO worked example
- block header field table (version, prev hash, merkle root, time, bits, nonce)

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: chain of blocks with hash pointers
- [ ] TikZ: Merkle tree with inclusion proof path highlighted
- [ ] TikZ: UTXO transaction graph (Alice-Bob-change)
- [ ] extract: block-header screenshot B02 s18 (optional)

## Beyond the slides (the notes must be more complete than the lectures)

- Birthday bound for collisions (one line)
- Signature scheme workflow: keygen/sign/verify
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Merkle proof computation; UTXO example; properties of hashes.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Compute Merkle proof size for n=1000
- UTXO balance after 3 transactions
- Why does changing one block invalidate the rest?
- Why is a CA not required?

## Cross-references

Forward/backward links to: ch19, ch21, ch23, ch25

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `B02` s1 — Blockchain Tech Ingredients
- [ ] `B02` s2 — Transaction
- [ ] `B02` s3 — What is blockchain?
- [ ] `B02` s4 — How does a transaction get into the blockchain
- [ ] `B02` s5 — Technologies of a Blockchain
- [ ] `B02` s6 — Keep It Simple: first focus on the easy part
- [ ] `B02` s7 — Hash function
- [ ] `B02` s8 — Cryptographic Hash function
- [ ] `B02` s9 — Uses of cryptographic hashes
- [ ] `B02` s10 — Chain of blocks: Immutable (i.e. events are ordered)
- [ ] `B02` s11 — NO TRUST: The only way I have to verify the integrity of the blockchain is to do
- [ ] `B02` s12 — RPC Calls
- [ ] `B02` s13 — How to identify Transactions
- [ ] `B02` s14 — Transaction Malleability
- [ ] `B02` s15 — HOW
- [ ] `B02` s16 — Bitcoin's transaction throughput
- [ ] `B02` s17 — Bitcoin (BTC) is the original cryptocurrency created by Satoshi Nakamoto in 2009
- [ ] `B02` s18 — The structure of a Block
- [ ] `B02` s19 — Digital Signature: sign a transaction
- [ ] `B02` s20 — Do we need a Certification Authority?
- [ ] `B02` s21 — Pseudo-anonymity: multiple identities …. very easy
- [ ] `B02` s22 — Addresses are Public Keys
- [ ] `B02` s23 — XYS4&%
- [ ] `B02` s24 — Bitcoin Transaction Graph Analysis
- [ ] `B02` s25 — More than identity
- [ ] `B02` s26 — How do you get tokens?
- [ ] `B02` s27 — Unspent Transaction Output (UTXO)
- [ ] `B02` s28 — Example: Alice pays to Bob 0.6BTC and gets back the rest
- [ ] `B02` s29 — PAYER
- [ ] `B02` s30 — Transactions are chained
- [ ] `B02` s31 — UTXO vs Account
- [ ] `B02` s32 — UTXO benefits
- [ ] `B02` s33 — The role of the wallet
- [ ] `B02` s34 — BITCOIN transaction validation rules
- [ ] `B02` s35 — Type of nodes
- [ ] `B02` s36 — Miners: the nodes that participate to consensus in PoW
- [ ] `B02` s37 — Type of nodes
- [ ] `B02` s38 — How to prove a transaction is in a block efficiently?
- [ ] `B02` s39 — Merkle Tree
- [ ] `B02` s40 — source: https://nakamoto.com/merkle-trees/
- [ ] `B02` s41 — Merkle Tree: An efficient data structure
- [ ] `B02` s42 — https://learnmeabitcoin.com/technical/block/merkle-root/
- [ ] `B02` s43 — Compute Merkle Root
- [ ] `B02` s44 — Proof a transaction is in the block
- [ ] `B02` s45 — Bandwidth
- [ ] `B02` s46 — In summary, Merkle trees allows
- [ ] `B02` s47 — Resources

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
