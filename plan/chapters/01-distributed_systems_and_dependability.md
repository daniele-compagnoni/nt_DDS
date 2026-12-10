# Chapter 1 — Distributed Systems and Dependability

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch01_distributed_systems_and_dependability.tex`
- **Part 1:** Foundations of Dependable Distributed Systems
- **Prerequisites (read their text first):** none
- **Target size:** ~21 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 65 lecture slides/pages. Fewer than 15 is almost certainly incomplete; more than 29 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L01` pages/slides **8-50** — core: DS definitions, challenges, dependability taxonomy *(file: `material/DDS-Lecture1-Introduction.pdf`)*
- `B00` pages/slides **1-13** — centralised vs decentralised trust (motivation for blockchain) *(file: `material/Intro DDS_ Blockchain and Dependability.pptx`)*
- `Q24` pages/slides **2-8** — recap of dependability attributes/threats/means *(file: `material/DDS-Lecture24-DEPENDABILITY_EVALUATION.pptx`)*
- `Q22A` pages/slides **2-3** — dependability = functionality + performance *(file: `material/DDS-Lecture22A-CAPACITY_PLANNING.pptx`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

- Define a distributed system and contrast it with a concurrent (shared-memory) one
- State the definition of dependability (both formulations in the slides) and the notions of correct service, failure, outage, restoration
- Recite the dependability tree: attributes, threats (fault-error-failure chain), means
- Explain each challenge of DS design: heterogeneity, openness, security, scalability, fault tolerance, concurrency, transparency
- Explain why trusting a single server is a dependability and security problem

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **From concurrent to distributed systems** — shared memory vs message passing; definitions of DS from different authors and the points they share; why build DS; examples; middleware; primary goal (overcome limitations of single machines); trends (pervasive networking, mobile/ubiquitous, multimedia, utility computing)
2. **Dependability** — definition 1 (trust) and 2 (failure frequency/severity); system, environment, service, correct service, functional + performance specification; failure, outage, restoration timeline
3. **The dependability tree** — attributes (availability, reliability, safety, integrity, maintainability) + secondary (robustness) + security attributes; threats: fault -> error -> failure, internal/external, life-cycle (development vs use faults); means: prevention, tolerance, removal, forecasting
4. **Challenges of dependable distributed systems** — heterogeneity, openness, security, scalability (and the scaling techniques), concurrency, transparency (all types listed on the slides)
5. **Why trust is the real problem** — network architectures; the server as a black box; consequences of centralised services; can we avoid trusted third parties? (forward reference to Part VII)
6. **Roadmap of the book** — how the parts connect; which abstraction answers which challenge
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- definitions: distributed system, dependability, service failure, fault/error/failure, each attribute, each mean
- table: attributes vs one-line meaning vs example vs metric (forward ref ch29)
- one worked 'chain of causation' example: a fault becoming an error becoming a failure
- table: transparency types with an example each

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: fault->error->failure chain with 'activation' and 'propagation'
- [x] TikZ: service timeline (correct / incorrect / restoration, outage intervals)
- [x] TikZ: dependability tree (attributes / threats / means)
- [x] extract: any photo/screenshot only if informative (L01 examples slides 15-17)

## Beyond the slides (the notes must be more complete than the lectures)

- Link each attribute to a formula or metric used later (availability = MTTF/(MTTF+MTTR), reliability R(t))
- Give the standard taxonomy of faults (accidental vs malicious, permanent/transient/intermittent) clearly marked as background beyond the slides
- Give 3 real-world incidents/examples per attribute (keep factual, generic)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Past exam A Ex1 asked: definition of dependability + attributes + main techniques. Expect an essay question: write a 1-page model answer in the chapter.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XA Ex1 (full model answer)
- Classify given scenarios as fault/error/failure
- Pick which attribute is violated in a scenario
- Match means (prevention/tolerance/removal/forecasting) with techniques

## Cross-references

Forward/backward links to: ch02 (models), ch29 (quantitative), ch19 (trust)

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `L01` p8 — Distributed Systems
- [x] `L01` p9-11 — From concurrent to distributed
- [x] `L01` p12 — Definitions
- [x] `L01` p13 — Common points across definitions
- [x] `L01` p14 — Why Distributed Systems?
- [x] `L01` p15 — Distributed Systems: examples
- [x] `L01` p16-17 — Distributed Systems
- [x] `L01` p18 — Middleware and distributed
- [x] `L01` p19-20 — Primary Goal: Overcome the limitation
- [x] `L01` p21 — Trends in Distributed Systems
- [x] `L01` p22 — Pervasive networking and the
- [x] `L01` p23 — Mobile and Ubiquitous Computing
- [x] `L01` p24 — Distributed Multimedia Systems
- [x] `L01` p25 — Distributed computing as a utility
- [x] `L01` p26 — Dependability
- [x] `L01` p27 — Dependability Definition
- [x] `L01` p28 — An Alternative Dependability
- [x] `L01` p29-30 — Service Failure
- [x] `L01` p31 — Dependability Attributes (or
- [x] `L01` p32 — Secondary Dependability
- [x] `L01` p33 — Failures, Errors and Faults
- [x] `L01` p34 — The Means to Attain Dependability
- [x] `L01` p35 — Threats to Dependability during its
- [x] `L01` p36 — Dependable Distributed Systems
- [x] `L01` p37 — Heterogeneity
- [x] `L01` p38 — Openness
- [x] `L01` p39 — Openess
- [x] `L01` p40 — Security
- [x] `L01` p41 — Secondary Security Attributes
- [x] `L01` p42 — Dependability & Security
- [x] `L01` p43-46 — Scalability
- [x] `L01` p47 — Concurrency
- [x] `L01` p48-49 — Transparency
- [x] `L01` p50 — What will you learn?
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
- [x] `Q24` s2 — Recall: Very Basics for Dependability Evaluation
- [x] `Q24` s3 — Recalls: Dependability
- [x] `Q24` s4 — Recalls: Threats
- [x] `Q24` s5 — Recalls: Means
- [x] `Q24` s6 — Example: Registers
- [x] `Q24` s7 — Downtime Cost
- [x] `Q24` s8 — Why (again) fault tolerance?
- [x] `Q22A` s2 — Dependability
- [x] `Q22A` s3 — (untitled / figure only)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Sources read: L01 pp.8-50 (text digest + page renders of 31-35), B00 s1-13, Q24 s2-8, Q22A s2-3 (text digests; picture-only slides B00 s6/s10/s12 omitted: market-share chart, GIF).
- Omitted deliberately: L01 pp.1-7 and 51 (course logistics, references), Statista URL slide.
- Added beyond slides (flagged): fault taxonomy (accidental/malicious, permanent/transient/intermittent), MTTF/MTTR availability, 1-(1-p)^N scale example, Baran architectures figure, roadmap table.
- Q24 s6 'Example: Registers' is two images (not rendered here); replaced by own example of means applied to a replicated register.
- Notes: L01 lists 'Availability/Integrity' under both dependability and security; kept both, explained qualifier (improper vs unauthorised).
- Figures: all TikZ (no extraction). Extraction of L01 p15-17 photos skipped (decorative).
- Ch01 uses forward labels to ch:modelling_distributed_systems (ch02) and others; verify when those chapters exist.

### Review 2026-11-13
Re-read L01 8-50 (all page images), Q24 s4-6, B00 s1-13, Q22A s2-3 against the chapter; lint 0/0, private build clean.
- No ERROR found: all definitions (dep1/dep2, correct service, attributes, secondary, security attributes, fault/error/failure, means, openness table, transparency table) match the slides; numeric examples recomputed (43070/43200, 500/502, 35 h/year, 1-e^-1, 1000/1004, MTTR 0.1 h, 10 failures/day) correct.
- FIXED (WARN): slide L01 p49 warning (performance of a distributed solution is not always better than a centralised one) was missing: added to the transparency pitfall. Q24 s8 quote now attributed to the course ("at Google's scale").
- WARN (not fixed): life-cycle figure omits the slide's 'Maintenance' and 'Review' phases (text mentions them); Beyond-brief item '3 real-world incidents per attribute' not provided (table gives one example each); Q24 s6 register example replaced by own text (slide shows Read-One Write-All with P vs Majority Voting: could mention both).
- NIT: ch01 TF has only 7 items (>=6 OK).

**Update 10/12/2026 (2026-2027 material).** Removed the section on trust in a single server (no longer in the introduction). Added data-centre topologies (L01 pp. 32-33) and the maintenance cost curve (L01 p44).
