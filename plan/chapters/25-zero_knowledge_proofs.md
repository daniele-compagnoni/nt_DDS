# Chapter 25 — Zero-Knowledge Proofs and SNARKs

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch25_zero_knowledge_proofs.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch20
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 39 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B05` pages/slides **1-39** — ZKP definition, SNARK, interactive and non-interactive arguments, circuits, applications to blockchains and images *(file: `material/5  ZKP.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

- Define zero-knowledge proofs and the properties (completeness, soundness, zero-knowledge) and the 'argument of knowledge' notion
- Explain SNARK: succinct, non-interactive, argument of knowledge; preprocessing types (trusted setup)
- Relate to commitments and SNARK-friendly hash functions (Poseidon vs SHA256 cost in Circom)
- Describe applications: TLS Notary, ZKVM, on-chain verification, proof of image provenance, confidential-asset NFTs and fair exchange

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Motivation** — definition; proving a block unmodified, a transaction in a block, eligibility - techniques already known and their limits
2. **Argument systems** — interactive argument systems; non-interactive preprocessing argument systems; statement 'I know ...'; trivial argument system; SNARK = succinct non-interactive argument of knowledge; types of pre-processing; fast evolution
3. **Commitments and hash functions** — commitment, SNARK-friendly hash, Circom (Poseidon vs SHA256), Remix experiments, SNARK friendly effects, computing SHA256 in Python
4. **Applications** — from Web to Web3: TLS Notary; ZKVM; verifying proofs in smart contracts
5. **Image authenticity** — proof of provenance, ZK-SNARK for images, key idea of image tiling, results
6. **Confidential assets** — NFT for confidential assets, proof of ownership of an encrypted asset, fair exchange over a blockchain
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- definition boxes: ZKP, argument of knowledge, SNARK, commitment
- worked toy example (e.g. graph colouring/Schnorr-like only if on slides; otherwise a cave analogy flagged as extra)
- table: proof system properties (interactivity, setup, size)

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: prover-verifier protocol flow
- [x] TikZ: SNARK pipeline (circuit -> setup -> proof -> verify)
- [x] extract: Circom screenshots (B05 s21-23) if informative

## Beyond the slides (the notes must be more complete than the lectures)

- Intuition of soundness error and repetition
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Conceptual: define ZKP/SNARK, list properties, describe one application.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Define completeness/soundness/zero-knowledge with an example
- Why is non-interactive useful on blockchains?
- Why SNARK-friendly hashes?
- Design a ZK protocol idea for eligibility proof

## Cross-references

Forward/backward links to: ch20, ch24

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `B05` s1 — Zero Knowledge Proofs a very gentle introduction!
- [x] `B05` s2 — Disclaimer
- [x] `B05` s3 — A definition
- [x] `B05` s4 — You already know a number of techniques to prove something in the blockchain
- [x] `B05` s5 — How to prove a Block has not been modified?
- [x] `B05` s6 — How to prove a transaction is in a block efficiently?
- [x] `B05` s7 — How to prove you are eligible?
- [x] `B05` s8 — Succinct Non-Interactive ARgument of Knowledge
- [x] `B05` s9 — What is a SNARK?
- [x] `B05` s10-11 — Interactive Argument Systems
- [x] `B05` s12 — (non-interactive) Preprocessing argument systems
- [x] `B05` s13 — statement: I know where is
- [x] `B05` s14 — sP
- [x] `B05` s15 — SNARK: a Succinct ARgument of Knowledge
- [x] `B05` s16 — The trivial argument system
- [x] `B05` s17 — Types of pre-processing
- [x] `B05` s18 — A fast evolution
- [x] `B05` s19 — Commitment
- [x] `B05` s20 — SNARK friendly hash functions
- [x] `B05` s21 — Remix: a convenient tool to experiment
- [x] `B05` s22 — Poseidon in Circom
- [x] `B05` s23 — SAH256 in Circom
- [x] `B05` s24 — Snark friendly effects
- [x] `B05` s25 — Compute SHA256 in python
- [x] `B05` s26 — We do not want to trust, we want a proof.
- [x] `B05` s27 — From Web to Web3.0: TLS Notary
- [x] `B05` s28 — ZKVM: prove the correct execution of code
- [x] `B05` s29 — Smart Contracts to verify the proof
- [x] `B05` s30 — Image Authenticity is important
- [x] `B05` s31 — Proof of Provenance
- [x] `B05` s32 — ZK-Snark for images
- [x] `B05` s33 — Our Results
- [x] `B05` s34 — Key idea: image tiling
- [x] `B05` s35 — SHAxxx
- [x] `B05` s36 — Application: NFT for Confidential Assets
- [x] `B05` s37 — Proof the ownership of encrypted asset
- [x] `B05` s38 — Fair exchange of confidential assets over a Blockchain
- [x] `B05` s39 — (untitled / figure only)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: motivation (ZKP definition; hash chain, Merkle proof, VRF and their limits); argument systems (circuits, interactive systems, cave, non-interactive preprocessing, trivial system, SNARK definition, setup types, systems table); commitments and SNARK-friendly hashes (Circom Poseidon listing, SHA-256 bit-ordering Python, constraint table); applications (TLS Notary, zkVM, on-chain verifier); image authenticity (provenance, tiling, results table); confidential NFTs (ownership proof, fair exchange, gas table); end matter (8 exercises).
- Verified: slide 24 numbers (Poseidon 240 constraints/1 public input vs SHA-256 29078/256; r1cs 109.96 KB vs 8079.13 KB; compile 1.45 s vs 4.85 s); Python SHA-256(5,77) = f7f8e3e0..., matching the first bits on slide 23 (the slide's bit list has one extra '0' in a row, a transcription typo); slide 39 gas table ratio fee/gas is constant (~4.17e-5 USD/gas). Slide 18 table columns reconstructed from the text digest (proof size, size of S_P, verifier time, trusted setup) following the Boneh/zkhack source.
- Slide ambiguities: slide 15 writes time(V)=O(|x|, log(|C|,lambda)), read as O(|x|, log|C|, lambda). Slide 14 (Where-is-Waldo cartoon with sheet/scissors/compass) is not self-explanatory; a physical analogy is given in a Beyond-the-course remark. Slide 38 flow: interpretation of the complaint path (match -> sale completes, mismatch -> NFT burned, bid refunded) follows the slide text; the existence of a complaint deadline is NOT on the slide (noted in solution).
- Extras flagged Beyond the course: soundness repetition and Fiat-Shamir, BN254 public-input size estimate (~64 B per input), eligibility design (nullifier + Merkle tree), VRF description kept short. EIP-170 limit 24576 B stated.
- No raster extraction (Circom/Remix screenshots re-presented as a table); REGISTRY untouched. Slides 2, 8, 26, 30 decorative parts omitted (Snark poem image, oracle stock images, C2PA member logos).
- cref has no format for lstlisting: Listing~\ref used.

### Review 2026-11-13
Method: re-read all B05 slides (text + images s18, 24, 33-35, 39); recomputed: Merkle proofs (2048 -> 11 hashes = 352 B; 3000 -> 12 hashes = 384 B, ratio 1953), cave errors (2^-20 = 9.5e-7, 2^-40 = 9.1e-13), repetition counts (30 and 19 rounds), BN254 estimate (256 x 64 B = 16 KB), SHA-256(5,77) = f7f8e3e054f47f55... with leading bits 1111 0111 1111 1000 1110 0011 1110 0000 (matches the chapter), Poseidon/SHA-256 ratios (121, 119, 73.5, 3.3), gas table fee/gas constant (~4.17e-5 USD/gas), L2 column consistent, complain/confirm = 23.6, ZK-IMG/TilesProof memory ratio 20.8. Slide-18 and slide-35 tables match. Lint 0/0; private build clean.
- (no ERROR found)
- Fixed: memory plot maximum "about 17 GB" -> "about 18 GB" (slide 39 plot reaches ~17.9 GB).
- WARN: Poseidon(5,77) value 6008...7656 on the slide could not be recomputed here (no circomlib); the chapter only quotes it as in the slide.
- WARN: BN254 estimate, Fiat-Shamir, eligibility design are Beyond-the-course and flagged; fine. Hiding of a hash commitment is argued from preimage resistance + entropy of r: informal (real proof needs a hiding assumption on H); acceptable at this level.
- NIT: fair exchange (d) complaint deadline is correctly flagged as not on the slide.
- Fixed directly: only the 17->18 GB number.
Status set to reviewed.

## Material update 26/11/2026 (new PDFs; earlier slide numbers in this file refer to the old decks)

- [x] new PDF identical in substance; source file renamed only
