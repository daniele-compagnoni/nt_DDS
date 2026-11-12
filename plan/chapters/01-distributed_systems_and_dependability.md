# Chapter 1 — Distributed Systems and Dependability

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch01_distributed_systems_and_dependability.tex`
- **Part 1:** Foundations of Dependable Distributed Systems
- **Prerequisites (read their text first):** none
- **Target size:** ~21 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 65 lecture slides/pages. Fewer than 15 is almost certainly incomplete; more than 29 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L01` pages/slides **8-50** — core: DS definitions, challenges, dependability taxonomy *(file: `material/DDS-Lecture1-Introduction.pdf`)*
- `B00` pages/slides **1-13** — centralised vs decentralised trust (motivation for blockchain) *(file: `material/Intro DDS_ Blockchain and Dependability.pptx`)*
- `Q24` pages/slides **2-8** — recap of dependability attributes/threats/means *(file: `material/DDS-Lecture24-DEPENDABILITY_EVALUATION.pptx`)*
- `Q22A` pages/slides **2-3** — dependability = functionality + performance *(file: `material/DDS-Lecture22A-CAPACITY_PLANNING.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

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

- [ ] TikZ: fault->error->failure chain with 'activation' and 'propagation'
- [ ] TikZ: service timeline (correct / incorrect / restoration, outage intervals)
- [ ] TikZ: dependability tree (attributes / threats / means)
- [ ] extract: any photo/screenshot only if informative (L01 examples slides 15-17)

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

- [ ] `L01` p8 — Distributed Systems
- [ ] `L01` p9-11 — From concurrent to distributed
- [ ] `L01` p12 — Definitions
- [ ] `L01` p13 — Common points across definitions
- [ ] `L01` p14 — Why Distributed Systems?
- [ ] `L01` p15 — Distributed Systems: examples
- [ ] `L01` p16-17 — Distributed Systems
- [ ] `L01` p18 — Middleware and distributed
- [ ] `L01` p19-20 — Primary Goal: Overcome the limitation
- [ ] `L01` p21 — Trends in Distributed Systems
- [ ] `L01` p22 — Pervasive networking and the
- [ ] `L01` p23 — Mobile and Ubiquitous Computing
- [ ] `L01` p24 — Distributed Multimedia Systems
- [ ] `L01` p25 — Distributed computing as a utility
- [ ] `L01` p26 — Dependability
- [ ] `L01` p27 — Dependability Definition
- [ ] `L01` p28 — An Alternative Dependability
- [ ] `L01` p29-30 — Service Failure
- [ ] `L01` p31 — Dependability Attributes (or
- [ ] `L01` p32 — Secondary Dependability
- [ ] `L01` p33 — Failures, Errors and Faults
- [ ] `L01` p34 — The Means to Attain Dependability
- [ ] `L01` p35 — Threats to Dependability during its
- [ ] `L01` p36 — Dependable Distributed Systems
- [ ] `L01` p37 — Heterogeneity
- [ ] `L01` p38 — Openness
- [ ] `L01` p39 — Openess
- [ ] `L01` p40 — Security
- [ ] `L01` p41 — Secondary Security Attributes
- [ ] `L01` p42 — Dependability & Security
- [ ] `L01` p43-46 — Scalability
- [ ] `L01` p47 — Concurrency
- [ ] `L01` p48-49 — Transparency
- [ ] `L01` p50 — What will you learn?
- [ ] `B00` s1 — Introduction to DDS: Blockchain and Dependability
- [ ] `B00` s2 — Network Architectures
- [ ] `B00` s3 — Dependability in “Distributed” Systems
- [ ] `B00` s4 — Dependability Evaluation
- [ ] `B00` s5 — Examples of dominant distributed systems
- [ ] `B00` s6 — (untitled / figure only)
- [ ] `B00` s7 — Fact
- [ ] `B00` s8 — The server is a black box
- [ ] `B00` s9 — Consequence
- [ ] `B00` s10 — https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-inf
- [ ] `B00` s11 — Status quo in centralized services
- [ ] `B00` s12 — Can we overcome the need of trust in third parties intrinsic in centralized serv
- [ ] `B00` s13 — Note
- [ ] `Q24` s2 — Recall: Very Basics for Dependability Evaluation
- [ ] `Q24` s3 — Recalls: Dependability
- [ ] `Q24` s4 — Recalls: Threats
- [ ] `Q24` s5 — Recalls: Means
- [ ] `Q24` s6 — Example: Registers
- [ ] `Q24` s7 — Downtime Cost
- [ ] `Q24` s8 — Why (again) fault tolerance?
- [ ] `Q22A` s2 — Dependability
- [ ] `Q22A` s3 — (untitled / figure only)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
