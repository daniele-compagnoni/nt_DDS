# Chapter 27 — Workload Characterisation and Modelling

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch27_workload_modelling.tex`
- **Part 8:** Quantitative Evaluation of Dependability and Performance
- **Prerequisites (read their text first):** ch26
- **Target size:** ~15 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 35 lecture slides/pages. Fewer than 9 is almost certainly incomplete; more than 23 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `Q22B` pages/slides **1-35** — workload model construction: characterisation, measures, analysis, clustering, arrival processes, distributions, validation, forecasting, benchmarks *(file: `material/DDS-Lecture22B-MODELING_SYSTEM_WORKLOAD.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain the steps to build a workload model
- Characterise a workload: components, service demands, parameters
- Apply clustering to identify workload classes (k-means as on slides)
- Model arrival processes with random variables; know exponential and other common distributions and distribution fitting
- Describe validation, calibration, forecasting and benchmarks

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Performance and workload** — what is a workload
2. **Building a workload model** — common steps, characterisation, service demands, components, parameter examples, recap picture
3. **Collecting and analysing measures** — too much data? sampling/aggregation; analysis; clustering algorithms
4. **Arrival patterns** — characterising arrival pattern of a single stream (4 slides)
5. **Random variables in a nutshell** — pdf/cdf, from data to a random variable, exponential distribution, common distributions, distribution fitting
6. **Validation, forecasting, benchmarks** — validation and calibration; forecasting; benchmarks
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- table of common distributions (pdf, mean, variance, use)
- k-means worked example (small numeric)
- workload-model-building checklist

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ/pgfplots: exponential pdf/cdf
- [x] TikZ: workload-model pipeline
- [x] pgfplots: histogram + fitted distribution example

## Beyond the slides (the notes must be more complete than the lectures)

- Poisson process <-> exponential interarrival relation (short derivation)
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Describe steps; fit/choose distributions; cluster a small data set.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Run k-means (k=2) on 6 points
- Estimate arrival rate from interarrival times
- Choose a distribution for given data and justify
- List workload components for a web service

## Cross-references

Forward/backward links to: ch26, ch28

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `Q22B` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [x] `Q22B` s2 — Performance and Workload
- [x] `Q22B` s3 — Workload
- [x] `Q22B` s4 — Building a Workload Model
- [x] `Q22B` s5 — Workload Model Construction: Common Steps
- [x] `Q22B` s6 — Workload Model
- [x] `Q22B` s7 — Workload Characterization
- [x] `Q22B` s8 — Service Demands
- [x] `Q22B` s9 — Workload Components
- [x] `Q22B` s10 — Specific Workload Parameter Examples [2]
- [x] `Q22B` s11 — Workload Characterization Recap Picture
- [x] `Q22B` s12 — Collect Measures
- [x] `Q22B` s13 — Collect Measures: too many data?
- [x] `Q22B` s14-17 — Analysis
- [x] `Q22B` s18 — Analysis: Identify Components, Clustering
- [x] `Q22B` s19 — Some Clustering Algorithms
- [x] `Q22B` s20 — Clustering
- [x] `Q22B` s21-24 — Characterizing the Arrival Pattern of a Single Component
- [x] `Q22B` s25-26 — Random Variable in a Nutshell
- [x] `Q22B` s27 — From Data to a Random Variable (simplified)
- [x] `Q22B` s28 — Exponential Distribution
- [x] `Q22B` s29-30 — Some Common Distributions (PDF)
- [x] `Q22B` s31 — Distribution Fitting
- [x] `Q22B` s32 — Workload model validation and calibration
- [x] `Q22B` s33 — Workload forecasting
- [x] `Q22B` s34 — Benchmark
- [x] `Q22B` s35 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Written: ~20 pp (target 15 +25% = 19: slightly over; many figures/exercises). k-means: the slides only show pictures and a link; Lloyd's algorithm written out, worked on 6 points (init p1,p2: SSE 26 -> 8.25) and the dependence on initial centroids shown (init p1,p6 gives SSE 10). Hierarchical (single linkage) worked example added.
- Slides give only plots (no formulas) for gamma/normal/Weibull/lognormal: pdf/mean/variance table is standard textbook material (Law-style parameters: gamma shape/rate, Weibull shape/scale), verified numerically with scipy; flagged in table caption. Poisson<->exponential derivation and goodness-of-fit tests flagged `Beyond the course`. Histogram in fig. is a synthetic sample (seed 7, n=200, Exp(2)) disclosed in caption; fitted lambda-hat=2.15 recomputed.
- Omitted deliberately: URLs/colab links of the slides (s20, s27, s31), references list (s35), specific-workload literature (only the parameter-family table kept), the kaggle logo (s7). Slide 28 speaker note says "do not explain" (exponential): explained anyway, it is needed by ch28.
- Slide inconsistency: s24 says 'we model the arrivals through a random variable' without naming the inter-arrival time: made explicit.

### Review 2026-11-13
- Re-read Q22B s1-35 (images incl. s29-30 distribution plots, s32 validation flowchart). Coverage complete; the slides give plots only, so the pdf/mean/variance table is textbook material (flagged in caption; slide gamma/Weibull plots use Law's parameterisation with beta=1, consistent with the table for beta=1).
- Recomputed in python: both k-means traces (8.25 final; init p1,p6 -> SSE 10, tie at p3 is exactly sqrt13 to both), exercise k-means (SSE 10, centroids (1.67,2.33),(8,7.33)), hierarchical examples, rate example (2.2 req/s, CV 0.44, e^-2.2=0.111), fit example (CV 0.69, empirical cdf 0.30/0.60/0.90), rate-ex (8 req/s, CV 0.56, e^-1.6=0.202), exp numbers (0.0498, 0.3935, 0.3297, 0.1353), sampling exercise (10 reports; 1.998e8 vs 2e8 ms), histogram densities integrate to ~1. All correct.
- ERROR: none. WARN: none. NIT: ch27-hist sample is synthetic (disclosed). Lint 0/0, private build clean.
