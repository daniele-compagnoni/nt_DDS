# Chapter 20 — Cryptographic Building Blocks and the Bitcoin Data Model

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch20_blockchain_building_blocks.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch19
- **Target size:** ~17 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 47 lecture slides/pages. Fewer than 11 is almost certainly incomplete; more than 25 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B02` pages/slides **8-51** — hash functions, chain of blocks, signatures, addresses, UTXO, nodes, Merkle trees *(file: `material/2. Blockchain Tech ingredients.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: chain of blocks with hash pointers
- [x] TikZ: Merkle tree with inclusion proof path highlighted
- [x] TikZ: UTXO transaction graph (Alice-Bob-change)
- [x] extract: block-header screenshot B02 s18 (optional)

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

- [x] `B02` s1 — Blockchain Tech Ingredients
- [x] `B02` s2 — Transaction
- [x] `B02` s3 — What is blockchain?
- [x] `B02` s4 — How does a transaction get into the blockchain
- [x] `B02` s5 — Technologies of a Blockchain
- [x] `B02` s6 — Keep It Simple: first focus on the easy part
- [x] `B02` s7 — Hash function
- [x] `B02` s8 — Cryptographic Hash function
- [x] `B02` s9 — Uses of cryptographic hashes
- [x] `B02` s10 — Chain of blocks: Immutable (i.e. events are ordered)
- [x] `B02` s11 — NO TRUST: The only way I have to verify the integrity of the blockchain is to do
- [x] `B02` s12 — RPC Calls
- [x] `B02` s13 — How to identify Transactions
- [x] `B02` s14 — Transaction Malleability
- [x] `B02` s15 — HOW
- [x] `B02` s16 — Bitcoin's transaction throughput
- [x] `B02` s17 — Bitcoin (BTC) is the original cryptocurrency created by Satoshi Nakamoto in 2009
- [x] `B02` s18 — The structure of a Block
- [x] `B02` s19 — Digital Signature: sign a transaction
- [x] `B02` s20 — Do we need a Certification Authority?
- [x] `B02` s21 — Pseudo-anonymity: multiple identities …. very easy
- [x] `B02` s22 — Addresses are Public Keys
- [x] `B02` s23 — XYS4&%
- [x] `B02` s24 — Bitcoin Transaction Graph Analysis
- [x] `B02` s25 — More than identity
- [x] `B02` s26 — How do you get tokens?
- [x] `B02` s27 — Unspent Transaction Output (UTXO)
- [x] `B02` s28 — Example: Alice pays to Bob 0.6BTC and gets back the rest
- [x] `B02` s29 — PAYER
- [x] `B02` s30 — Transactions are chained
- [x] `B02` s31 — UTXO vs Account
- [x] `B02` s32 — UTXO benefits
- [x] `B02` s33 — The role of the wallet
- [x] `B02` s34 — BITCOIN transaction validation rules
- [x] `B02` s35 — Type of nodes
- [x] `B02` s36 — Miners: the nodes that participate to consensus in PoW
- [x] `B02` s37 — Type of nodes
- [x] `B02` s38 — How to prove a transaction is in a block efficiently?
- [x] `B02` s39 — Merkle Tree
- [x] `B02` s40 — source: https://nakamoto.com/merkle-trees/
- [x] `B02` s41 — Merkle Tree: An efficient data structure
- [x] `B02` s42 — https://learnmeabitcoin.com/technical/block/merkle-root/
- [x] `B02` s43 — Compute Merkle Root
- [x] `B02` s44 — Proof a transaction is in the block
- [x] `B02` s45 — Bandwidth
- [x] `B02` s46 — In summary, Merkle trees allows
- [x] `B02` s47 — Resources

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: hash functions (def P1-P4, avalanche example, birthday bound, uses, puzzle numerics), chain of blocks (hash pointers, tamper-evidence theorem+proof, no-trust verification, header table + real header decoded, txid, malleability, throughput, BCH fork), signatures (Gen/Sign/Verify, CA not needed, pseudo-anonymity), UTXO (definition, Alice-Bob, Alex 5.10 BTC, chained graph worked, UTXO vs account, benefits, wallet, validation table), nodes, Merkle trees (definition, proof, algorithm + correctness, symbolic 8-leaf, numeric 4-leaf toy hash, size table).
- Slide errors found: B02 s28 shows Bob's output as 1 BTC (should be 0.6); B02 s39 labels leaves C and D as 'Hash(B)'; B02 s17 says BTC small blocks '~4MB' (base size 1 MB; 4M is the SegWit weight limit) - not repeated; B02 s16 'witness takes up to 65%' not reproduced as a claim.
- Header example (block 885646) fully decoded and recomputed with Python: hash matches slide; difficulty ~1.1057e14, ~791 EH/s implied.
- Extras flagged: Merkle odd-count duplication, SPV header size, common-input heuristic (Beyond the course).
- B02 s20 (CA) is an empty slide: answer written from first principles. s26 and s47 (URLs) omitted.
- Not extracted: header screenshot (redrawn as table + decoded example).

### Review 2026-11-13
Recomputed with Python: header of block 885646 (hash 00000000000000000001ced1..., 19 leading zero hex digits, version 0x20078000, time 1740706370 = 2025-02-28 01:32:50 UTC, bits 0x17028bb1, nonce 1055136902, target, 2^256/target = 4.749e23, 7.91e20 H/s); SHA-256 avalanche strings; puzzle nonces 14175 / 130999 (ASCII concatenation 'A->B 100000'||n); puzzle timing (43 s, 3.05 h, 5845 y); toy 4-leaf Merkle digests (3639efcd ... 3e446e0e, hash of concatenated truncated bytes); proof-size table; UTXO exercise (4.83+0.17=5); 61 blocks; Merkle n=5 proof. All correct.
- FIXED (ERROR, typo): Example h-header printed the reversed previous hash as '000000000000000000 0f631826...'; the real value is 20 zeros then 'f631826d...a858f45d'. Corrected.
- Slide errors verified: B02 s28 text shows Bob's output as 1 BTC (should be 0.6, remark present); B02 s39 leaves C and D labelled Hash(B) (confirmed on image; remark present); B02 s17 '~4MB' (not repeated). B02 s30 graph amounts (100k,40k,50k,30k,20k,20k,10k,10k, UTXOs 20k and 10k) match.
- Private rebuild: the previously patched Merkle figure (Fig. 1.4 in partial build) has no overfull box, 0 'Overfull' warnings in the whole chapter; rendered page checked.
- Lint 0/0.

## Material update 26/11/2026 (new PDFs; earlier slide numbers in this file refer to the old decks)

- [x] p12 header chain; p14 roles of the timestamp
