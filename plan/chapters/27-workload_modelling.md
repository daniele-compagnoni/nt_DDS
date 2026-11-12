# Chapter 27 — Workload Characterisation and Modelling

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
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

- [ ] TikZ/pgfplots: exponential pdf/cdf
- [ ] TikZ: workload-model pipeline
- [ ] pgfplots: histogram + fitted distribution example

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

- [ ] `Q22B` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [ ] `Q22B` s2 — Performance and Workload
- [ ] `Q22B` s3 — Workload
- [ ] `Q22B` s4 — Building a Workload Model
- [ ] `Q22B` s5 — Workload Model Construction: Common Steps
- [ ] `Q22B` s6 — Workload Model
- [ ] `Q22B` s7 — Workload Characterization
- [ ] `Q22B` s8 — Service Demands
- [ ] `Q22B` s9 — Workload Components
- [ ] `Q22B` s10 — Specific Workload Parameter Examples [2]
- [ ] `Q22B` s11 — Workload Characterization Recap Picture
- [ ] `Q22B` s12 — Collect Measures
- [ ] `Q22B` s13 — Collect Measures: too many data?
- [ ] `Q22B` s14-17 — Analysis
- [ ] `Q22B` s18 — Analysis: Identify Components, Clustering
- [ ] `Q22B` s19 — Some Clustering Algorithms
- [ ] `Q22B` s20 — Clustering
- [ ] `Q22B` s21-24 — Characterizing the Arrival Pattern of a Single Component
- [ ] `Q22B` s25-26 — Random Variable in a Nutshell
- [ ] `Q22B` s27 — From Data to a Random Variable (simplified)
- [ ] `Q22B` s28 — Exponential Distribution
- [ ] `Q22B` s29-30 — Some Common Distributions (PDF)
- [ ] `Q22B` s31 — Distribution Fitting
- [ ] `Q22B` s32 — Workload model validation and calibration
- [ ] `Q22B` s33 — Workload forecasting
- [ ] `Q22B` s34 — Benchmark
- [ ] `Q22B` s35 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
