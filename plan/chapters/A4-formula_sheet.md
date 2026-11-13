# Appendix D — Formula and Threshold Sheet

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `appendices/appD_formula_sheet.tex`
- **Target size:** 12-30 pages

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L04` pages/slides **1-40** —  *(file: `material/DDS-Lecture4-2025-2026.pdf`)*
- `Q23A` pages/slides **1-60** —  *(file: `material/DDS-Lecture23-BUILDING_A_PERFORMANCE_MODEL-1.pptx`)*
- `Q24` pages/slides **1-67** —  *(file: `material/DDS-Lecture24-DEPENDABILITY_EVALUATION.pptx`)*

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Time and clocks** — drift, Cristian, Berkeley, NTP, scalar/vector rules
2. **Fault-tolerance thresholds** — table across the book: majority, 2f+1, 3f+1, 4f+1, f+1 rounds, N rounds
3. **Performance** — operational laws, M/M/1, M/M/k, Jackson
4. **Dependability** — R(t), MTTF, MTBF, MTTR, availability, serial/parallel, k-of-n, nines

## Notes

Write this appendix **last**, after all chapters it refers to are `written`. It must reference chapter pages with `\cref`/`\pageref`.

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Written. Sections: clocks/logical time, thresholds (recipe + table + max f + algorithm costs + FD timeouts), performance (laws, M/M/1, M/M/k approx, Jackson, workload), dependability (R, MTTF, A, nines, serial/parallel/M-of-N, performability), blockchain numbers. All formulas copied from and cross-referenced to chapters; numbers recomputed with python (nines, quorums, max f table, M/M/1, M/M/4, MTTF/MTTR example). Note: MTBF convention follows ch30 (course: up time; strictly MTTF+MTTR). Length ~10 pages (below 12-page target: a formula sheet needs no padding).

### Review 2026-11-13 (independent reviewer)
- Checked: all \cref/\pageref/\ref targets resolve (script over all labels); lint 0/0; private build (build_rvA, A+D only) no LaTeX error, no overfull; figures A.1/A.2 render correctly (verified allowed values and BEB/RB/URB verdicts by hand against the drawings); exam structure re-read against XA/XB/EX1 sources (5 exercises, 10 T/F, 9-node topology, dates, 9 CFU, L01 p.7 'any topic in the final syllabus' all supported). No exam duration/grading claim is asserted.
- Verified correct: FLL2 liveness-type; FRB5 (correct only) vs CRB5 (any process); WUTO/SUTO/UA/NUA/WNUTO rules and the 'fresh check' example (SNUTO=WNUTO under agreement, ch11); quorum recipe N>=2f+k, Q<=N-f derivable, Q_min=ceil((N+k)/2), matches tab:ch16-thresholds and tab:ch16-compare (N=7,Q=5; N=9,Q=7; N=4,Q=3); pitfall on echo quorum (=N-f only for N=3f+1).
- FIXED (ERROR/WARN, in appA): (1) 'The grader checks...', 'A bare true earns nothing' were claims about grading not supported by the sources; reworded to what the statements ask. (2) Hypothetical rule 2 stated 'removing a delivery at a correct process breaks agreement' unconditionally; now 'agreement (or validity) whenever the message is delivered elsewhere'. (3) Trap row 'Registers' misleading wrong-belief; rewritten (inversion at one reader fixed by timestamps, across readers by write-back, as in ch13). (4) 'Typical lost points' -> 'Typical mistakes' (no grading claim).
- FIXED (appD): (5) PBFT rows (quorum 2f+1, f+1 matching replies, four phases) are not in the course (only a link on one slide; ch21 gives only f<n/3 and O(n^2)); now flagged 'Beyond the course', cost row cites tab:ch21-compare. (6) tab:appD-maxf caption claimed 4f is proven necessary via the cited theorems, which only cover 2f and 3f; caption narrowed.
- Recomputed in python and found CORRECT: nines table (year/month, 25.9 s, 2.59 s, 31.5 s), 99.95% = 21.6 min, 99.5% = 216 min; quorum sizes and max-f/min-N table; OM(m) message counts 9/156/3609; Cristian (165, +-5), Berkeley (-5, corrections -5,+5,0,-25), NTP (90 ms, 40 ms, +-20 ms); D/(2 rho) = 500 s / 50000 s; M/M/1 (rho .8, N 4, R .5, Wq .4, lambda<=6); M/M/4 FDM .4, fast .1, approx .175, Erlang C .151; Jackson (V=10,4,5; D=50,80,50; lambda_max 12.5; R=600 ms; N=6); MTTF/availability (0.99010, 5204 min = 86.7 h); serial .998001, parallel .999999, 2-of-3 .972, 3-of-5 .99144, chain-vs-stage .8817/.9606; A/B/C example (.9836,.9412,.9816,.99654,.9622,.9779,.9799,.9959); R(MTTF)=.368, ln2; difficulty x1.1667; 21M BTC; committee probabilities .608/.779/.989; 1/(1+e)=.2689; Merkle 10/3; 21000 gas at 20 gwei = 0.00042 ETH. Nakamoto g^2 alpha>beta, liveness g alpha, safety g^2 alpha agree with ch21.
- Residual doubts (not errors): NTP row is Beyond the course (flagged). Nakamoto-condition text in D 'tends to honest majority' ok. PoS '<1/(1+e)' phrased 'secure iff' in D whereas ch22 proves attack above/safe below for the analysed protocol: acceptable. Study-plan claim 'steps 1-5 cover every exercise of past exams' holds (Ex1-5 of A and B mapped). Whether blockchain/performance chapters are in the final syllabus remains open.
- No chapter errors found by this review (only the PBFT details are absent from the chapters: nothing to fix there since the appendix now flags them).
