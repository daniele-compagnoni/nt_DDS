---
description: Add a figure to a chapter (TikZ redraw or extracted image)
argument-hint: <chapter> <what the figure shows / source id and page>
---
Add the figure described in "$ARGUMENTS". Prefer a TikZ redraw (`dsdiagram`, `ds node` styles; see `styleguide.tex`). Use `tools/figure.py` only for screenshots/photos/charts. Look at the source page first, add caption + `\label{fig:chNN-...}` + `\cref` in the text, then build and view the page.
