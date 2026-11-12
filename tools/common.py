"""Shared helpers for the DDS notes tooling (stdlib + Pillow only)."""
import json, os, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MATERIAL = ROOT / "material"
SOURCES_DIR = ROOT / "sources"
FIG_DIR = ROOT / "assets" / "figures"
REGISTRY_TSV = FIG_DIR / "REGISTRY.tsv"


def sources():
    data = json.load(open(ROOT / "plan" / "sources.json"))["sources"]
    for s in data:
        s["kind"] = s["file"].rsplit(".", 1)[-1].lower()
        s["path"] = MATERIAL / s["file"]
        s["dir"] = SOURCES_DIR / s["id"]
    return {s["id"]: s for s in data}


def get_source(sid):
    srcs = sources()
    if sid not in srcs:
        sys.exit("unknown source id %r; known: %s" % (sid, ", ".join(srcs)))
    return srcs[sid]


def chapters():
    return json.load(open(ROOT / "plan" / "chapters.json"))["chapters"]


def parse_range(txt):
    """'5' -> [5]; '3-7' -> [3..7]; '1,4-6' -> [1,4,5,6]."""
    out = []
    for part in txt.split(","):
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1))
        elif part.strip():
            out.append(int(part))
    return out
