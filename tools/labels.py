#!/usr/bin/env python3
"""List every \\label in the book (chapters/appendices/frontmatter) so cross-references never dangle.

  labels.py             all labels, grouped by file
  labels.py def         only labels whose name contains 'def'   (def: prop: thm: lem: ex: exe: fig: tab: alg: mod: sec: ch:)
Forward references to chapters ARE safe: every chapter has \\label{ch:<slug>} even while it is a stub.
Remember: tcolorbox theorem envs create their label with the prefix:  {definition}{Title}{foo} -> def:foo,
property -> prop:, theorem -> thm:, lemma -> lem:, example -> ex:, exercise -> exe:, module -> mod:
"""
import re, sys
from common import ROOT, chapters
flt = sys.argv[1] if len(sys.argv) > 1 else ""
for c in chapters():
    f = ROOT / c["file"]
    if not f.exists(): continue
    t = re.sub(r"(?<!\\)%.*", "", f.read_text())
    labs = [("ch:" if False else "") + m for m in re.findall(r"\\label\{([^}]+)\}", t)]
    pref = {"definition": "def:", "property": "prop:", "theorem": "thm:", "lemma": "lem:", "example": "ex:", "exercise": "exe:", "module": "mod:"}
    for env, p in pref.items():
        for m in re.finditer(r"\\begin\{%s\}(?:\[[^\]]*\])?\{[^}]*\}\{([^}]+)\}" % env, t): labs.append(p + m.group(1))
    labs = [l for l in labs if flt in l]
    if labs:
        print("%s (%s)" % (c["file"], c["title"]))
        for l in labs: print("   ", l)
