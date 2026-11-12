# Chapter 25 — Zero-Knowledge Proofs and SNARKs

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch25_zero_knowledge_proofs.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch20
- **Target size:** ~16 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 39 lecture slides/pages. Fewer than 10 is almost certainly incomplete; more than 24 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B05` pages/slides **1-39** — ZKP definition, SNARK, interactive and non-interactive arguments, circuits, applications to blockchains and images *(file: `material/DDS-5-Zero_Knowledge_Proofs.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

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

- [ ] TikZ: prover-verifier protocol flow
- [ ] TikZ: SNARK pipeline (circuit -> setup -> proof -> verify)
- [ ] extract: Circom screenshots (B05 s21-23) if informative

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

- [ ] `B05` s1 — Zero Knowledge Proofs a very gentle introduction!
- [ ] `B05` s2 — Disclaimer
- [ ] `B05` s3 — A definition
- [ ] `B05` s4 — You already know a number of techniques to prove something in the blockchain
- [ ] `B05` s5 — How to prove a Block has not been modified?
- [ ] `B05` s6 — How to prove a transaction is in a block efficiently?
- [ ] `B05` s7 — How to prove you are eligible?
- [ ] `B05` s8 — Succinct Non-Interactive ARgument of Knowledge
- [ ] `B05` s9 — What is a SNARK?
- [ ] `B05` s10-11 — Interactive Argument Systems
- [ ] `B05` s12 — (non-interactive) Preprocessing argument systems
- [ ] `B05` s13 — statement: I know where is
- [ ] `B05` s14 — sP
- [ ] `B05` s15 — SNARK: a Succinct ARgument of Knowledge
- [ ] `B05` s16 — The trivial argument system
- [ ] `B05` s17 — Types of pre-processing
- [ ] `B05` s18 — A fast evolution
- [ ] `B05` s19 — Commitment
- [ ] `B05` s20 — SNARK friendly hash functions
- [ ] `B05` s21 — Remix: a convenient tool to experiment
- [ ] `B05` s22 — Poseidon in Circom
- [ ] `B05` s23 — SAH256 in Circom
- [ ] `B05` s24 — Snark friendly effects
- [ ] `B05` s25 — Compute SHA256 in python
- [ ] `B05` s26 — We do not want to trust, we want a proof.
- [ ] `B05` s27 — From Web to Web3.0: TLS Notary
- [ ] `B05` s28 — ZKVM: prove the correct execution of code
- [ ] `B05` s29 — Smart Contracts to verify the proof
- [ ] `B05` s30 — Image Authenticity is important
- [ ] `B05` s31 — Proof of Provenance
- [ ] `B05` s32 — ZK-Snark for images
- [ ] `B05` s33 — Our Results
- [ ] `B05` s34 — Key idea: image tiling
- [ ] `B05` s35 — SHAxxx
- [ ] `B05` s36 — Application: NFT for Confidential Assets
- [ ] `B05` s37 — Proof the ownership of encrypted asset
- [ ] `B05` s38 — Fair exchange of confidential assets over a Blockchain
- [ ] `B05` s39 — (untitled / figure only)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
