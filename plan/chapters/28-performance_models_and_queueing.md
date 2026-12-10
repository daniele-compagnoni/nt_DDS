# Chapter 28 — Performance Models: Operational Laws and Queueing Theory

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch28_performance_models_and_queueing.tex`
- **Part 8:** Quantitative Evaluation of Dependability and Performance
- **Prerequisites (read their text first):** ch27
- **Target size:** ~20 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 60 lecture slides/pages. Fewer than 14 is almost certainly incomplete; more than 28 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `Q23A` pages/slides **1-60** — operational laws, utilisation/Little laws, M/M/1, M/M/k, Kendall notation, Jackson networks, bottlenecks, closed networks *(file: `material/DDS-Lecture23-BUILDING_A_PERFORMANCE_MODEL-1.pptx`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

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

- [x] pgfplots: response time vs utilisation (hockey-stick)
- [x] TikZ: open Jackson network with routing
- [x] TikZ: queue with arrival/service/departure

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

- [x] `Q23A` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [x] `Q23A` s2 — Recall: Ways to evaluate a system
- [x] `Q23A` s3 — Recall: Very Basics for Dependability Evaluation
- [x] `Q23A` s4 — Introduction
- [x] `Q23A` s5-6 — How to do performance evaluation?
- [x] `Q23A` s7 — Performance Models
- [x] `Q23A` s8 — Performance model
- [x] `Q23A` s9 — Estimating Performance
- [x] `Q23A` s10 — Basics for performance evaluations
- [x] `Q23A` s11-12 — Measurable Quantities
- [x] `Q23A` s13 — Basic Relations (Valid for Every Performance Model)
- [x] `Q23A` s14-15 — Utilization Law
- [x] `Q23A` s16-19 — Little Law
- [x] `Q23A` s20 — Common Performance Measures
- [x] `Q23A` s21 — Stability condition
- [x] `Q23A` s22 — Recap Operational Laws (valid for all performance models)
- [x] `Q23A` s23 — Arrivals examples
- [x] `Q23A` s24 — Deterministic Inter-arrival
- [x] `Q23A` s25 — Random Inter-arrival
- [x] `Q23A` s26 — Service Features
- [x] `Q23A` s27 — Note for Capacity Planning
- [x] `Q23A` s28 — Analytical Performance Model: Queuing Model
- [x] `Q23A` s29 — Queuing Model
- [x] `Q23A` s30 — Exponential Distribution
- [x] `Q23A` s31 — Single Open Queue – M/M/1
- [x] `Q23A` s32 — Note
- [x] `Q23A` s33 — Single Open Queue – M/M/1
- [x] `Q23A` s34 — Number of requests in the system
- [x] `Q23A` s35 — In a single slide!!!!
- [x] `Q23A` s36-37 — Single Open Queue – M/M/1
- [x] `Q23A` s38-40 — Kendall's notation
- [x] `Q23A` s41 — M/M/k
- [x] `Q23A` s42 — Approximation of M/M/K
- [x] `Q23A` s43 — Comparing Server Organizations in terms of Response time
- [x] `Q23A` s44-45 — Comparing Server Organizations
- [x] `Q23A` s46 — Queuing Networks
- [x] `Q23A` s47 — Open Jackson Networks (simplified)
- [x] `Q23A` s48 — Visits
- [x] `Q23A` s49 — Service Demand
- [x] `Q23A` s50 — Response Time and Residence Time
- [x] `Q23A` s51 — Response, Residence, Service, and Demand
- [x] `Q23A` s52 — Little and Utilization Laws with Visits
- [x] `Q23A` s53-54 — Network Performance Indices
- [x] `Q23A` s55 — Single Queue Analysis in Open Jackson Network
- [x] `Q23A` s56 — Bottleneck Identification (open network)
- [x] `Q23A` s57 — Open Jackson Networks - Multiple Classes
- [x] `Q23A` s58 — Closed Networks
- [x] `Q23A` s59 — Performance model validation and calibration
- [x] `Q23A` s60 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Written: ~24 pp (target 20, limit 28). All formulas read from the slide images; every example recomputed with python (M/M/1, M/M/4 exact Erlang C, Jackson 3 stations, two classes, operational trace, closed-network bounds).
- Slide errors: Q23A s33 and s36 print `R = lambda/N` next to Little's law: correct is R = N/X = N/lambda (the following formula on s36 is correct). s56 prints `U_i = 1 is the greatest utilization factor of a queue`: meaning max U_i <= 1. s45 handwritten example: M/M/k value 0.175 is the *approximation* (M/M/1 with rate k*mu plus D(k-1)/k); exact Erlang C gives 0.151 (error 16%). s47 says 'All queues receive the same arrivals at rate lambda' while V_i differ: effective rate at station i is V_i*lambda (visit ratio), handled via X_i=V_i X. s22 recap uses lambda<=1/S, s21 same.
- Notation follows the slides: R_i response time per visit, R'_i residence time, U (utilisation) for operational and rho for M/M/1. Kendall: slide order A/S/c[/k[/p]][/Q] kept; textbook order noted in a remark.
- Beyond the course (flagged): Erlang C formula, traffic equations for visits, closed-network interactive law and asymptotic bounds (brief asked to flag if absent; absent from slides), M/M/1 derived measures. Multiple-class formulas U_{i,r}, R'_{i,r}=D_{i,r}/(1-U_i) are standard (Menascé-Almeida ch.9, cited on the slide) but not on the slides' images: flagged in text as standard results.
- Not derived on slides: knee/nominal/usable capacity (s27) figure redrawn qualitatively. Slide 6 criteria table reproduced in ch26 and referenced here.

### Review 2026-11-13
- Re-read Q23A s1-60 (images). Operational laws (s11-22), M/M/1 (s31-37), Kendall (s38-40), M/M/k, approximation and comparison (s41-45), Jackson (s47-57), validation (s59, incl. the 10-30% accuracy remark, which IS on the slide) all match. Verified the claimed slide issues (s45: 0.175 is the approximation, exact Erlang C gives 0.1509 -> 16% error).
- Recomputed in python: operational trace (W=10, n(t) integral, fig. n(t) polyline), M/M/1 (rho .667, N 2, R .2, sensitivity 14 -> R=1, 14.5 -> R=2), exact M/M/4 (P_Q=0.5094, E[T]=0.1509), the plotted M/M/4 curve values, M/M/2 (P_Q 0.45 at rho .6; E[T]=1/(mu(1-rho^2)); ex. 0.1143), Jackson example (V=10,4,5; D=50,80,50; R=600 ms; N=6; what-if 266.7 ms), ex. Jackson WS/AS/DB (V=1.190,1.905,0.952; R=66.8 ms; N=1.335; tie AS/DB -> lambda_max 52.5, both halved 105), two classes (both examples), closed-network bounds (M*=68.3, 4.878, 0.889), saturation and proof exercises. All correct.
- WARN (fixed): the bottleneck pitfall (S_i vs D_i) used an example where the S ranking already agreed with the D ranking at the top; added a counter-case (disk 1 with S=12 ms -> D=48 < CPU 50) so the pitfall actually discriminates.
- NIT: ex. proof (c) says 'at least doubled' though equality holds (explained in the solution). Multiple-class formulas and closed-network laws are flagged as beyond the slides (correct standard results).
- Lint 0/0, private build clean.

**Update 10/12/2026 (2026-2027 material).** Added why real systems prefer k servers to one fast server (Q23A p47).
