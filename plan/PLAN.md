# Master plan

Goal: a print-ready, self-contained study book (~520 body pages + appendices) for the DDS written exam. Built chapter by chapter by Claude sessions following `CLAUDE.md`.

## Structure
- **Part 1** — Foundations of Dependable Distributed Systems
- **Part 2** — Time, Order and Coordination
- **Part 3** — Agreement among Crash-Prone Processes
- **Part 4** — Replication, Registers and Consistency
- **Part 5** — Byzantine Fault Tolerance
- **Part 6** — Information Dissemination
- **Part 7** — Blockchain and Web3
- **Part 8** — Quantitative Evaluation of Dependability and Performance
- Front matter: title page, Preface (how to use the book, exam strategy), Notation and Conventions.
- Appendices: **A** Exam handbook, **B** Past exams and sheets fully solved, **C** Catalogue of abstractions and algorithms, **D** Formula and threshold sheet.
- Back matter: references, index of terms.

## Chapters (target pages include ~6 pages of end matter)

| # | Title | Pages | Sources |
|---|---|---|---|
| 1 | Distributed Systems and Dependability | 21 | L01 8-50, B00 1-13, Q24 2-8, Q22A 2-3 |
| 2 | Abstractions and System Models | 16 | L02 1-34, B03 8-14 |
| 3 | Point-to-Point Links | 12 | L02 35-46, EX1 3 |
| 4 | Physical Time and Clock Synchronisation | 16 | L04 1-40, EX1 1 |
| 5 | Logical Time: Happened-Before, Lamport and Vector Clocks | 12 | L05 2-15, EX1 1-2 |
| 6 | Distributed Mutual Exclusion | 21 | L05 16-46, L06 1-32, EX2 3-5 |
| 7 | Failure Detectors and Leader Election | 16 | L07 1-40, EX2 1-2, EX3 1 |
| 8 | Broadcast Abstractions: BEB, Reliable and Uniform Reliable Broadcast | 15 | L09 1-34, EX2 3, EX3 1-3, XA 1-3, XB 1-3 |
| 9 | Consensus and the FLP Impossibility | 14 | L11 1-20, L12 1-2, B03 15-23 |
| 10 | Paxos | 15 | L12 3-37 |
| 11 | Ordered Broadcast: FIFO, Causal and Total Order | 23 | L13 1-40, L14 1-34, EX4 1-3, EX3 1,3, XA 1-3, XB 1-3 |
| 12 | Replication and Consistency Criteria | 15 | L15 1-25, L18 10-18, XB 3 |
| 13 | Shared Registers: Safe, Regular and Atomic | 23 | L16 1-77, L01 7, XA 1-2, XB 1-2, EX4 2-3 |
| 14 | Scaling Data Systems: CAP, PACELC and Weaker Consistency | 16 | L18 1-9, L18 19-51 |
| 15 | Byzantine Faults: Authenticated Links and Byzantine Broadcast | 12 | L19 1-20, L26 1-68, XA 3 |
| 16 | Byzantine-Tolerant Registers | 13 | L20 1-24 |
| 17 | Byzantine Consensus and the Generals Problem | 16 | L21 1-23, B03 24-42 |
| 18 | Publish/Subscribe and Event Notification Services | 18 | L22 1-49, XA 3, XB 3 |
| 19 | Blockchain Foundations: Trust, Transactions and Ledgers | 24 | B00 1-13, B01 1-53, B02 2-7, 52-59, B03 1-6 |
| 20 | Cryptographic Building Blocks and the Bitcoin Data Model | 17 | B02 8-51 |
| 21 | Proof of Work and Nakamoto Consensus | 23 | B03 43-104, B03S 1-17 |
| 22 | Proof of Stake, Algorand and DAG-Based Ledgers | 21 | B03 105-183 |
| 23 | Smart Contracts and the Ethereum Virtual Machine | 24 | B04 1-69, B01 44-50 |
| 24 | Solidity, Tokens and Decentralised Applications | 18 | B04S 1-49, B07 1-14 |
| 26 | SLAs, Performance Requirements and Capacity Planning | 13 | Q22A 1-25 |
| 27 | Workload Characterisation and Modelling | 15 | Q22B 1-35 |
| 28 | Performance Models: Operational Laws and Queueing Theory | 20 | Q23A 1-60 |
| 29 | System Simulation and Discrete-Event Simulation Tools | 16 | Q23B 1-41 |
| 30 | Quantitative Dependability Evaluation | 21 | Q24 1-67 |

`material/` holds the 2026-2027 edition (see `plan/SLIDES_2026_UPDATE.md` and `plan/sources.json`). The exercise sheets, the past exams and the safety-and-liveness deck belong to the previous edition; the book keeps them, and their digests are in `sources/`.

## Recommended writing order

1. ch01 → ch03 (foundations; fixes notation). Then write `frontmatter/02_notation.tex`.
2. ch04 → ch07, ch08 → ch11 (the exam core), ch12 → ch14, ch15 → ch18. Highest exam yield first if time is short: **ch08, ch11, ch13, ch07, ch12, ch18**.
3. Blockchain: ch19 → ch24 (there is no ch25: the zero-knowledge chapter was removed with the 2026-2027 material, and file names and labels were not renumbered). Evaluation: ch26 → ch30. (Independent of Parts I–VI except references; can run in parallel sessions.)
4. Appendices A–D, then Preface. Finally a **whole-book pass**: consistency of notation, cross-references, index, list of thresholds, print proof.

## Workflow per chapter
write (`/write-chapter N`) → gates (lint/build/figures) → review (`/review-chapter N`) → fixes → user sign-off (`Status: final`). Track with `make status`.

## Definition of done (chapter)
`CLAUDE.md` §6–§7 satisfied; lint 0 errors/0 warnings you cannot justify; coverage checklist 100%; reviewer findings resolved; builds in colour and grey.

## Definition of done (book)
All chapters `reviewed`; appendices written; preface/notation done; `make` and `make print` clean; bibliography only verified entries; index sensible (≥ 15 terms per chapter); front-to-back read of Part I and one exam chapter by the owner.

## Print checklist
`settings.tex`: `\printbwtrue \printmodetrue \showtodofalse` (or `make print`). Place the Sapienza crest at `assets/logos/sapienza_logo.pdf` (optional; title page degrades gracefully). A4, two-sided, chapters open on right pages; binding margin 3.0 cm inner. Export `build/main_print.pdf`.
