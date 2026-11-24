# CLAUDE.md — Dependable Distributed Systems: the study book

You are writing **a complete, print-ready, notes-style textbook** for the Sapienza course *Dependable Distributed Systems* (DDS, prof. Bonomi & prof. Vitaletti). The owner will prepare the **whole written exam** from this book alone, so it must be **correct, complete, self-contained and more useful than the slides** — never a transcription of them.

Everything is set up: LaTeX style, 30 chapter briefs, source digests, figure tools, linter. **Do not redesign anything.** Your job per session is almost always: *write (or review) one chapter*.

---

## 0. Where things are (read this map once)

| Path | What |
|---|---|
| `plan/PLAN.md` | master plan: parts, chapters, order, workflow, definition of done |
| `plan/chapters/NN-slug.md` | **the brief of chapter NN** (sources + slide ranges, objectives, section skeleton, required artefacts, figure plan, exam focus, exercise seeds, coverage checklist, writer's log). `A1..A4` = appendices |
| `plan/WRITING_GUIDE.md` | how to write each element (voice, structure, proofs, pseudocode, exercises) — **read before your first chapter** |
| `plan/EXAM_MAP.md` | what the exams ask (from past exams A/B + exercise sheets) and which chapter answers it |
| `plan/exemplar/ch03_exemplar.tex` | **gold-standard sample chapter** (`make exemplar`). Imitate its structure and density |
| `styleguide.tex` | every LaTeX environment, compiled (`make styleguide`) — copy patterns, never invent |
| `plan/chapters.json`, `plan/sources.json` | machine registries (chapters↔sources, source ids) |
| `material/` | **original slides/exams — read-only, never edit** |
| `sources/<ID>/` | extracted material: `text.md` (text per page/slide), `manifest.json`, `pages/` (PDF page renders), `images/` (embedded images). Regenerate with `make extract` |
| `chapters/chNN_slug.tex` | the chapter files (stubs until written; `\stubchapter` marks a stub) |
| `appendices/`, `frontmatter/`, `backmatter/` | rest of the book |
| `sapienza.sty` (shared), `style.sty`, `style/*.sty`, `settings.tex`, `main.tex` | layout (do not touch unless fixing a real bug; `sapienza.sty` is identical in the four Sapienza notes: change it everywhere or nowhere; see §9) |
| `assets/figures/chNN/` + `REGISTRY.tsv` | extracted raster figures + provenance log |
| `tools/` | `figure.py` `lint.py` `status.py` `labels.py` `extract_all.py` |

Source ids (full list in `plan/sources.json`): `L01 L02 L04–L07 L09 L11–L16 L18–L22` (PDF lectures), `EX1–EX4` (exercise sheets), `XA XB` (past exams), `B00–B05, B03S, B04S, B07` (blockchain decks, PPTX), `Q22A Q22B Q23A Q23B Q24` (performance/dependability decks, PPTX).

---

## 1. Session protocol: writing chapter N

Follow in order. Do not skip steps; do not start writing LaTeX before step 4.

1. **Read** this file, `plan/WRITING_GUIDE.md`, the **brief** `plan/chapters/NN-*.md`, and (first chapter of the session only) skim `plan/exemplar/ch03_exemplar.tex`. Run `python3 tools/status.py` and `python3 tools/labels.py` to see what exists.
2. **Read the prerequisite chapters' key parts** (definitions, modules, `chaptersummary`) so notation, names and labels stay consistent. Never redefine a concept already defined: **reference it** with `\cref`.
3. **Read the sources — all of them, properly** (§2). Set brief `Status: drafting`.
4. **Plan**: write the final outline (sections, which definitions/modules/algorithms/figures/examples) into the brief's *Writer's log*. Check it against *Required section structure*, *Required artefacts* and the *Coverage checklist*.
5. **Write the chapter** in `chapters/chNN_slug.tex` (delete the `\stubchapter` line), section by section. Build early and often: `make chapter CH=chNN`. Write figures as you go (§4).
6. **Verify** (§7): trace every algorithm, check every number/formula, re-read every source page against what you wrote.
7. **Quality gates**: `python3 tools/lint.py chNN` → 0 errors; `make` (full build) with no `LaTeX Error`, no `undefined`/`multiply defined`; `python3 tools/lint.py --log`; `python3 tools/figure.py check`; `make print` still looks right in grey.
8. **Close out**: tick the brief's checklist boxes (`- [x]`), fill the Writer's log (ambiguities, slide errors found, extras added), set `Status: written`. Report to the user: pages, what was added beyond the slides, doubts.

An independent review is a separate session/agent (`/review-chapter N`, §8) that ends with `Status: reviewed`.

Parallel work is allowed on **different chapters** (each owns its `.tex` + brief). Never edit another chapter's file; if you need a fix there, note it in your Writer's log and tell the user. Shared files (`references.bib`, `style*`, `notation`) may be edited only by appending/fixing minimally.

---

## 2. Reading the sources (the #1 source of mistakes)

- `sources/<ID>/text.md` is a **digest, not the truth**. **Module specifications, algorithms, equations, tables and diagrams on the slides are mostly *pictures*** — `pdftotext` misses them (verified: e.g. the whole link-module specs of L02 are images).
- Therefore for **every** page/slide in your ranges: look at it. Use
  `python3 tools/figure.py sheet L09 8-13 --cols 2 --tile 1100` and open the printed PNG with the Read tool (≤6 pages per sheet so text is legible). For quick overviews use the default tile size.
- PPTX decks cannot be rendered (no LibreOffice): use `figure.py sheet <ID> <range>` (tiles the slide's embedded images) and `figure.py embedded <ID> <n>`; **equations in PPTX are embedded images** — read them from the images. Text frames are in `text.md`.
- Slides contain typos, inconsistent notation and sometimes errors. When a slide contradicts the textbook (Cachin–Guerraoui–Rodrigues, the course textbook) or itself: prefer the **correct** version, and record the discrepancy in the Writer's log. Where the professors' convention differs from the textbook, **use the professors' convention** (that is what the exam uses) and mention the textbook's one in a `remark`.
- Exercise sheets and exams in `material/` contain the **exam style**: use their statements (rephrased only if needed) and *solve them fully* in the book. Some solutions are given in the sheet (e.g. EX2 Ex2/Ex4); re-derive and justify them, do not copy blindly.
- Respect syllabus scope: everything on the slides is potentially examinable. Nothing on the slides may be dropped silently — if you deliberately omit something (e.g. a personal-opinion slide, a URL list) say so in the Writer's log.

---

## 3. Content rules: "more than the slides"

The book must **stand alone**; a reader who never saw the slides must fully understand and be able to solve exam questions.

1. **Restructure by concept, not by slide order.** Chapters follow the brief's skeleton; merge repeated "Example" slides into one clean worked example; put prerequisites before use.
2. **Never mention slides/lectures/"the professor said"** in the prose (the linter warns). Cross-reference chapters, sections, definitions, pages. (`\chaptersources{}` is the only place that names the course material.)
3. For **every** concept provide: motivation (why does it exist), precise definition (in a `definition`/`property` box), **intuition** (an `intuition` box or paragraph), **at least one worked example**, the **common mistake** (`pitfall`), how it is **examined** (`examtip`).
4. For **every** abstraction: a `module` box (events + labelled properties, e.g. BEB1…) exactly as in the course notation; for every algorithm: a captioned `algorithm`, a **line-by-line explanation**, an **execution trace** on a small scenario, and a **correctness argument** (each property proved or carefully argued; complexity: messages, rounds/steps, memory).
5. **Proofs**: do the ones the slides sketch *and* the ones they skip when they are short and instructive (quorum intersection, impossibility arguments…). State assumptions explicitly (system model!). Unproven deep results (e.g. full FLP) get a faithful intuition plus the statement.
6. **Comparison tables** whenever ≥ 2 related notions exist (e.g. BEB/RB/URB; regular/atomic; the TO variants; PoW/PoS). **Summary of thresholds** (`n>2f`, `n>3f`, …) wherever they appear.
7. **Beyond the slides, carefully**: add intuition, derivations, missing proofs, extra examples, connections between chapters, textbook material that clarifies. Anything **not** supported by the course material goes into a `remark[Beyond the course]` box and must be factually safe — **never invent facts, numbers, citations, URLs or attributions**. If unsure, omit or say what is uncertain in the Writer's log. Bibliography entries only for sources you are certain about (author, title, year, venue); the textbook key is `cachin2011introduction`.
8. **Numbers and formulas must be right**: recompute every numeric example (use `python3` in a scratch file if needed), keep units, and re-derive formulas from first principles when the slide shows only the final result.
9. **Exam orientation**: a reader must be able to (a) state any definition/specification verbatim-quality, (b) execute any algorithm on a new scenario, (c) decide T/F items on execution histories, (d) write pseudocode for a new problem in the course notation, (e) do the numeric exercises. Say how, with method boxes.
10. **Language**: English, **British spelling** (synchronisation, behaviour, modelling…), concise precise academic style, active voice, no filler, no emojis, no first-person singular. Technical terms: bold + index entry on first definition (`\term{}`), then plain.

---

## 4. Figures (TikZ first)

- **Default: redraw in TikZ** — execution histories with `dsdiagram` (`\dsbcast \dsdeliver \dsmsg \dscrash \dsop \dsvline \dsnote`, legend `\dslegend`), layered stacks, topologies (`ds node`, `ds link`), timelines, `pgfplots` for curves. Vector, crisp, consistent, grey-safe. Every slide diagram that carries meaning must exist in the book (redrawn), usually cleaner and with a caption that *explains the point*.
- **Extract** (raster) only for screenshots/photos/GUI/charts not worth redrawing (Etherscan, Remix, mining-pool charts…). Workflow: `figure.py sheet` to locate → `figure.py copy <ID> <file> --to chNN/name` (PPTX/embedded) or `figure.py crop <ID> <page> --box x0,y0,x1,y1 --to chNN/name` (PDF; fractions of the page; auto-trims white) → view the result → `\includegraphics[width=0.8\linewidth]{chNN/name}`. Each extraction is logged in `assets/figures/REGISTRY.tsv`. **Never include a whole slide, a logo/decorative image or a photo of a person.** Raster ≥ 200 dpi at print size; if smaller, redraw.
- Every figure: `figure` env, `\centering`, informative `\caption{}` (sentence form), `\label{fig:chNN-name}`, referenced in the text with `\cref`. Extracted images: caption ends with `\figsource{Lecture 9, slide 11}`.
- Colour is never the only carrier of meaning (the book is printed in grey): use shapes/labels/dash styles too.
- ≥ 3 figures per chapter (linter), ≥ 1 per algorithm family is typical.

---

## 5. LaTeX rules

Build: `make` (full, copied to `DDS_notes.pdf`), `make chapter CH=chNN` (quick, partial PDF in `build/main-chapter.pdf`), `make print` / `make mono` (paper builds), `make styleguide`, `make exemplar`. Engine: **LuaLaTeX** only. Code listings use `listings` (no Pygments needed).

- **Use only the environments/macros of `styleguide.tex`.** Numbered boxes share a per-chapter counter: `definition property theorem lemma example` (`\begin{definition}{Title}{label}` → label `def:label`; prefixes `prop: thm: lem: ex:`); exercises have their own (`exe:`); `module` → `mod:`. Un-numbered: `intuition remark recall examtip pitfall keyidea`. Furniture: `objectives`, `\prerequisites{}`, `\chaptersources{}`, `chaptersummary`, `reviewquestions`, `tfquestions`.
- **Labels** (globally unique, lowercase, hyphens): `ch:<slug>` (already in the stub — keep it), `sec:chNN-topic`, `fig:chNN-name`, `tab:chNN-name`, `alg:name`, theorem-like labels as above. Always reference with `\cref{}` / `\Cref{}` — never type "Figure 3.2" by hand. Forward references to other chapters are fine (`\cref{ch:paxos}`); check existing labels with `python3 tools/labels.py`.
- Events: `\ev{module}{Event}{args}` → ⟨ module, Event | args ⟩; `\evn{module}{Event}`; `\Pset` = Π; `\self`; algorithms use `\Upon{…}{…}`, `\Trigger`, `\Wait`, `\Implements`, `\Uses`, plus algorithm2e's `\ForEach`, `\If`, `\eIf`, `\While`, `\Return`. Module/instance names lower-case italics: `beb`, `rb`, `urb`, `pl`, `sl`, `fll`, `P`, `◇P`, `Ω`, `co`, `uc`, `to`… Keep the **course's own names and numbering of properties** (BEB1, RB1…, PL1…) when they exist.
- Technical term first use: `\term{…}` (bold + index). Process names `$p_i$`; messages `$m$`; sets `\Pset`; times `$t$`. Math via unicode-math/amsmath (no `$$`; use `equation`/`align`/`\[ \]`).
- Tables: `booktabs` (`\toprule\midrule\bottomrule`), `tabularx`, caption **above**, `\small` for wide ones. No vertical rules.
- Never use `\newpage`, `\vspace` hacks, manual numbering, `\\\\` for paragraph breaks, or raw colour commands in text (use boxes/emphasis). Keep `\todo{}` only during drafting — final text has none.
- No new packages and no new environments/macros inside chapters. If a macro is genuinely missing, add it to `style/*.sty`, document it in `styleguide.tex`, and tell the user.
- One sentence per source line is welcome (clean diffs) but not required. UTF-8 only. Escape `_ % & # $`; for identifiers with underscores use `\texttt{}` or `\detokenize`.

## 6. Mandatory end matter and counts (enforced by `tools/lint.py`)

Every chapter, after the content, contains exactly this, in this order:

1. `\section{Chapter summary}` with `chaptersummary` (4–8 bullets).
2. `reviewquestions`: **≥ 8** short conceptual questions (definitions, specs, "why", "compare").
3. `tfquestions`: **≥ 6** true/false items in **exam style** (hypotheticals, "can return only", "if and only if", crash vs correct…), later answered **with motivation**.
4. `\section{Exercises}`: **≥ 5** `exercise`s, each starting with `\exmeta{difficulty 1–3}{origin}` (origin: "Exam 19/02/2025, Ex. 2", "Exercise sheet 3, Ex. 1", "Design", "Numeric"…). Include **all exercises/exam items assigned in the brief's seeds**, with their original statement and exam style, plus new ones. Mix: ≥ 1 trace/execute, ≥ 1 proof/justify, ≥ 1 design/pseudocode (where the topic allows), ≥ 1 numeric (where applicable).
5. `\solutionsection` ("Solutions") containing: `\subsection*{Answers to the review questions}` (enumerate, one short correct answer each), `\subsection*{Answers to the true/false questions}` (enumerate; each starts with `\textbf{True.}`/`\textbf{False.}` + a one-to-three-sentence justification), then one `\begin{solution}{exe:label}` per exercise, **complete** (reasoning, intermediate steps, final answer; for pseudocode: algorithm + correctness argument).

Every chapter also has: `objectives` (3–6 bullets, from the brief), `\prerequisites{}`, `\chaptersources{}` (plain description of the lectures/sheets covered), ≥ 1 `examtip`, ≥ 1 `pitfall`, ≥ 1 `intuition`, ≥ 3 definition/property/theorem boxes, ≥ 3 `example`s, ≥ 3 figures, an introduction paragraph (what and why) and a one-paragraph bridge to the next topic. Length: the brief's *Target size* (±25 %); the linter warns on thin chapters.

Appendices: A (exam handbook), B (past exams fully solved), C (catalogue of modules/algorithms), D (formula & threshold sheet) are written **last**, once the chapters exist; they must reference chapter pages (`\cref`, `\pageref`) rather than duplicate them.

---

## 7. Verification checklist (do it, don't just claim it)

- [ ] Every coverage-checklist item of the brief is covered and ticked; omissions justified in the log.
- [ ] Every module's properties match the course's version (re-read the page image).
- [ ] Every algorithm: line numbers/steps correct, **hand-traced on at least one scenario in the text**, correctness argued, complexity stated; uses only primitives defined earlier (`\cref` them).
- [ ] Every worked example re-computed; every numeric answer re-checked.
- [ ] Every T/F answer re-derived independently of the slide's example (and double-checked: hypotheticals like "if p3 does not deliver m5" change the run!).
- [ ] Notation consistent with prerequisite chapters and `frontmatter/02_notation.tex`.
- [ ] No claim about the course that the sources do not support; extras flagged `Beyond the course`.
- [ ] Zero lint errors, clean full build, grey build (`make print`) legible, no overfull box > 12 pt, no orphan headings.
- [ ] Re-read your chapter once as a student with 3 days to the exam: could you pass the questions of `plan/EXAM_MAP.md` for this topic?

## 8. Review sessions

`/review-chapter N` runs the independent reviewer (`.claude/agents/chapter-reviewer.md`): it re-reads the sources **independently**, checks every definition/algorithm/proof/example/answer, hunts hallucinations and omissions, runs the linter and build, and writes findings to the brief's Writer's log; fix what it finds, then set `Status: reviewed`. `final` is set by the user.

## 9. Do-not-touch and safety

- `material/` is read-only. Do not delete `sources/` digests (regenerable but slow). Do not rewrite `style*.sty`, `main.tex`, `settings.tex` except to fix a verified bug (tell the user). Do not change chapter/label slugs.
- **Never commit or push unless the user asks.** If asked, one commit per chapter: `chNN: <title> (written)` plus the co-author trailer the harness requires.
- Do not publish the book or any part of it anywhere.
- When unsure about the course's intent (a slide ambiguity), choose the most defensible reading, write the doubt in the Writer's log, and mention it in your final message — don't block.

## 10. Commands quick sheet

```
make                      full book → build/main.pdf          make print    b/w paper build
make chapter CH=ch08      quick partial build                  make styleguide / make exemplar
python3 tools/status.py   progress table                       python3 tools/lint.py [chNN] [--log] [--strict]
python3 tools/labels.py   all labels                           python3 tools/figure.py check
python3 tools/figure.py sheet <ID> <a-b> [--cols 2 --tile 1100]   contact sheet (READ pages)
python3 tools/figure.py copy|crop|embedded|show|list ...
make extract              re-extract text/images from material/
```
Slash commands (`.claude/commands/`): `/write-chapter N`, `/review-chapter N`, `/add-figure`, `/write-appendix X`, `/book-status`, `/fix-build`.
