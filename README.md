# DDS study book

Complete, print-ready notes for *Dependable Distributed Systems* (LuaLaTeX).

```
make                 # full book -> build/main.pdf
make print           # grey, black links -> build/main_print.pdf
make styleguide      # every environment, compiled
make exemplar        # gold-standard sample chapter
make status          # progress table        make lint   # chapter contract checks
```

**Start writing:** open Claude Code in this folder and run `/write-chapter 1` (then 2, 3, …). Rules live in `CLAUDE.md`; the plan in `plan/PLAN.md`; one brief per chapter in `plan/chapters/`. First time only: `make extract` regenerates `sources/` (pages/images are git-ignored). Optional: put the crest at `assets/logos/sapienza_logo.pdf`.
