# DDS study book

Complete, print-ready notes for *Dependable Distributed Systems* (LuaLaTeX).

```
make                 # full book -> DDS_notes.pdf (LaTeX output in build/)
make print           # print layout, black links -> DDS_notes_print.pdf (make mono: greyscale)
make styleguide      # every environment, compiled
make exemplar        # gold-standard sample chapter
make status          # progress table        make lint   # chapter contract checks
```

**Start writing:** open Claude Code in this folder and run `/write-chapter 1` (then 2, 3, …). Rules live in `CLAUDE.md`; the plan in `plan/PLAN.md`; one brief per chapter in `plan/chapters/`. First time only: `make extract` regenerates `sources/` (pages/images are git-ignored). Optional: put the crest at `assets/logos/sapienza_logo.pdf`.

## House style (shared by the four Sapienza notes)
`sapienza.sty` is the shared core (fonts, A4 two-sided layout, palette, headers, chapter and section
titles, boxes, hyperlinks); it is **byte-identical in nt_AI, nt_CY, nt_DDS and nt_ML**. Edit it in one
place and copy it to the other three (check with `cmp`). `style.sty` holds only course-specific
material, `settings.tex` the metadata and build switches, and `sections/00_titlepage.tex` is the shared
title page with the Sapienza logo (`assets/logos/sapienza_logo.pdf`).

Common boxes (same look and syntax everywhere): numbered, one shared counter per chapter,
`\begin{definition}{Title}{label}` for `definition property theorem proposition lemma corollary example`;
unnumbered, with optional title, `\begin{pitfall}[Title]` for `remark intuition pitfall recall keyidea examtip
chaptersummary objectives selfcheck`.
