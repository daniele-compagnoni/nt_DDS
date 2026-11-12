# Chapter 28 — Performance Models: Operational Laws and Queueing Theory

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch28_performance_models_and_queueing.tex`
- **Part 8:** Quantitative Evaluation of Dependability and Performance
- **Prerequisites (read their text first):** ch27
- **Target size:** ~20 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 60 lecture slides/pages. Fewer than 14 is almost certainly incomplete; more than 28 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `Q23A` pages/slides **1-60** — operational laws, utilisation/Little laws, M/M/1, M/M/k, Kendall notation, Jackson networks, bottlenecks, closed networks *(file: `material/DDS-Lecture23-BUILDING_A_PERFORMANCE_MODEL-1.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Define measurable quantities (arrivals, completions, busy time) and derive Utilisation Law, Little's Law, forced-flow/service-demand laws
- State the stability condition; compute performance measures of M/M/1 and M/M/k
- Use Kendall's notation; compare server organisations
- Analyse open Jackson networks: visits, service demand, residence time, bottleneck identification; multiple classes; closed networks (overview)
- Validate and calibrate performance models

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Performance evaluation approaches** — analytical vs simulation vs measurement; performance models; estimating performance; basics
2. **Measurable quantities and operational laws** — utilisation law, Little's law (4 slides), common performance measures, stability condition, recap table
3. **Arrivals and service** — deterministic vs random inter-arrival, service features, note for capacity planning
4. **Queueing models** — exponential distribution, M/M/1 (derivations, number of requests, response time), Kendall notation, M/M/k + approximation, comparing server organisations
5. **Queueing networks** — open Jackson networks, visits, service demand, response vs residence time, laws with visits, network performance indices, single queue analysis, bottleneck, multiple classes, closed networks
6. **Validation and calibration** — model validation and calibration
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- formula sheet: U=XS, N=XR (Little), M/M/1: rho, N=rho/(1-rho), R=S/(1-rho), ... (verify with slides)
- many numeric worked examples
- bottleneck analysis example with 3 stations
- table of Kendall notation examples

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] pgfplots: response time vs utilisation (hockey-stick)
- [ ] TikZ: open Jackson network with routing
- [ ] TikZ: queue with arrival/service/departure

## Beyond the slides (the notes must be more complete than the lectures)

- Derivation of M/M/1 steady state from balance equations
- Asymptotic bounds for closed networks (flag if absent)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Numeric problems: compute utilisation, response time, bottleneck; M/M/1 vs M/M/2.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- M/M/1 with given lambda, mu: U, N, R
- M/M/2 vs two M/M/1 with split traffic
- Jackson network: visits, demands, bottleneck
- Apply Little's law to a system
- Stability: what lambda saturates?

## Cross-references

Forward/backward links to: ch26, ch27, ch29

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `Q23A` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [ ] `Q23A` s2 — Recall: Ways to evaluate a system
- [ ] `Q23A` s3 — Recall: Very Basics for Dependability Evaluation
- [ ] `Q23A` s4 — Introduction
- [ ] `Q23A` s5-6 — How to do performance evaluation?
- [ ] `Q23A` s7 — Performance Models
- [ ] `Q23A` s8 — Performance model
- [ ] `Q23A` s9 — Estimating Performance
- [ ] `Q23A` s10 — Basics for performance evaluations
- [ ] `Q23A` s11-12 — Measurable Quantities
- [ ] `Q23A` s13 — Basic Relations (Valid for Every Performance Model)
- [ ] `Q23A` s14-15 — Utilization Law
- [ ] `Q23A` s16-19 — Little Law
- [ ] `Q23A` s20 — Common Performance Measures
- [ ] `Q23A` s21 — Stability condition
- [ ] `Q23A` s22 — Recap Operational Laws (valid for all performance models)
- [ ] `Q23A` s23 — Arrivals examples
- [ ] `Q23A` s24 — Deterministic Inter-arrival
- [ ] `Q23A` s25 — Random Inter-arrival
- [ ] `Q23A` s26 — Service Features
- [ ] `Q23A` s27 — Note for Capacity Planning
- [ ] `Q23A` s28 — Analytical Performance Model: Queuing Model
- [ ] `Q23A` s29 — Queuing Model
- [ ] `Q23A` s30 — Exponential Distribution
- [ ] `Q23A` s31 — Single Open Queue – M/M/1
- [ ] `Q23A` s32 — Note
- [ ] `Q23A` s33 — Single Open Queue – M/M/1
- [ ] `Q23A` s34 — Number of requests in the system
- [ ] `Q23A` s35 — In a single slide!!!!
- [ ] `Q23A` s36-37 — Single Open Queue – M/M/1
- [ ] `Q23A` s38-40 — Kendall's notation
- [ ] `Q23A` s41 — M/M/k
- [ ] `Q23A` s42 — Approximation of M/M/K
- [ ] `Q23A` s43 — Comparing Server Organizations in terms of Response time
- [ ] `Q23A` s44-45 — Comparing Server Organizations
- [ ] `Q23A` s46 — Queuing Networks
- [ ] `Q23A` s47 — Open Jackson Networks (simplified)
- [ ] `Q23A` s48 — Visits
- [ ] `Q23A` s49 — Service Demand
- [ ] `Q23A` s50 — Response Time and Residence Time
- [ ] `Q23A` s51 — Response, Residence, Service, and Demand
- [ ] `Q23A` s52 — Little and Utilization Laws with Visits
- [ ] `Q23A` s53-54 — Network Performance Indices
- [ ] `Q23A` s55 — Single Queue Analysis in Open Jackson Network
- [ ] `Q23A` s56 — Bottleneck Identification (open network)
- [ ] `Q23A` s57 — Open Jackson Networks - Multiple Classes
- [ ] `Q23A` s58 — Closed Networks
- [ ] `Q23A` s59 — Performance model validation and calibration
- [ ] `Q23A` s60 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
