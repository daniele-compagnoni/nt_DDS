# Chapter 30 — Quantitative Dependability Evaluation

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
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

- [x] pgfplots: bathtub curve
- [x] pgfplots: R(t)=exp(-lambda t)
- [x] TikZ: reliability block diagrams (serial, parallel, hybrid)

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

- [x] `Q24` s1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Scien
- [x] `Q24` s2 — Recall: Very Basics for Dependability Evaluation
- [x] `Q24` s3 — Recalls: Dependability
- [x] `Q24` s4 — Recalls: Threats
- [x] `Q24` s5 — Recalls: Means
- [x] `Q24` s6 — Example: Registers
- [x] `Q24` s7 — Downtime Cost
- [x] `Q24` s8 — Why (again) fault tolerance?
- [x] `Q24` s9-10 — Redundancy
- [x] `Q24` s11 — Redundancy vs Diversity
- [x] `Q24` s12 — Techniques for Dependability Evaluation
- [x] `Q24` s13-14 — Definition of Dependability Attributes
- [x] `Q24` s15 — Example
- [x] `Q24` s16 — Bathtube Curve – Hardware Failure Frequency
- [x] `Q24` s17 — Definitions
- [x] `Q24` s18-19 — Definitions: Reliability function
- [x] `Q24` s20 — Example ([1] Section 6.4)
- [x] `Q24` s21 — Software Failure Rate over Lifetime
- [x] `Q24` s22 — Repairable Systems
- [x] `Q24` s23 — Availability
- [x] `Q24` s24-25 — (Steady-State) Availability Combinatorial Evaluation
- [x] `Q24` s26 — (untitled / figure only)
- [x] `Q24` s27 — Reliability/Availability Combinatorial Evaluation - Interconnections
- [x] `Q24` s28 — Serial Interconnection
- [x] `Q24` s29 — Parallel Interconnection
- [x] `Q24` s30 — Evaluation Example
- [x] `Q24` s31 — Hybrid M out of N
- [x] `Q24` s32 — SLA – Classes of Availability
- [x] `Q24` s33 — Standard Techniques to Increase a component Availability
- [x] `Q24` s34 — Performability in a nutshell
- [x] `Q24` s35 — Example
- [x] `Q24` s36 — (untitled / figure only)
- [x] `Q24` s37 — Extra Material
- [x] `Q24` s38-42 — Intro to Chaos Engineering
- [x] `Q24` s43 — Dependability of Complex Systems
- [x] `Q24` s44 — Birth of Chaos Engineering
- [x] `Q24` s45 — Principles lists
- [x] `Q24` s46 — 1) Hypothesize about steady state
- [x] `Q24` s47 — 2) Vary Real-World Events
- [x] `Q24` s48 — 3) Run Experiments in Production
- [x] `Q24` s49 — Experimentation, not testing
- [x] `Q24` s50 — 4) Automate Experiments to Run Continuously
- [x] `Q24` s51 — 5) Minimize Blast Radius
- [x] `Q24` s52 — About Minimize Blasting Radius
- [x] `Q24` s53 — 5) Minimize Blasting Radius
- [x] `Q24` s54-55 — “Hope is not a strategy”
- [x] `Q24` s56 — Getting to Basic Fault Tolerance
- [x] `Q24` s57 — DiRT (Google)
- [x] `Q24` s58 — Example of Software Experiments
- [x] `Q24` s59 — Prioritize Experiments
- [x] `Q24` s60-63 — The Case for Security Chaos Engineering
- [x] `Q24` s64 — Security Chaos Engineering Tool: ChaoSlingr
- [x] `Q24` s65 — Final Comments
- [x] `Q24` s66 — Chaos Engineering References
- [x] `Q24` s67 — References

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: 1 why quantify (downtime, scale, redundancy kinds, redundancy vs diversity, experimental vs analytical) / 2 reliability (R, A definitions, lambda, 20-replica example, bathtub, Q, R, theorems R=exp(-int lambda) and MTTF=int R, exponential curves, software profile) / 3 availability (MTBF convention, 2-state Markov with balance and eigenvalue-1 derivations, nines table) / 4 combinatorial (serial, parallel, M-of-N with binomial derivation, d1/d2 example, hot/cold standby) / 5 performability (A,B,C example, 16-state enumeration) / 6 chaos engineering / formula sheet / end matter (17 review, 12 T/F, 9 exercises).
- All numbers recomputed in Python (lambda=6/17980=3.337e-4/h, MTTF 2997 h; A_s=0.6561, A_d1=0.8817, A_d2=0.9606; ABC service 0.96216; 16-state table sums to 1; expected capacity 90.87).
- Slide errors/gaps: (1) slide 32 class 7 unavailability says 0.0053 min/year; 99.99999% gives 0.0526 (0.0053 corresponds to eight nines); other rows rounded. (2) Slide 30: first design drawn is two parallel chains but the formulas R_d1=1-(1-R)^2 shown next to it are per-component, not per-chain; correct A_d1=1-(1-A^4)^2=0.8817 (slide values correct). (3) Slides 14/24/25 use MTBF where MTTF (up time) is meant; documented in a remark; MTBF strictly = MTTF+MTTR. (4) Slide 25 DTMC uses lambda, mu as per-step probabilities; the CTMC rate view is added. (5) Slide 36 answers only the first question (96.22% < 98%); the second question (extra instance) was solved here: no single extra instance reaches 98% (best: second C, 0.97987), A+C together 0.99593. (6) Slide 14 defines MTTF=int t q(t) dt with q undefined; defined here as failure density.
- Extras (flagged Beyond or derived): hazard-rate theorem and MTTF=int R proof, Weibull remark, A(t) transient, TMR reliability/MTTF (5/(6 lambda)), cold-standby estimate, scale example, formula sheet, extra exercises.
- Omitted: downtime-cost chart/comic (slide 7, numbers unreadable), URL/reference lists; slide 3 Robustness only referenced via ch01. Slide 6 'registers' question answered briefly in sec 1 (means mapping) - the slide gives no answer, so the mapping is my reading.
- Bibliography added: avizienis2004basic, basiri2016chaos, rosenthal2017chaos (all certain).
- Length ~25 pages (target 21 +-25%); figures use [htbp] to avoid float queue blocking.

### Review 2026-11-13 (independent reviewer)
- Verified in Python: replica example (lambda 3.34e-4, MTTF 2997 h, R(1000)=0.716); R/MTTF/TMR (MTTF=5/(6 lambda), range 1/2<R<1, t<ln2/lambda); Markov A(inf) and A(t) numbers (0.99843, 0.99604); nines table (525600*10^-c); series/parallel 0.6561/0.8817/0.9606; 2-of-3 0.972, 3-of-5 0.99144, majority curve (0.81, 0.972, 0.9477, 0.99144, 0.98415); ABC example 0.96216, table values 0.97794, 0.96531, 0.97987, 0.99593 and downtimes 331/193/304/176/36 h; 16-state table (all probabilities, sum 1, availability 0.962162, expected capacity 90.87 req/s); Weibull Gamma(4/3)=0.893; cold standby 0.999917 (43.8 min/yr); exercise solutions (rate, design 0.99252 vs 0.97966, k-of-n, performability 0.95169 / 0.97490 / 69.79 req/s, nines, linear hazard 0.6065 and 1253 h, MTTF 571.4 h). All correct except two rounding slips below.
- Slide-error confirmed: SLA table (slide 32) gives 0.0053 min/year for class 7; correct value is 525600*1e-7=0.05256 (chapter correct). Slide 32 also rounds others (5.3 vs 5.256). Slide 25 writes pi_U = MTBF/(MTBF+MTTR) with MTBF meaning MTTF: handled by the Conventions remark. Slide 36 solves only the 96.22% part; the extension (second C 0.97987, A+C 0.99593) is the writer's own, verified.
- FIXED: exercise k-of-n solution, a=0.98: 0.00377 -> 0.00376 and 0.99993 -> 0.99992 (actual 0.999922).
- FIXED: Weibull remark retitled (the distribution is named on the slides; only the details are extra).
- Bib: avizienis2004basic (IEEE TDSC 1(1), 11-33, 2004), basiri2016chaos (IEEE Software 33(3), 35-41, 2016; matches slide), rosenthal2017chaos (O'Reilly 2017; matches slide) are correct.
- WARN (not fixed): the state-transition diagram of the 16 states (slide 34, components A,B1,B2,C) is not redrawn; the chapter only describes it in prose and tabulates the states. Optional: add a small TikZ figure.
- NIT: chaos-engineering list of companies and the slide-66 Rosenthal-Jones 2020 book / Gremlin report omitted (not in bib); acceptable.
- Lint 0/0; private build clean; figure check OK.
- Status set to reviewed.
