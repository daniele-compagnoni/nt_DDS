#!/usr/bin/env python3
"""Extract every source in material/ into sources/<ID>/ (text, page renders, images).

  tools/extract_all.py            # everything (idempotent; skips finished sources)
  tools/extract_all.py L05 B03    # only these ids
  tools/extract_all.py --force    # redo

Per source:
  text.md          page/slide-by-slide text (what Claude should read first)
  manifest.json    [{n,title,text,images:[{file,w,h}]}]
  pages/pNNN.png   PDF only: page renders (100 dpi) for looking at diagrams
  images/          embedded raster images (PPTX: sNNN_kK.ext, PDF: pNNN-xxx.png)
All of this except text.md/manifest.json is git-ignored and regenerable.
"""
import json, re, shutil, subprocess, sys
from PIL import Image
from common import ROOT, sources

TOOLS = ROOT / "tools"


def run(*a, **k):
    return subprocess.run(a, check=True, capture_output=True, text=True, **k)


def do_pdf(s, force):
    d, pdf = s["dir"], str(s["path"])
    (d / "pages").mkdir(parents=True, exist_ok=True)
    (d / "images").mkdir(exist_ok=True)
    n = int(re.search(r"Pages:\s+(\d+)", run("pdfinfo", pdf).stdout).group(1))
    raw = run("pdftotext", "-layout", pdf, "-").stdout.split("\f")
    if not (d / "pages" / ("p%03d.png" % n)).exists() or force:
        run("pdftoppm", "-r", "100", "-png", "-f", "1", "-l", str(n), pdf, str(d / "pages" / "p"))
        # pdftoppm names p-01.png / p-001.png depending on page count -> normalise
        for f in list((d / "pages").glob("p-*.png")):
            k = int(f.stem.split("-")[1]); f.rename(d / "pages" / ("p%03d.png" % k))
    if not any((d / "images").iterdir()) or force:
        run("pdfimages", "-png", "-p", pdf, str(d / "images" / "img"))
    imgs = {}
    for f in sorted((d / "images").glob("img-*.png")):
        m = re.match(r"img-(\d+)-(\d+)\.png", f.name)
        pg = int(m.group(1))
        try:
            with Image.open(f) as im: w, h = im.size
        except Exception:
            continue
        if w < 40 or h < 40:  # decorative bullets / icons
            f.unlink(); continue
        imgs.setdefault(pg, []).append({"file": f.name, "w": w, "h": h})
    man, md = [], []
    for i in range(1, n + 1):
        txt = raw[i - 1] if i - 1 < len(raw) else ""
        lines = [l.rstrip() for l in txt.splitlines() if l.strip()]
        title = lines[0].strip() if lines else ""
        man.append({"n": i, "title": title, "text": [l.strip() for l in lines], "images": imgs.get(i, [])})
        md.append("## Page %d%s" % (i, (" — " + title[:90]) if title else ""))
        md.extend("    " + l for l in lines)
        if i in imgs:
            md.append("*[embedded images: %s]*" % ", ".join("%s (%dx%d)" % (x["file"], x["w"], x["h"]) for x in imgs[i]))
        md.append("")
    (d / "text.md").write_text("\n".join(md))
    (d / "manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False))
    return "%d pages, %d embedded images" % (n, sum(len(v) for v in imgs.values()))


def do_pptx(s, force):
    d = s["dir"]
    d.mkdir(parents=True, exist_ok=True)
    r = run(sys.executable, "-I", str(TOOLS / "extract_pptx.py"), str(s["path"]), str(d))
    return r.stdout.strip().split(": ", 1)[-1]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    srcs = sources()
    for sid in (args or srcs):
        s = srcs[sid]
        if (s["dir"] / "manifest.json").exists() and not force:
            print("%-5s skip (already extracted)" % sid); continue
        if not s["path"].exists():
            print("%-5s MISSING %s" % (sid, s["file"])); continue
        info = do_pdf(s, force) if s["kind"] == "pdf" else do_pptx(s, force)
        print("%-5s %s" % (sid, info))


if __name__ == "__main__":
    main()
