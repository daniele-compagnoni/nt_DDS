# Writing guide — how each element of a chapter is written

Read together with `CLAUDE.md` (rules) and `plan/exemplar/ch03_exemplar.tex` (a worked example of everything below).

## 1. Chapter anatomy (in order)

1. `\chapter` + label (already in the stub).
2. `learningobjectives` → `\prerequisites{}` → `\chaptersources{}`.
3. **Introduction** (1–3 paragraphs): the problem the chapter solves, why it matters in a dependable system, what comes next. No slide talk.
4. **Body sections** following the brief's skeleton. Each section opens with one sentence saying what question it answers.
5. `\section{Chapter summary}` → `reviewquestions` → `tfquestions` → `\section{Exercises}` → `\solutionsection` (answers, then solutions).
6. One closing sentence bridging to the following chapter may precede the summary.

## 2. The rhythm of a concept (use this loop everywhere)

**Motivate → define → intuit → exemplify → warn → examine.**

- *Motivate*: a concrete failure or need ("what goes wrong if the sender crashes mid-broadcast?").
- *Define*: `definition` / `property` / `module` box. Exact wording; quantifiers explicit ("if a **correct** process…").
- *Intuit*: `intuition` box, 2–6 sentences, no formalism.
- *Exemplify*: numbered `example` with a small concrete scenario (3–4 processes) — numbers, timestamps, message names given.
- *Warn*: `pitfall` — the wrong answer students give, and why it is wrong.
- *Examine*: `examtip` — how it appears in exams and the method to answer.

## 3. Specifications (modules)

- Events first (requests, indications), then properties with the course's labels. Add after the box: which properties are **safety**, which **liveness** (one line), and the system model assumed.
- When two specifications differ by one property, show the difference with a **minimal run** that satisfies one but not the other (a `dsdiagram`).

## 4. Algorithms

Per algorithm, in this order: the `algorithm` (caption names it and says *implements X, uses Y*); one paragraph on the idea; **line-by-line walk-through** (reference line numbers); a **trace** on a scenario (figure or table); **correctness** (one paragraph or `proof` per property: validity/agreement/integrity/termination…); **complexity** (messages, communication steps/rounds, memory); **assumptions** (links, failure detector, f, timing) and what breaks when each is dropped.

Pseudocode style: event-driven; `upon event ⟨ … ⟩ do`; `trigger ⟨ … ⟩`; local state initialised in `⟨ m, Init ⟩`; sets with ∪, ∖; comments with `\Comment`. Variables lower-case italics. Never mix prose and code in one line.

## 5. Proofs

State the claim; name the assumptions; proceed by cases/induction/contradiction; end with the `proof` environment's mark. For liveness: show every waiting condition is eventually satisfied. For impossibility: construct the indistinguishable runs explicitly. Length proportional to importance; unproven big theorems: statement + intuition + pointer.

## 6. Execution histories (the exam's favourite)

Draw with `dsdiagram`. For every family of histories (broadcast, register, clocks) include a **method box** of the form: *Step 1 … Step 2 …* and **≥ 6 diverse worked histories** (satisfying / violating each property; hypotheticals "if p3 does not deliver m5…"). State **why** each verdict holds by citing the violated/satisfied property by label.

## 7. Worked examples & numbers

Small, fully specified, fully computed. Show intermediate values. For numeric chapters (clock sync, queueing, availability) give: formula → substitution → result with units → sanity check.

## 8. Tables

Comparison tables: rows = notions, columns = criteria (guarantee, assumption, cost, failure tolerance, typical use). One-line cells; caption states the takeaway.

## 9. Exercises and answers

- Mix of ★ (recall/short), ★★ (trace/justify), ★★★ (design/prove). Origin tag in `\exmeta`.
- Exam-derived exercises keep the exam's wording and answer format ("assess the truthfulness and motivate").
- Solutions: full reasoning, never "left to the reader". For pseudocode: algorithm + invariant/correctness argument + complexity. For T/F: verdict + the property that decides it.
- Review answers: 1–2 sentences; T/F answers: verdict + 1–3 sentences.

## 10. Voice and typography

British English; present tense; precise; define before use; avoid "obviously/clearly/simply". Prefer short paragraphs; no walls of text longer than ~12 lines without a box, list, figure or formula. Numbers: digits with thin spaces (`\num{}` from siunitx for ≥ 4 digits). Units upright (`\si{ms}`). Use `\emph` for emphasis, **bold** only via `\term`.

## 11. Print-readiness

A4 two-sided, binding margin built in. Figures ≤ `\linewidth`; no figure forced to a nearby page by hand; avoid a heading alone at page bottom (`nowidow` helps; check with `make`). Test grey build with `make print`. Check no text overflows into margins (overfull boxes in `build/main.log`).

## 12. Self-check questions before closing a chapter

- Could a student reproduce each specification from memory after reading it once?
- Is every term used before it is defined? (search for the first occurrence)
- Does every figure say something the text relies on?
- Did I add something the slides do not have in each section (intuition, proof, example, comparison)?
- Would an examiner's variation of each exercise be answerable from the text?
