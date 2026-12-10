# Chapter 26 — SLAs, Performance Requirements and Capacity Planning

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch26_slas_and_capacity_planning.tex`
- **Part 8:** Quantitative Evaluation of Dependability and Performance
- **Prerequisites (read their text first):** ch01
- **Target size:** ~13 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 25 lecture slides/pages. Fewer than 7 is almost certainly incomplete; more than 21 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `Q22A` pages/slides **1-25** — SLA/SLO/SLI, ways to evaluate a system, capacity planning methodology, elasticity, scalability *(file: `material/DDS-Lecture22A-CAPACITY_PLANNING.pptx`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] TikZ: capacity-planning methodology pipeline
- [x] TikZ: SLA life cycle
- [x] extract: any chart of users' response-time expectations if readable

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

- [x] `Q22A` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [x] `Q22A` s2 — Dependability
- [x] `Q22A` s3 — (untitled / figure only)
- [x] `Q22A` s4 — Example: online service
- [x] `Q22A` s5 — SLA life cycle
- [x] `Q22A` s6 — Why do performance affect correct service? Users' expectation
- [x] `Q22A` s7 — Ways to evaluate a system
- [x] `Q22A` s8 — Dependability Evaluation
- [x] `Q22A` s9 — How to achieve SLOs? Capacity Planning
- [x] `Q22A` s10-12 — Why Do Capacity Planning?
- [x] `Q22A` s13 — A methodology for Capacity Planning
- [x] `Q22A` s14 — Understanding the environment
- [x] `Q22A` s15 — Workload model
- [x] `Q22A` s16 — Performance model
- [x] `Q22A` s17 — Estimating performance measures
- [x] `Q22A` s18 — Parameters affecting performance metrics
- [x] `Q22A` s19 — Cost model
- [x] `Q22A` s20 — Cost/performance analysis
- [x] `Q22A` s21 — Elasticity
- [x] `Q22A` s22 — Elasticity Metrics
- [x] `Q22A` s23 — Scalability
- [x] `Q22A` s24 — Scalability: Vertical VS Horizontal
- [x] `Q22A` s25 — Reference

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Written: 17 pp (target 13 +25%: slightly over because of 5 figures and the end matter). Beyond the course (all flagged `Beyond the course`): series/parallel availability composition, error budget, normalised elasticity metrics, Amdahl's law. Extra exercises: elasticity trace, growth/saturation, availability composition.
- Slide notes: Q22A s4 writes `43170/43200=0.999 -> 99.93%`: the value is 0.99931 (99.93%); `In May` with a 30-day month (May has 31 days): kept 30-day convention, as the slide computes. s3/s6/s24 are mostly decorative images (SLA/SLO/SLI definition banner, Google Assistant/live/web icons, server photos): content re-expressed in text, no raster extracted. Elasticity metrics (s22) give only verbal definitions of accuracy and timing: areas O,U and times A,B used as on the slide; normalised versions flagged beyond the course. Provisioning plots (s10-11) redrawn with pgfplots. Typical utilisation <20%, rarely 30% taken from the slide (attributed to traditional data centres).
- Doubt: no numeric users' expectation thresholds on the slides, so none given (qualitative only).
- Cross-refs forward: ch:workload_modelling, ch:performance_models_and_queueing, ch:simulation, ch:dependability_evaluation.

### Review 2026-11-13
- Re-read Q22A s1-25 (images). All definitions, methodology flowchart (s13/s20), elasticity (s21-22) and scalability (s23-24) match. Recomputed in python: s4 numbers (43170/43200 = 0.99931), nines table (all cells), 99.95% = 21.6 min, growth example (7.27 / 9.61 months), exercises growth-ex (17.37 -> month 18; 24.68 -> month 25), compose (0.997901, 90.7 min; 0.998899, 47.6 min), Amdahl 5.26. All correct.
- ERROR: none. WARN: none. Lint 0/0, private build clean (undefined refs only to other chapters in the partial build).
- NIT: the evaluation-criteria table (tab:ch26-eval-criteria) comes from Q23A s6 (Jain Table 3.1), not Q22A; verified cell by cell. The Dependability-model arrow into performance prediction (Q22A s20) is mentioned in step 6 but not drawn in fig:ch26-cp-method (acceptable).
- Compito A/B (19/02/2025, material/DDS-Lecture23-Compito_A/B.pdf): checked fully; both contain only dependability/broadcast/registers/ordering/pub-sub/leader-election exercises, NO performance or capacity-planning item (Ex1 of A asks the definition of dependability, covered by ch01). Nothing missing for ch26-28.

**Update 10/12/2026 (2026-2027 material).** Added the objectives-to-KPI model and example (Q22A pp. 8-9) and the table of example SLAs (Q22A p11).
