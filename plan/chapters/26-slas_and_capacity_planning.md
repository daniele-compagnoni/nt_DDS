# Chapter 26 — SLAs, Performance Requirements and Capacity Planning

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch26_slas_and_capacity_planning.tex`
- **Part 8:** Quantitative Evaluation of Dependability and Performance
- **Prerequisites (read their text first):** ch01
- **Target size:** ~13 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 25 lecture slides/pages. Fewer than 7 is almost certainly incomplete; more than 21 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `Q22A` pages/slides **1-25** — SLA/SLO/SLI, ways to evaluate a system, capacity planning methodology, elasticity, scalability *(file: `material/DDS-Lecture22A-CAPACITY_PLANNING.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Define SLA, SLO, SLI and compute downtime budgets (nines)
- Explain why performance is part of correct service and how users' expectations differ
- Describe capacity planning and its methodology (environment, workload model, performance model, estimation, cost model, cost/performance analysis)
- Define elasticity (and metrics) and vertical vs horizontal scalability

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Dependability recalled** — functionality + performance, SLA lifecycle with runtime monitoring
2. **SLA, SLO, SLI** — worked online-service example with 99.5% SLA, 99.9% SLO, observed 99.93% (verify numbers on slide 4)
3. **Ways to evaluate a system** — modelling and measuring; dependability evaluation overview
4. **Capacity planning** — why do it, methodology steps 1-6, parameters affecting metrics
5. **Elasticity and scalability** — metrics, vertical vs horizontal scaling
6. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- table: SLA vs SLO vs SLI
- availability-to-downtime conversion table (99%, 99.9%, 99.99%, ...)
- capacity planning flowchart

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: capacity-planning methodology pipeline
- [ ] TikZ: SLA life cycle
- [ ] extract: any chart of users' response-time expectations if readable

## Beyond the slides (the notes must be more complete than the lectures)

- Error budget concept (one paragraph, flagged)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Define SLA/SLO/SLI; downtime computation.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Downtime allowed per month for 99.95%
- Classify statements as SLA/SLO/SLI
- Choose vertical vs horizontal scaling for a scenario
- List capacity planning steps for a given service

## Cross-references

Forward/backward links to: ch27, ch28, ch30

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `Q22A` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [ ] `Q22A` s2 — Dependability
- [ ] `Q22A` s3 — (untitled / figure only)
- [ ] `Q22A` s4 — Example: online service
- [ ] `Q22A` s5 — SLA life cycle
- [ ] `Q22A` s6 — Why do performance affect correct service? Users' expectation
- [ ] `Q22A` s7 — Ways to evaluate a system
- [ ] `Q22A` s8 — Dependability Evaluation
- [ ] `Q22A` s9 — How to achieve SLOs? Capacity Planning
- [ ] `Q22A` s10-12 — Why Do Capacity Planning?
- [ ] `Q22A` s13 — A methodology for Capacity Planning
- [ ] `Q22A` s14 — Understanding the environment
- [ ] `Q22A` s15 — Workload model
- [ ] `Q22A` s16 — Performance model
- [ ] `Q22A` s17 — Estimating performance measures
- [ ] `Q22A` s18 — Parameters affecting performance metrics
- [ ] `Q22A` s19 — Cost model
- [ ] `Q22A` s20 — Cost/performance analysis
- [ ] `Q22A` s21 — Elasticity
- [ ] `Q22A` s22 — Elasticity Metrics
- [ ] `Q22A` s23 — Scalability
- [ ] `Q22A` s24 — Scalability: Vertical VS Horizontal
- [ ] `Q22A` s25 — Reference

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
