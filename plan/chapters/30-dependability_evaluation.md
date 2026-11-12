# Chapter 30 — Quantitative Dependability Evaluation

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch30_dependability_evaluation.tex`
- **Part 8:** Quantitative Evaluation of Dependability and Performance
- **Prerequisites (read their text first):** ch01, ch26
- **Target size:** ~21 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 67 lecture slides/pages. Fewer than 15 is almost certainly incomplete; more than 29 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `Q24` pages/slides **1-67** — reliability, availability, redundancy, combinatorial models, performability, chaos engineering *(file: `material/DDS-Lecture24-DEPENDABILITY_EVALUATION.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Define failure rate, reliability function, failure function, MTTF, MTBF, MTTR, availability and compute them from data (replica example)
- Explain the bathtub curve and the software failure-rate profile
- Compute reliability/availability of serial, parallel and M-out-of-N systems; compare designs
- Explain redundancy vs diversity, hot vs cold standby, availability classes in SLAs
- Compute performability by state enumeration (example with components A, B, C)
- Explain chaos engineering principles (hypothesis on steady state, real-world events, production, automation, blast radius) and security chaos engineering

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Why quantify dependability** — downtime cost; fault tolerance again; redundancy; redundancy vs diversity; evaluation techniques (experimental vs analytic)
2. **Reliability** — failure rate lambda(t), worked 20-replica example, bathtub curve, failure function Q(t), reliability function R(t), constant failure rate -> exponential, MTTF, Weibull, software failure rate
3. **Repairable systems and availability** — MTBF, MTTR, steady-state availability = MTTF/(MTTF+MTTR), Markov view (eigenvalue 1)
4. **Combinatorial models** — serial, parallel, hybrid M-out-of-N, evaluation example (which solution is more available?), SLA availability classes, standard techniques to increase availability (hot/cold standby)
5. **Performability** — definition, state enumeration, worked example with A, B (2 instances), C
6. **Chaos engineering (extra material)** — complex systems, birth, principles 1-5, experimentation not testing, blast radius, 'hope is not a strategy', basic fault tolerance, DiRT, software experiments, prioritisation, security chaos engineering, ChaoSlingr, final comments
7. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- formula sheet (all formulas, with units)
- worked examples numerically verified (use python to check)
- comparison: serial vs parallel vs k-out-of-n with derivations
- performability table

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] pgfplots: bathtub curve
- [ ] pgfplots: R(t)=exp(-lambda t)
- [ ] TikZ: reliability block diagrams (serial, parallel, hybrid)

## Beyond the slides (the notes must be more complete than the lectures)

- Derive availability for 2-state Markov chain
- Binomial formula for k-out-of-n
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Compute availability of a configuration; compute performability; define terms.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- 20-replica failure-rate example (new numbers)
- Which is more available: series of parallel pairs or parallel of series?
- k-out-of-n numeric
- Performability with 3 component types
- Compute nines from MTTF/MTTR

## Cross-references

Forward/backward links to: ch01, ch26, ch28

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `Q24` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [ ] `Q24` s2 — Recall: Very Basics for Dependability Evaluation
- [ ] `Q24` s3 — Recalls: Dependability
- [ ] `Q24` s4 — Recalls: Threats
- [ ] `Q24` s5 — Recalls: Means
- [ ] `Q24` s6 — Example: Registers
- [ ] `Q24` s7 — Downtime Cost
- [ ] `Q24` s8 — Why (again) fault tolerance?
- [ ] `Q24` s9-10 — Redundancy
- [ ] `Q24` s11 — Redundancy vs Diversity
- [ ] `Q24` s12 — Techniques for Dependability Evaluation
- [ ] `Q24` s13-14 — Definition of Dependability Attributes
- [ ] `Q24` s15 — Example
- [ ] `Q24` s16 — Bathtube Curve – Hardware Failure Frequency
- [ ] `Q24` s17 — Definitions
- [ ] `Q24` s18-19 — Definitions: Reliability function
- [ ] `Q24` s20 — Example ([1] Section 6.4)
- [ ] `Q24` s21 — Software Failure Rate over Lifetime
- [ ] `Q24` s22 — Repairable Systems
- [ ] `Q24` s23 — Availability
- [ ] `Q24` s24-25 — (Steady-State) Availability Combinatorial Evaluation
- [ ] `Q24` s26 — (untitled / figure only)
- [ ] `Q24` s27 — Reliability/Availability Combinatorial Evaluation - Interconnections
- [ ] `Q24` s28 — Serial Interconnection
- [ ] `Q24` s29 — Parallel Interconnection
- [ ] `Q24` s30 — Evaluation Example
- [ ] `Q24` s31 — Hybrid M out of N
- [ ] `Q24` s32 — SLA – Classes of Availability
- [ ] `Q24` s33 — Standard Techniques to Increase a component Availability
- [ ] `Q24` s34 — Performability in a nutshell
- [ ] `Q24` s35 — Example
- [ ] `Q24` s36 — (untitled / figure only)
- [ ] `Q24` s37 — Extra Material
- [ ] `Q24` s38-42 — Intro to Chaos Engineering
- [ ] `Q24` s43 — Dependability of Complex Systems
- [ ] `Q24` s44 — Birth of Chaos Engineering
- [ ] `Q24` s45 — Principles lists
- [ ] `Q24` s46 — 1) Hypothesize about steady state
- [ ] `Q24` s47 — 2) Vary Real-World Events
- [ ] `Q24` s48 — 3) Run Experiments in Production
- [ ] `Q24` s49 — Experimentation, not testing
- [ ] `Q24` s50 — 4) Automate Experiments to Run Continuously
- [ ] `Q24` s51 — 5) Minimize Blast Radius
- [ ] `Q24` s52 — About Minimize Blasting Radius
- [ ] `Q24` s53 — 5) Minimize Blasting Radius
- [ ] `Q24` s54-55 — “Hope is not a strategy”
- [ ] `Q24` s56 — Getting to Basic Fault Tolerance
- [ ] `Q24` s57 — DiRT (Google)
- [ ] `Q24` s58 — Example of Software Experiments
- [ ] `Q24` s59 — Prioritize Experiments
- [ ] `Q24` s60-63 — The Case for Security Chaos Engineering
- [ ] `Q24` s64 — Security Chaos Engineering Tool: ChaoSlingr
- [ ] `Q24` s65 — Final Comments
- [ ] `Q24` s66 — Chaos Engineering References
- [ ] `Q24` s67 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
