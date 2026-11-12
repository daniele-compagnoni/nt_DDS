---
description: Write appendix A, B, C or D (after the chapters exist)
argument-hint: <A|B|C|D>
---
Write appendix **$ARGUMENTS** using brief `plan/chapters/A{1..4}-*.md` (A=1, B=2, C=3, D=4). Read the relevant finished chapters first; reference them with `\cref`/`\pageref` instead of duplicating. Appendix B must contain complete, motivated solutions of exams A and B and map every exercise-sheet item to its chapter. Follow the CLAUDE.md quality gates; end with `make` and `python3 tools/lint.py --log`.
