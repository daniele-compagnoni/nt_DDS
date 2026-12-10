# Slides 2026-2027 against the book: discrepancies

Analysis date: 10/12/2026. Siena is left out of the comparison.

## Status: implemented (10/12/2026)

| Item | Done |
|---|---|
| A1 | new section in ch15 (with C1-C5), entries in appendices A, C, D |
| A2 | exercise in ch13, key in appendix B, `EXAM_MAP.md` |
| A3, A4 | ch26 |
| A5 | ch28 |
| A6, A7 | ch01 |
| B1 | ch25 removed (printed chapters 26-30 are now numbered 25-29; file names unchanged) |
| B2 | **kept**: the current consensus deck still hands over to "Safety and Liveness of Bitcoin" (its slide 101) |
| B3 | removed: the ch01 section and the "status quo" subsection of ch19. **Kept**: black box versus white box, network architectures, trust versus consensus, which are still in blockchain deck 1 (as pictures) |
| B4 | kept |
| D | `sources.json`, `chapters.json`, `PLAN.md`, briefs, lecture numbers updated; L26, L01, Q22A, Q23A re-extracted |

The text below is the original analysis.

## How this was checked

- Decks that were already PDFs: compared page by page (text diff and image diff) with the old renders in `sources/`.
- Former PPTX decks (Lectures 21-25) and the new Lecture 26: no old renders to diff against, so the new pages were read on contact sheets and the book was searched for each candidate gap. Items marked "covered" rest on keyword search and section headings, not a line-by-line re-read.
- Unchanged decks were **not** re-audited against the chapters.

## Verdict by deck

| New file | Old id | Chapters | Change |
|---|---|---|---|
| Lecture 1 | L01 | ch01 | small additions (A2, A6, A7) |
| Lectures 3&4, 5, 5B, 6, 7, 8&9 | L02-L09 | ch02-ch08 | none of substance |
| Lecture 10 | L11 | ch09 | one new flooding trace, already in the book (Decide(5)) |
| Lectures 11, 12, 13, 14, 15&16, 17, 18, 19, 20 | L12-L22 | ch10-ch13, ch15-ch18 | none of substance |
| Lecture 27 | L18 | ch12, ch14 | none of substance |
| Lecture 21 | B00 | ch01, ch19 | **rewritten**: trust material removed (B3), roadmap added |
| Lecture 22A | Q22A | ch26 | additions (A3, A4) |
| Lecture 22B | Q22B | ch27 | roadmap and a link only |
| Lecture 23 | Q23A | ch28 | one addition (A5) |
| Lecture 24 | Q24 | ch30 | covered; chaos engineering is under "Extra Material", as in the book |
| Lecture 25 | Q23B | ch29 | covered |
| **Lecture 26** | none | **none** | **new topic, absent from the book (A1)** |
| 1-4_BLKC, 5_BLKC_Solidity, 6_BLKC_WEB3 | B01-B04S, B07 | ch19-ch24 | none of substance |

## A. Missing from the book

### A1. Byzantine reliable communication on graph networks (Lecture 26, 68 pages) - HIGH

Nothing in the book: no hit for Dolev, CPA, MKLO, node-disjoint paths or locally bounded.

| Item | Pages |
|---|---|
| Globally bounded versus locally bounded Byzantine failures | 4-6 |
| Reliable Communication specification: Safety, Liveness (correct sender only) and four examples | 10-23 |
| Dolev: system model (asynchronous, authenticated perfect links, global bound f, unknown topology), flooding | 24-28 |
| Why "first message received" and "most frequent message" fail | 29-36 |
| Node-disjoint paths; f+1 disjoint paths certify a message | 37-44 |
| k-vertex-connectivity; why 2f+1 | 45-49 |
| Dolev's algorithm; O(n!) messages; delivery check NP-complete | 50 |
| Conditions for Dolev: necessary, sufficient, strict | 51 |
| CPA: system model (local bound), algorithm, run on 8 nodes | 52-59 |
| Minimum k-level ordering (MKLO): construction, conditions, three examples | 60-67 |

Proposed place: a new section of ch15, after the flooding section (a new chapter would renumber the book). Needs two algorithms, a module, TikZ graphs, exercises (run CPA, build an MKLO, find disjoint paths), and entries in appendices C and D.

### A2. Sample exam question on registers (Lecture 1, page 7) - HIGH

Ten true/false statements on safe, regular, atomic and SRSW registers, shown as an example of the exam. Add to ch13 (exercise with solutions), appendix B, and `EXAM_MAP.md`.

1. A read not concurrent with any write must return the value of the most recently completed write.
2. A safe register guarantees that every read returns the latest completed write, even if concurrent with a write.
3. An atomic register guarantees a single sequential history that preserves the real-time order of non-overlapping operations.
4. Every regular register is atomic.
5. A single-reader single-writer register allows multiple processes to write concurrently.
6. If no operations are concurrent, safe, regular and atomic registers behave identically.
7. If two reads overlap the same write, an atomic register allows the first to return the new value and the second the old one.
8. Two consecutive reads not concurrent with any write return the same value unless a write completed between them.
9. If an implementation never allows concurrent writes, every regular register is automatically atomic.
10. A regular register may return different values to two concurrent reads that overlap the same write.

Statement 7 needs care: the answer depends on whether the two reads are sequential ("first", "second").

### A3-A7. Smaller additions

| # | Content | Source | Chapter | Priority |
|---|---|---|---|---|
| A3 | Conceptual model: objectives, dependability attributes, measures and metrics, KPIs and targets, monitoring. Example: A = 718/720 = 99.72 % against a 99.5 % target. "KPI" never appears in the book | 22A p8-9 | ch26 | medium |
| A4 | Table of example SLAs (video streaming, web, VoIP, gaming, cloud storage, IoT) with metric and target | 22A p11 | ch26 | low |
| A5 | M/M/k in the real world: heavy-tailed service times and head-of-line blocking, fault tolerance, physical scaling limits, energy, parallelism without parallel programming | 23 p47 | ch28 | medium |
| A6 | Preventive, predictive and reactive maintenance: cost curve with an optimum | L1 p44, L21 p11 | ch01 | low |
| A7 | Data centres: three-tier versus spine-leaf | L1 p32-33 | ch01 | low |

Not worth adding (log only): data-growth charts (L1 p16), the BurstGPT link (22B p9), the SimPy "Blockchain Minimal" notebook link (25 p27), the DEP1-DEP6 roadmap slides.

## B. In the book but not in the new slides

Recommendation for all: **keep, and label** as not in the current material until the final syllabus is published.

| # | In the book | Why it looks extra | Confidence it was dropped |
|---|---|---|---|
| B1 | ch25, Zero-knowledge proofs and SNARKs (whole chapter) | no ZKP deck; blockchain decks now run 1-6 with no gap; no mention of zero knowledge in any new PDF's text | high |
| B2 | ch21, section "Safety and liveness of Bitcoin" (`sec:ch21-sl`) | the old deck 3.5 is not in the set | medium to high |
| B3 | ch01 "Why trust is the real problem"; ch19 status quo and black box versus white box | slides removed from the new Lecture 21. Network architectures and censorship still appear in blockchain deck 1 | medium |
| B4 | Exercise sheets 1-4, past exams A and B (appendix B and many exercises) | not in the folder. They are past material, not dropped topics: keep without a label | - |

## C. Treated differently, or slide problems to settle while implementing

| # | Issue | Proposed handling |
|---|---|---|
| C1 | Dolev pseudocode (26 p50): `paths` is not kept per message, so paths carrying different contents could be counted together and break Safety. There is also no cycle check, so forwarding never stops | give a corrected version, remark on the difference |
| C2 | Dolev conditions (26 p51) list f+1 connectivity as necessary and 2f+1 as sufficient. For worst-case placement, the classical result is that 2f+1 is both (textbook knowledge, not on the slides) | course version, plus a "Beyond the course" remark |
| C3 | 26 p49 calls connectivity the "maximum number of disjoint paths between two nodes". It is the minimum over all pairs, consistent with p45 | use the p45 definition |
| C4 | MKLO examples: the graph on p67 lacks the edge 2-5 present on p66. Checked by script: on the p66 graph a 2-level ordering survives every single removal; on the p67 graph it fails when node 4 is removed | draw them as two different graphs and say so |
| C5 | ch15 flooding algorithm (past exam A) resembles CPA but is not the same: it trusts any copy whose claimed origin is a neighbour, while CPA delivers directly only what comes from the source itself, and counts f+1 distinct neighbours under a local bound | comparison table in the new section |

## D. Bookkeeping

- `plan/sources.json`, `plan/chapters.json`, the briefs and `sources/` still point to the old file names. Lecture 26 needs a new id and extraction.
- Lecture numbers changed (consensus 11 to 10, Paxos 12 to 11, CAP 18 to 27, pub/sub 22 to 20, and so on): update `\chaptersources`, `\figsource` captions and `assets/figures/REGISTRY.tsv`.
- Possibly more decks are coming: Lecture 26 is titled "Lecture 27" inside, Lecture 27 is titled "Lecture 29", and the exercise lectures are absent.
- The six old PPTX files show as deleted in git (unstaged).

## Suggested order

1. A1 (with C1-C5)
2. A2
3. B1-B3 labels
4. A5, A3, then A4, A6, A7
5. D
