#!/usr/bin/env python3
"""Chapter-contract linter.   tools/lint.py [chNN ...] [--strict] [--log]

Checks every non-stub chapter against the rules in CLAUDE.md. Exit code 1 if any ERROR.
  ERROR  = violates the contract (must fix)
  WARN   = smells (review)
--exemplar  lint plan/exemplar/ch03_exemplar.tex (self-test of the linter)
--log   also parse build/main.log for undefined references / citations / overfull boxes
--strict treat WARN as ERROR
"""
import re, sys, pathlib, collections
from common import ROOT, chapters

MIN = dict(review=8, tf=6, exercises=5, solutions=None, definitions=3, examples=3, figures=3, words=3500)
errors = warns = 0

def say(kind, f, msg):
    global errors, warns
    if kind == "ERROR": errors += 1
    else: warns += 1
    print("%-5s %-45s %s" % (kind, f, msg))

def strip_comments(t):
    return re.sub(r"(?<!\\)%.*", "", t)

def env_body(t, name):
    return re.findall(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (name, name), t, flags=re.S)

def words(t):
    t = re.sub(r"\\begin\{(lstlisting|tikzpicture|dsdiagram)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", t)
    return len(re.findall(r"[A-Za-z]{2,}", t))

def lint_chapter(c, strict_sections=True):
    f = ROOT / c["file"]
    name = f.name
    if not f.exists(): say("ERROR", name, "file missing"); return
    raw = f.read_text(); t = strip_comments(raw)
    if r"\stubchapter" in t:
        print("STUB  %-45s not written yet" % name); return
    is_app = c["id"].startswith("app")
    if not re.search(r"\\chapter\{", t): say("ERROR", name, "no \\chapter{}")
    slug = c["slug"]
    if r"\label{%s}" % ("app:" + slug if is_app else "ch:" + slug) not in t:
        say("ERROR", name, "missing chapter label \\label{%s}" % ("app:" + slug if is_app else "ch:" + slug))
    if re.search(r"\\todo\{", t): say("WARN", name, "contains \\todo{} (must be resolved before final)")
    if re.search(r"\bTODO\b|\bFIXME\b|\bXXX\b|lorem ipsum", t, re.I) and "\\todo{" not in t: say("ERROR", name, "TODO/FIXME/XXX/lorem left in text")
    for m in re.finditer(r"\b(?:the |these |this |see |in )?slides?\b(?!\s*\\)", re.sub(r"\\figsource\{[^}]*\}|\\exmeta\{[^}]*\}\{[^}]*\}|\\chaptersources\{[^}]*\}", "", t), re.I):
        say("WARN", name, "mentions 'slide(s)': notes must stand alone ('%s')" % m.group(0)); break
    w = words(t)
    tp = c.get("target_pages") or 14
    minw = 220 * (tp - 6)
    if not is_app and w < minw: say("WARN", name, "only ~%d words (target %d pages => expected >= ~%d words)" % (w, tp, minw))
    if is_app:
        print("OK    %-45s ~%d words (appendix: structural checks skipped)" % (name, w)); return
    # mandatory furniture
    for env in ("learningobjectives", "chaptersummary", "reviewquestions", "tfquestions"):
        if r"\begin{%s}" % env not in t: say("ERROR", name, "missing \\begin{%s}" % env)
    if r"\prerequisites{" not in t: say("ERROR", name, "missing \\prerequisites{}")
    if r"\chaptersources{" not in t: say("ERROR", name, "missing \\chaptersources{}")
    if r"\begin{examtip}" not in t: say("ERROR", name, "no \\begin{examtip} (Exam focus) box")
    if r"\begin{pitfall}" not in t: say("WARN", name, "no \\begin{pitfall} (Common mistake) box")
    if r"\begin{intuition}" not in t: say("WARN", name, "no \\begin{intuition} box")
    # counts
    def count_items(envname):
        return sum(len(re.findall(r"\\item\b", b)) for b in env_body(t, envname))
    n_rev, n_tf = count_items("reviewquestions"), count_items("tfquestions")
    if n_rev < MIN["review"]: say("ERROR", name, "%d review questions (< %d)" % (n_rev, MIN["review"]))
    if n_tf < MIN["tf"]: say("ERROR", name, "%d T/F items (< %d)" % (n_tf, MIN["tf"]))
    ex = re.findall(r"\\begin\{exercise\}\{[^}]*\}\{([^}]+)\}", t)
    sol = re.findall(r"\\begin\{solution\}\{([^}]+)\}", t)
    if len(ex) < MIN["exercises"]: say("ERROR", name, "%d exercises (< %d)" % (len(ex), MIN["exercises"]))
    for l in ex:
        if "exe:" + l not in sol: say("ERROR", name, "exercise '%s' has no \\begin{solution}{exe:%s}" % (l, l))
    for l in sol:
        if not l.startswith("exe:") or l[4:] not in ex: say("ERROR", name, "solution '%s' refers to no exercise" % l)
    if len(ex) and len(re.findall(r"\\exmeta\{", t)) < len(ex): say("WARN", name, "some exercises lack \\exmeta{difficulty}{origin}")
    if len(re.findall(r"\\begin\{(definition|property|theorem|lemma)\}", t)) < MIN["definitions"]: say("WARN", name, "fewer than %d definition/property/theorem boxes" % MIN["definitions"])
    if len(re.findall(r"\\begin\{example\}", t)) < MIN["examples"]: say("WARN", name, "fewer than %d worked examples" % MIN["examples"])
    if len(re.findall(r"\\begin\{figure\}", t)) < MIN["figures"]: say("WARN", name, "fewer than %d figures" % MIN["figures"])
    # figures: captions + labels
    for fig in env_body(t, "figure"):
        if r"\caption" not in fig: say("ERROR", name, "figure without caption")
        if not re.search(r"\\label\{fig:", fig): say("ERROR", name, "figure without \\label{fig:...}")
    if r"\includegraphics" in t and "\\figsource" not in t: say("WARN", name, "extracted images used but no \\figsource{} credit in captions")
    for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", t):
        p = m.group(1)
        if not any((ROOT / "assets" / "figures" / (p + ext)).exists() for ext in ("", ".png", ".pdf", ".jpg")):
            say("ERROR", name, "image not found: %s" % p)
    # Solutions section
    if r"\section{Solutions}" not in t and r"\solutionsection" not in t: say("ERROR", name, "no Solutions section (\\solutionsection)")
    # answers to review questions and T/F (exam answers need a motivation)
    for marker, n_expected, what in ((r"\subsection*{Answers to the review questions}", n_rev, "review questions"),
                                     (r"\subsection*{Answers to the true/false questions}", n_tf, "T/F items")):
        if marker not in t:
            say("ERROR", name, "missing %s in the Solutions section" % marker); continue
        tail = t.split(marker, 1)[1]
        nxt = re.search(r"\\subsection\*\{|\\begin\{solution\}|\\chapter|\\section", tail)
        part = tail[:nxt.start()] if nxt else tail
        got = len(re.findall(r"\\item\b", part))
        if got != n_expected: say("ERROR", name, "%d answers for %d %s" % (got, n_expected, what))
        if "T/F" in what and len(re.findall(r"\\textbf\{(True|False)\.?\}", part)) != got:
            say("WARN", name, "every T/F answer should start with \\textbf{True.} or \\textbf{False.} plus a justification")
    # algorithms need captions/labels
    for a in env_body(t, "algorithm"):
        if r"\caption" not in a: say("ERROR", name, "algorithm without \\caption")
    # citations used?
    print("OK    %-45s ~%d words, %d review, %d T/F, %d exercises" % (name, w, n_rev, n_tf, len(ex)))

def lint_global(chs):
    labels = collections.defaultdict(list)
    for c in chs:
        f = ROOT / c["file"]
        if f.exists():
            for m in re.finditer(r"\\label\{([^}]+)\}", strip_comments(f.read_text())): labels[m.group(1)].append(f.name)
    for l, fs in labels.items():
        if len(fs) > 1: say("ERROR", "(global)", "duplicate label %s in %s" % (l, ", ".join(fs)))
    bib = (ROOT / "references.bib").read_text()
    keys = set(re.findall(r"@\w+\{([^,]+),", bib))
    for c in chs:
        f = ROOT / c["file"]
        if f.exists():
            for m in re.finditer(r"\\cite\w*\{([^}]+)\}", strip_comments(f.read_text())):
                for k in m.group(1).split(","):
                    if k.strip() not in keys: say("ERROR", f.name, "cited key not in references.bib: %s" % k.strip())

def lint_log():
    log = ROOT / "build" / "main.log"
    if not log.exists(): print("(no build/main.log: run make first)"); return
    t = log.read_text(errors="replace")
    for pat, label in ((r"LaTeX Warning: Reference `([^']+)' on page \d+ undefined", "undefined reference"),
                       (r"LaTeX Warning: Citation `([^']+)' on page \d+ undefined", "undefined citation"),
                       (r"LaTeX Warning: Label `([^']+)' multiply defined", "multiply defined label"),
                       (r"Missing character: There is no (.+?) in font", "missing glyph")):
        for m in sorted(set(re.findall(pat, t))): say("ERROR", "build/main.log", "%s: %s" % (label, m))
    ov = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*lines? (\d+)", t)
    big = [o for o in ov if float(o[0]) > 12]
    if big: say("WARN", "build/main.log", "%d overfull boxes > 12pt (e.g. %spt near line %s)" % (len(big), big[0][0], big[0][1]))

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    chs = [c for c in chapters() if not args or any(c["id"] == a or c["id"].endswith(a) for a in args)]
    if "--exemplar" in sys.argv:
        chs = [dict(id="ch03", slug="point_to_point_links", file="plan/exemplar/ch03_exemplar.tex")]
    for c in chs: lint_chapter(c)
    if not args: lint_global(chs)
    if "--log" in sys.argv: lint_log()
    strict = "--strict" in sys.argv
    print("\n%d error(s), %d warning(s)" % (errors, warns))
    sys.exit(1 if errors or (strict and warns) else 0)

if __name__ == "__main__":
    main()
