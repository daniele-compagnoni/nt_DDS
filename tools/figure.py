#!/usr/bin/env python3
"""Figure workflow for the DDS notes.

  figure.py sheet  <ID> <range> [--cols 4] [--tile 560]
                                               contact sheet of pages/slides -> prints PNG path (open it with Read).
                                               Overview: default. READING a page: --cols 2 --tile 1100 (algorithms/specs are pictures!)
  figure.py show   <ID> <n>                    print page render / slide image paths for one page
  figure.py embedded <ID> <n>                  list embedded raster images on a page/slide
  figure.py crop   <ID> <page> --box x0,y0,x1,y1 --to ch05/name [--dpi 220] [--no-trim] [--caption "..."]
                                               crop a region of a PDF page (fractions 0..1 of page width/height)
  figure.py copy   <ID> <file> --to ch05/name [--caption "..."]
                                               copy an extracted image (sources/<ID>/images/<file>) into assets/
  figure.py list   [chNN]                      show the provenance registry
  figure.py check                              every registry row exists on disk; every \\includegraphics resolves

Output goes to assets/figures/<chNN>/<name>.png and is logged in assets/figures/REGISTRY.tsv
(path, source id, page/slide, box, caption, date) -- the book can always be rebuilt and every
figure traced back to a slide.

POLICY (see CLAUDE.md): prefer redrawing diagrams in TikZ (style/tikz-ds.sty). Use crop/copy only for
screenshots, photos, logos, charts that would be pointless to redraw. Never include a full slide.
"""
import argparse, csv, datetime, re, shutil, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
from common import ROOT, FIG_DIR, REGISTRY_TSV, get_source, parse_range, sources

HEADER = ["path", "source", "page", "box", "caption", "date"]


TW, TH = 560, 400


def load_manifest(s):
    import json
    return json.load(open(s["dir"] / "manifest.json"))


def log(path, src, page, box, caption):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    new = not REGISTRY_TSV.exists()
    with open(REGISTRY_TSV, "a", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        if new: w.writerow(HEADER)
        w.writerow([path, src, page, box, caption, datetime.date.today().isoformat()])


def trim(im, pad=12):
    bg = Image.new(im.mode, im.size, (255, 255, 255) if im.mode == "RGB" else 255)
    diff = ImageChops.difference(im, bg).convert("L").point(lambda p: 255 if p > 14 else 0)
    bb = diff.getbbox()
    if not bb: return im
    x0, y0, x1, y1 = bb
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))


def font(sz):
    for p in ("/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf", "/usr/share/fonts/lm/lmsans10-bold.otf"):
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()


def page_image(s, n):
    if s["kind"] == "pdf":
        p = s["dir"] / "pages" / ("p%03d.png" % n)
        return Image.open(p).convert("RGB") if p.exists() else None
    # pptx: tile the slide's embedded images (no renderer available)
    man = load_manifest(s)[n - 1]
    files = [s["dir"] / "images" / i["file"] for i in man["images"]]
    return files


def cmd_sheet(a):
    global TW, TH
    TW = a.tile; TH = int(a.tile * 0.714)
    s = get_source(a.id)
    pages = parse_range(a.range)
    tiles = []
    if s["kind"] == "pdf":
        for n in pages:
            im = page_image(s, n)
            if im is None: continue
            im.thumbnail((TW, TH)); tiles.append((n, im))
    else:
        man = load_manifest(s)
        for n in pages:
            m = man[n - 1]
            canvas = Image.new("RGB", (TW, TH), "white")
            d = ImageDraw.Draw(canvas)
            d.text((60, 4), (m["title"] or " / ".join(m["text"][:1]))[:60], fill="black", font=font(14))
            files = [s["dir"] / "images" / i["file"] for i in m["images"]][:6]
            k = len(files)
            if k:
                cols = 1 if k == 1 else 2 if k <= 4 else 3
                rows = -(-k // cols)
                cw, ch = TW // cols, (TH - 30) // rows
                for j, f in enumerate(files):
                    try:
                        t = Image.open(f).convert("RGBA"); bgc = Image.new("RGBA", t.size, "white")
                        t = Image.alpha_composite(bgc, t).convert("RGB"); t.thumbnail((cw - 6, ch - 6))
                        canvas.paste(t, ((j % cols) * cw + 3, 30 + (j // cols) * ch + 3))
                    except Exception: pass
            tiles.append((n, canvas))
    if not tiles: sys.exit("nothing to show")
    cols = a.cols; rows = -(-len(tiles) // cols)
    W, H = TW, TH
    sheet = Image.new("RGB", (cols * (W + 8), rows * (H + 8)), (235, 235, 235))
    d = ImageDraw.Draw(sheet)
    for i, (n, im) in enumerate(tiles):
        x, y = (i % cols) * (W + 8) + 4, (i // cols) * (H + 8) + 4
        sheet.paste(im, (x, y))
        d.rectangle([x, y, x + 52, y + 20], fill=(140, 29, 64)); d.text((x + 4, y + 2), "#%d" % n, fill="white", font=font(15))
    out = s["dir"] / "contact"; out.mkdir(exist_ok=True)
    p = out / ("sheet_%s.png" % a.range.replace(",", "_"))
    sheet.save(p); print(p)


def cmd_show(a):
    s = get_source(a.id)
    if s["kind"] == "pdf": print(s["dir"] / "pages" / ("p%03d.png" % a.n))
    else:
        for i in load_manifest(s)[a.n - 1]["images"]: print(s["dir"] / "images" / i["file"], "%dx%d" % (i["w"] or 0, i["h"] or 0))


def cmd_embedded(a):
    s = get_source(a.id)
    for i in load_manifest(s)[a.n - 1]["images"]:
        print(s["dir"] / "images" / i["file"], "%sx%s" % (i["w"], i["h"]))


def dest(to):
    to = re.sub(r"\.(png|jpg|jpeg|pdf)$", "", to)
    p = FIG_DIR / (to + ".png")
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def cmd_crop(a):
    s = get_source(a.id)
    if s["kind"] != "pdf": sys.exit("crop works on PDF sources; for pptx use `copy` of an embedded image")
    x0, y0, x1, y1 = [float(v) for v in a.box.split(",")]
    base = Image.open(s["dir"] / "pages" / ("p%03d.png" % a.page))
    # render at requested dpi, crop in pixel space
    tmp = ROOT / "sources" / ".tmp_render"; tmp.mkdir(exist_ok=True, parents=True)
    subprocess.run(["pdftoppm", "-r", str(a.dpi), "-png", "-f", str(a.page), "-l", str(a.page), "-singlefile",
                    str(s["path"]), str(tmp / "r")], check=True)
    im = Image.open(tmp / "r.png").convert("RGB")
    W, H = im.size
    im = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    if not a.no_trim: im = trim(im)
    out = dest(a.to); im.save(out, optimize=True)
    log(str(out.relative_to(ROOT / "assets")), a.id, a.page, a.box, a.caption or "")
    print(out, "%dx%d" % im.size)


def cmd_copy(a):
    s = get_source(a.id)
    src = s["dir"] / "images" / a.file
    if not src.exists(): sys.exit("no such image: %s" % src)
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); im = Image.alpha_composite(bg, im)
    im = im.convert("RGB")
    out = dest(a.to); im.save(out, optimize=True)
    log(str(out.relative_to(ROOT / "assets")), a.id, a.file, "", a.caption or "")
    print(out, "%dx%d" % im.size)


def cmd_list(a):
    if not REGISTRY_TSV.exists(): print("(empty)"); return
    for r in csv.DictReader(open(REGISTRY_TSV), delimiter="\t"):
        if not a.prefix or r["path"].startswith(a.prefix):
            print("%-45s %-5s %-14s %s" % (r["path"], r["source"], r["page"], r["caption"]))


def cmd_check(a):
    bad = 0
    rows = list(csv.DictReader(open(REGISTRY_TSV), delimiter="\t")) if REGISTRY_TSV.exists() else []
    for r in rows:
        if not (ROOT / "assets" / r["path"]).exists(): print("registry row without file:", r["path"]); bad += 1
    logged = {r["path"] for r in rows}
    for tex in list((ROOT / "chapters").glob("*.tex")) + list((ROOT / "appendices").glob("*.tex")):
        for m in re.finditer(r"\\(?:includegraphics|figimg)(?:\[[^\]]*\])?\{([^}]+)\}", tex.read_text()):
            f = m.group(1)
            cands = [FIG_DIR / f, FIG_DIR / (f + ".png"), FIG_DIR / (f + ".pdf"), ROOT / "assets" / f, ROOT / "assets" / "logos" / f]
            if not any(c.exists() for c in cands):
                print("%s: missing image %s" % (tex.name, f)); bad += 1
            elif (FIG_DIR / (f if f.endswith(".png") else f + ".png")).exists() and "figures/" + f not in logged and f + ".png" not in logged and f not in logged:
                if "/" in f and not f.endswith(".pdf"):
                    print("%s: raster %s has no provenance row in REGISTRY.tsv" % (tex.name, f)); bad += 1
    print("OK" if not bad else "%d problem(s)" % bad); sys.exit(1 if bad else 0)


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("sheet"); p.add_argument("id"); p.add_argument("range"); p.add_argument("--cols", type=int, default=4); p.add_argument("--tile", type=int, default=560, help="tile width px (use 1100 with --cols 2 to read algorithms)"); p.set_defaults(f=cmd_sheet)
    p = sp.add_parser("show"); p.add_argument("id"); p.add_argument("n", type=int); p.set_defaults(f=cmd_show)
    p = sp.add_parser("embedded"); p.add_argument("id"); p.add_argument("n", type=int); p.set_defaults(f=cmd_embedded)
    p = sp.add_parser("crop"); p.add_argument("id"); p.add_argument("page", type=int); p.add_argument("--box", required=True)
    p.add_argument("--to", required=True); p.add_argument("--dpi", type=int, default=220); p.add_argument("--no-trim", action="store_true"); p.add_argument("--caption"); p.set_defaults(f=cmd_crop)
    p = sp.add_parser("copy"); p.add_argument("id"); p.add_argument("file"); p.add_argument("--to", required=True); p.add_argument("--caption"); p.set_defaults(f=cmd_copy)
    p = sp.add_parser("list"); p.add_argument("prefix", nargs="?"); p.set_defaults(f=cmd_list)
    p = sp.add_parser("check"); p.set_defaults(f=cmd_check)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
