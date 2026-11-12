#!/usr/bin/env python3
"""Extract per-slide text, speaker notes and image mapping from a .pptx (stdlib only).

Usage: extract_pptx.py <file.pptx> <out_dir>
Writes:
  <out_dir>/text.md        slide-by-slide text (outline-ordered, with image refs)
  <out_dir>/images/sNNN_kK.<ext>   images copied out, named by slide number and order on slide
  <out_dir>/manifest.json  [{slide, title, images:[{file,w,h,bytes}], text, notes}]
"""
import sys, os, re, json, zipfile, posixpath
import xml.etree.ElementTree as ET
from PIL import Image

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship"

def rels(z, part):
    d, b = posixpath.split(part)
    p = posixpath.join(d, "_rels", b + ".rels")
    out = {}
    if p in z.namelist():
        for r in ET.fromstring(z.read(p)).iter(REL):
            out[r.get("Id")] = (r.get("Type").rsplit("/", 1)[-1], r.get("Target"), r.get("TargetMode"))
    return out

def resolve(part, target):
    return posixpath.normpath(posixpath.join(posixpath.dirname(part), target))

def paras(root):
    for para in root.iter("{%s}p" % NS["a"]):
        t = "".join(x.text or "" for x in para.iter("{%s}t" % NS["a"]))
        lvl = para.find("a:pPr", NS)
        l = int(lvl.get("lvl", 0)) if lvl is not None else 0
        if t.strip():
            yield l, t.strip()

def main(src, out):
    z = zipfile.ZipFile(src)
    os.makedirs(os.path.join(out, "images"), exist_ok=True)
    pres = "ppt/presentation.xml"
    pr = rels(z, pres)
    order = []
    for sid in ET.fromstring(z.read(pres)).iter("{%s}sldId" % NS["p"]):
        rid = sid.get("{%s}id" % NS["r"])
        order.append(resolve(pres, pr[rid][1]))
    manifest, md = [], []
    for n, part in enumerate(order, 1):
        root = ET.fromstring(z.read(part))
        sr = rels(z, part)
        # title
        title = ""
        for sp in root.iter("{%s}sp" % NS["p"]):
            ph = sp.find(".//p:ph", NS)
            if ph is not None and ph.get("type") in ("title", "ctrTitle"):
                title = " ".join(t for _, t in paras(sp)); break
        # body text in shape tree order
        lines = [(l, t) for l, t in paras(root)]
        # images in document order
        imgs = []
        for blip in root.iter("{%s}blip" % NS["a"]):
            rid = blip.get("{%s}embed" % NS["r"])
            if rid in sr and sr[rid][0] == "image":
                imgs.append(resolve(part, sr[rid][1]))
        seen, files = set(), []
        for k, ip in enumerate(imgs, 1):
            if ip in seen: continue
            seen.add(ip)
            ext = ip.rsplit(".", 1)[-1].lower()
            fn = "s%03d_k%d.%s" % (n, k, ext)
            data = z.read(ip)
            open(os.path.join(out, "images", fn), "wb").write(data)
            w = h = None
            try:
                with Image.open(os.path.join(out, "images", fn)) as im: w, h = im.size
            except Exception: pass
            files.append({"file": fn, "w": w, "h": h, "bytes": len(data)})
        notes = ""
        for t, tg, _ in sr.values():
            if t == "notesSlide":
                nr = ET.fromstring(z.read(resolve(part, tg)))
                notes = " ".join(t2 for _, t2 in paras(nr) if not t2.isdigit() and "‹#›" not in t2)
        manifest.append({"slide": n, "title": title, "images": files, "text": [t for _, t in lines], "notes": notes})
        md.append("## Slide %d%s" % (n, (" — " + title) if title else ""))
        for l, t in lines:
            if t == title: continue
            md.append("%s- %s" % ("  " * l, t))
        if files: md.append("*[images: %s]*" % ", ".join("%s (%sx%s)" % (f["file"], f["w"], f["h"]) for f in files))
        if notes: md.append("*Notes:* " + notes)
        md.append("")
    open(os.path.join(out, "text.md"), "w").write("\n".join(md))
    json.dump(manifest, open(os.path.join(out, "manifest.json"), "w"), indent=1)
    print("%s: %d slides, %d images" % (os.path.basename(src), len(order), sum(len(m["images"]) for m in manifest)))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
