---
description: Write chapter N of the DDS book following CLAUDE.md
argument-hint: <chapter number, e.g. 8>
---
Write **chapter $ARGUMENTS** of the book.

1. Read `CLAUDE.md`, `plan/WRITING_GUIDE.md`, the brief `plan/chapters/NN-*.md` (NN = zero-padded chapter number), and skim `plan/exemplar/ch03_exemplar.tex` if you have not this session. Run `python3 tools/status.py` and `python3 tools/labels.py`.
2. Read the prerequisite chapters' definitions/summaries to keep notation consistent.
3. Read every source range listed in the brief: `text.md` AND the page images (`python3 tools/figure.py sheet <ID> <a-b> --cols 2 --tile 1100`, then Read the PNG). Specs, algorithms and equations are pictures.
4. Put the outline in the brief's Writer's log, then write `chapters/chNN_*.tex` (remove `\stubchapter`). Build with `make chapter CH=chNN`.
5. Run all gates of CLAUDE.md §1 step 7 and the §7 checklist. Tick the coverage boxes, set `Status: written`.
6. Final message: pages, extras added beyond the slides, slide errors/doubts found, anything the user must decide. Do not commit.
