#!/usr/bin/env python3
"""Progress dashboard: reads the Status line in every plan/chapters/*.md brief and measures the .tex file."""
import re
from common import ROOT, chapters

def words(t):
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\begin\{(lstlisting|tikzpicture|dsdiagram)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", t)
    return len(re.findall(r"[A-Za-z]{2,}", t))

rows, tot = [], 0
print("%-6s %-58s %-12s %7s %5s %5s %5s" % ("id", "title", "status", "words", "exer", "figs", "cov%"))
for c in chapters():
    brief = (ROOT / c["brief"]).read_text()
    st = re.search(r"\*\*Status:\*\*\s*([a-z-]+)", brief).group(1)
    ticked = len(re.findall(r"^- \[x\]", brief, re.M)); boxes = len(re.findall(r"^- \[[ x]\]", brief, re.M))
    f = ROOT / c["file"]
    t = f.read_text() if f.exists() else ""
    stub = r"\stubchapter" in t
    w = 0 if stub else words(t)
    ex = len(re.findall(r"\\begin\{exercise\}", t)); fg = len(re.findall(r"\\begin\{figure\}", t))
    tot += w
    cov = "%3d%%" % (100 * ticked // boxes) if boxes else "  - "
    print("%-6s %-58s %-12s %7d %5d %5d %5s" % (c["id"], c["title"][:58], "STUB" if stub and st == "not-started" else st, w, ex, fg, cov))
print("\nTotal words in written chapters: %d" % tot)
