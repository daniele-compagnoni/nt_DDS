---
description: Diagnose and fix LaTeX build errors
---
Run `make 2>&1 | tail -80`, find the first `!`/`LaTeX Error` in `build/main.log`, fix it in the chapter file (not in `style*.sty` unless it is a verified style bug), rebuild until clean, then run `python3 tools/lint.py --log`.
