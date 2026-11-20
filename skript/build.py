#!/usr/bin/env python
"""Bygger temasett og prøveeksamener av vektorutklipp + egenlagde oppgaver.

Bruk (fra arbeidsmappen):  .venv/bin/python -W ignore build.py sets/<spec>.json [flere ...]
Lager out/<subdir>/<file>_oppgaver.pdf og ..._losningsforslag.pdf. Spec-format: se nederst.
"""
import glob
import json
import os
import re
import sys

import pymupdf as fitz
import typst

from kurs import K, KODE, NAVN, P, SPRAK, T, W

OUTDIR = os.environ.get("OUTDIR", os.path.join(W, "out"))
OWN = os.path.join(W, "own")
TMP = os.path.join(W, "tmp")
os.makedirs(TMP, exist_ok=True)

A4 = fitz.paper_rect("a4")
MX, MTOP, MBOT = 45, 50, 50
AW = A4.width - 2 * MX
BLAA = (0.12, 0.31, 0.47)

STAR = {1: "★☆☆", 2: "★★☆", 3: "★★★"}
DIFF = T["diff"]


SUP = str.maketrans("0123456789+-()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿ")
SUB = str.maketrans("0123456789+-()nkix", "₀₁₂₃₄₅₆₇₈₉₊₋₍₎ₙₖᵢₓ")


def pretty(t):
    """Gjør ASCII-matte i titler penere (x^2 -> x², a_{n+1} -> aₙ₊₁ osv.)."""
    t = str(t)
    t = re.sub(r"\^\{([0-9+\-()n]+)\}", lambda m: m.group(1).translate(SUP), t)
    t = re.sub(r"\^\{([^}]*)\}", lambda m: "^(" + m.group(1) + ")", t)
    t = re.sub(r"\^\((-?[0-9n]+)\)", lambda m: m.group(1).translate(SUP), t)
    t = re.sub(r"\^(-?[0-9n]+)(?![0-9a-zA-Z])", lambda m: m.group(1).translate(SUP), t)
    t = re.sub(r"_\{([0-9+\-()nkix]+)\}", lambda m: m.group(1).translate(SUB), t)
    t = re.sub(r"_([0-9nkix])(?![0-9a-zA-Z])", lambda m: m.group(1).translate(SUB), t)
    for a, b in (("sqrt", "√"), ("<=", "≤"), (">=", "≥"), ("->", "→"), ("!=", "≠"), ("lambda", "λ"),
                 ("epsilon", "ε"), ("delta", "δ"), ("infty", "∞"), ("*", "·")):
        t = t.replace(a, b)
    t = re.sub(r"\bpi\b", "π", t)
    return t

# ---------------------------------------------------------------- indeks
def load_index():
    ix = {}
    for f in glob.glob(os.path.join(W, "index", "*.json")):
        e = json.load(open(f))
        for t in e["tasks"]:
            ix[f"{e['exam_id']}:{t['task']}"] = (e, t)
    return ix


_docs = {}


def src(path):
    path = P(path)
    if path not in _docs:
        _docs[path] = fitz.open(path)
    return _docs[path]


def content_rect(page, band, pad=3.0):
    """Stram inn et utklipp til faktisk innhold innenfor y-båndet."""
    xs0, ys0, xs1, ys1 = [], [], [], []

    def add(r):
        r = fitz.Rect(r) & band
        if r.is_empty or r.width < 0.5 and r.height < 0.5:
            return
        xs0.append(r.x0); ys0.append(r.y0); xs1.append(r.x1); ys1.append(r.y1)

    for b in page.get_text("dict", clip=band)["blocks"]:
        add(b["bbox"])
    try:
        for d in page.get_drawings():
            r = d["rect"]
            if r.width > page.rect.width * 0.95 and r.height > page.rect.height * 0.9:
                continue  # rammer rundt hele siden
            add(r)
    except Exception:
        pass
    for img in page.get_image_info():
        add(img["bbox"])
    if not xs0:
        return band
    r = fitz.Rect(min(xs0) - pad, min(ys0) - pad, max(xs1) + pad, max(ys1) + pad)
    return r & page.rect


# ---------------------------------------------------------------- typst-hjelp
TYP_HEAD = '''#set page(width: {w}pt, height: auto, margin: (x: 8pt, y: 4pt))
#set text(lang: "{lang}", font: "New Computer Modern", size: 11pt)
#set par(justify: true, leading: 0.62em)
#set enum(numbering: "a)")
'''


def typst_snippet(body, name, width=AW):
    """Kompiler en Typst-bit til en énsides PDF med automatisk høyde."""
    f = os.path.join(TMP, name + ".typ")
    open(f, "w").write(TYP_HEAD.format(w=width + 16, lang=SPRAK) + body)
    out = os.path.join(TMP, name + ".pdf")
    typst.compile(f, output=out, root="/")
    return out


def own_files(oid):
    o = os.path.join(OWN, oid + ".typ")
    l = os.path.join(OWN, oid + "_lf.typ")
    meta = json.load(open(os.path.join(OWN, oid + ".json")))
    return o, l, meta


# ---------------------------------------------------------------- flyt-layout
class Flow:
    def __init__(self, doc, footer):
        self.doc, self.footer = doc, footer
        self.page = None
        self.y = None

    def new_page(self):
        self.page = self.doc.new_page(width=A4.width, height=A4.height)
        self.y = MTOP

    def room(self):
        return A4.height - MBOT - self.y

    def header(self, left, right="", keep=60):
        if self.page is None or self.room() < 24 + keep:
            self.new_page()
        r = fitz.Rect(MX, self.y, MX + AW, self.y + 18)
        self.page.draw_rect(r, color=None, fill=(0.91, 0.94, 0.97))
        self.page.draw_line(r.tl, r.bl, color=BLAA, width=2.5)
        html = (f'<div style="font-family: sans-serif; font-size: 9.5pt; color: #1f4e79;">'
                f'<b>{left}</b><span style="color:#555"> {right}</span></div>')
        self.page.insert_htmlbox(fitz.Rect(r.x0 + 6, r.y0 + 3, r.x1 - 4, r.y1 + 2), html)
        self.y += 24

    def note(self, text):
        html = f'<div style="font-family: sans-serif; font-size: 8.5pt; color: #555;">{text}</div>'
        # mål høyden på et skrapark
        tmp = fitz.open()
        tp = tmp.new_page(width=A4.width, height=A4.height)
        spare, _ = tp.insert_htmlbox(fitz.Rect(MX + 4, 0, MX + AW, 300), html)
        h = 300 - spare if spare >= 0 else 40
        if self.page is None or self.room() < h + 4:
            self.new_page()
        self.page.insert_htmlbox(fitz.Rect(MX + 4, self.y, MX + AW, self.y + h + 2), html)
        self.y += h + 4

    def clip(self, sdoc, pno, rect, maxscale=1.0):
        w, h = rect.width, rect.height
        s = min(maxscale, AW / w)
        full = A4.height - MTOP - MBOT
        if h * s > full:
            s = full / h
        if self.page is None or h * s > self.room():
            self.new_page()
        x0 = MX + (AW - w * s) / 2 if w * s < AW - 1 else MX
        x0 = MX  # venstrejuster (eksamenstekst ser best ut slik)
        dst = fitz.Rect(x0, self.y, x0 + w * s, self.y + h * s)
        self.page.show_pdf_page(dst, sdoc, pno, clip=rect)
        self.y += h * s + 4

    def gap(self, h=10):
        self.y = (self.y or MTOP) + h

    def finish(self):
        n = len(self.doc)
        for i, pg in enumerate(self.doc):
            html = (f'<div style="font-family: sans-serif; font-size: 7.5pt; color:#999; text-align:center">'
                    f'{self.footer} · {T['side']} {i + 1} {T['av']} {n}</div>')
            pg.insert_htmlbox(fitz.Rect(MX, A4.height - 32, MX + AW, A4.height - 18), html)


def clip_blocks(pdf, clips, trim=True):
    d = src(pdf)
    out = []
    for c in clips:
        pg = d[c["page"]]
        band = fitz.Rect(c.get("x0", 0), c["y0"], c.get("x1", pg.rect.width), c["y1"])
        r = content_rect(pg, band) if trim else band
        out.append(("clip", d, c["page"], r))
    return out


def own_blocks(typfile, name):
    body = open(typfile).read()
    pdf = typst_snippet(body, name)
    d = fitz.open(pdf)
    _docs[pdf] = d
    pg = d[0]
    r = content_rect(pg, pg.rect, pad=2)
    full = A4.height - MTOP - MBOT - 90
    out = []
    if r.height <= full:
        return [("clip", d, 0, r)]
    # del høye egenlagde tekster ved tekstlinjegrenser
    lines = sorted({round(b["bbox"][3], 1) for b in pg.get_text("dict")["blocks"] for b in [b]})
    y = r.y0
    while y < r.y1 - 1:
        target = y + full
        cands = [l for l in lines if y + 50 < l <= target]
        y1 = min(r.y1, (max(cands) + 2) if cands and target < r.y1 else target)
        out.append(("clip", d, 0, fitz.Rect(r.x0, y, r.x1, y1)))
        y = y1
    return out


def block_height(b):
    if b[0] == "note":
        return 14 + 11 * (len(b[1]) // 110)
    _, d, pno, r = b
    s = min(1.0, AW / r.width)
    return min(r.height * s, A4.height - MTOP - MBOT)


def place(flow, blocks):
    for b in blocks:
        if b[0] == "note":
            flow.note(b[1])
        else:
            flow.clip(b[1], b[2], b[3])


# ---------------------------------------------------------------- forside
def esc(s):
    return str(s).replace("\\", "\\\\").replace("#", "\\#").replace("$", "\\$").replace("*", "\\*").replace("_", "\\_").replace("@", "\\@").replace("<", "\\<")


def cover(spec, rows, kind):
    """kind = 'oppg' | 'lf'. rows: liste av dict(nr, tittel, kilde, stars, diff, min, poeng)."""
    eksamen = spec.get("exam_style", False)
    sub = T["lf"] if kind == "lf" else (T["oppgaver"] if not eksamen else T["oppgavesett"])
    tab = []
    for r in rows:
        cells = [r["nr"], esc(r["tittel"]), esc(r["kilde"])]
        if eksamen:
            cells += [str(r.get("poeng", ""))]
        else:
            cells += [r["stjerner"], r["diff"]]
        cells += [str(r.get("min", ""))]
        tab.append("[" + "], [".join(cells) + "]")
    if eksamen:
        cols = "(auto, 1fr, auto, auto, auto)"
        head = f"[*{T['nr']}*], [*{T['oppgave']}*], [*{T['kilde'].capitalize()}*], [*{T['poeng'].capitalize()}*], [*{T['min']}*]"
    else:
        cols = "(auto, 1fr, auto, auto, auto, auto)"
        head = f"[*{T['nr']}*], [*{T['oppgave']}*], [*{T['kilde'].capitalize()}*], [*{T['rel']}*], [*{T['niva']}*], [*{T['min']}*]"
    intro = spec.get("intro_lf" if kind == "lf" else "intro", "")
    body = f'''#set page(paper: "a4", margin: (x: {MX}pt, top: 45pt, bottom: 50pt))
#set text(lang: "{SPRAK}", font: "New Computer Modern", size: 10.5pt)
#set par(justify: true)
#block(width: 100%, fill: rgb("#1f4e79"), inset: 12pt, radius: 4pt)[
  #set text(fill: white)
  #text(size: 9pt)[{esc(KODE)} {esc(NAVN)} · {esc(spec.get("kicker", "Temasett"))} · {sub}]
  #v(-4pt)
  #text(size: 18pt, weight: "bold")[{esc(spec["title"])}]
]
{intro}

#v(4pt)
#set text(size: 9pt)
#table(columns: {cols}, stroke: 0.4pt + luma(200), inset: 4pt, fill: (x, y) => if y == 0 {{ rgb("#e8f0f8") }},
  {head},
  {", ".join(tab)}
)
#v(6pt)
#text(size: 8.5pt, fill: luma(110))[{esc(spec.get("legend", K.get("forklaring", "")))}]
'''
    name = re.sub(r"\W+", "_", spec["file"]) + "_" + kind + "_cover"
    f = os.path.join(TMP, name + ".typ")
    open(f, "w").write(body)
    out = os.path.join(TMP, name + ".pdf")
    typst.compile(f, output=out, root="/")
    return fitz.open(out)


# ---------------------------------------------------------------- bygg
def short_label(e):
    return e["label"]


def build(specfile, ix):
    spec = json.load(open(specfile))
    eksamen = spec.get("exam_style", False)
    rows, items = [], []
    n = 0
    for sec in spec["sections"]:
        for it in sec["items"]:
            n += 1
            nr = it.get("nr", str(n))
            if "ref" in it:
                e, t = ix[it["ref"]]
                kilde = f"{short_label(e)}, {T['oppg_kort']} {t['task']}"
                row = dict(nr=nr, tittel=pretty(it.get("title", t["title"])), kilde=kilde,
                           stjerner=STAR[int(it.get("stars", t["stars"]))], diff=DIFF[int(t.get("difficulty", 2))],
                           min=it.get("min", t.get("est_minutes", "")), poeng=it.get("points", ""))
            else:
                o, l, meta = own_files(it["own"])
                row = dict(nr=nr, tittel=pretty(it.get("title", meta["title"])), kilde=meta.get("kilde", T["egen"]),
                           stjerner=STAR[int(it.get("stars", meta.get("stars", 2)))], diff=DIFF[int(meta.get("difficulty", 2))],
                           min=it.get("min", meta.get("est_minutes", "")), poeng=it.get("points", ""))
            rows.append(row)
            items.append((sec, it, row))

    os.makedirs(OUTDIR, exist_ok=True)
    for kind in ("oppg", "lf"):
        doc = cover(spec, rows, kind)
        flow = Flow(doc, f"{KODE} · {spec['title']} · {T['lf'].lower() if kind == 'lf' else T['oppgaver'].lower()}")
        last_sec = None
        for sec, it, row in items:
            if eksamen:
                left = f"{T['oppgave']} {row['nr']}" + (f" – {T['losning']}" if kind == "lf" else "")
                right = f"({row['poeng']} {T['poeng']}) · {T['kilde']}: {row['kilde']}" if row["poeng"] else f"{T['kilde']}: {row['kilde']}"
            else:
                left = f"{T['oppgave']} {row['nr']}" + (f" – {T['losning']}" if kind == "lf" else "") + f"  {row['stjerner']}"
                right = f"· {row['kilde']} · {row['diff']} · ~{row['min']} min"
            blocks = []
            if "ref" in it:
                e, t = ix[it["ref"]]
                if kind == "oppg":
                    if it.get("context_clips"):
                        blocks += clip_blocks(e["oppg_pdf"], it["context_clips"])
                    blocks += clip_blocks(e["oppg_pdf"], it.get("oppg_clips", t["oppg_clips"]))
                    if it.get("note"):
                        blocks.append(("note", it["note"]))
                else:
                    lfc = it.get("lf_clips", t.get("lf_clips") or [])
                    if lfc and e.get("lf_pdf"):
                        blocks += clip_blocks(e["lf_pdf"], lfc)
                    elif it.get("own_lf"):
                        blocks += own_blocks(os.path.join(OWN, it["own_lf"] + ".typ"), it["own_lf"])
                    else:
                        blocks.append(("note", T["ingen_lf"]))
                    if it.get("lf_note"):
                        blocks.append(("note", it["lf_note"]))
            else:
                o, l, meta = own_files(it["own"])
                blocks += own_blocks(o if kind == "oppg" else l, it["own"] + ("" if kind == "oppg" else "_lf"))
            if blocks:
                keep = block_height(blocks[0])
                if keep < 80 and len(blocks) > 1:
                    keep += block_height(blocks[1])
                keep = min(keep, A4.height - MTOP - MBOT - 90)
            else:
                keep = 40
            if sec["name"] != last_sec:
                last_sec = sec["name"]
                if flow.page is None:
                    flow.new_page()
                if sec["name"]:
                    need = 24 + (16 if sec.get("intro") and kind == "oppg" else 0) + 24 + keep
                    if flow.room() < need:
                        flow.new_page()
                    flow.page.insert_htmlbox(fitz.Rect(MX, flow.y, MX + AW, flow.y + 22),
                                             f'<div style="font-family: sans-serif; font-size: 12pt; font-weight: bold; color:#1f4e79">{sec["name"]}</div>')
                    flow.y += 24
                    if sec.get("intro") and kind == "oppg":
                        flow.note(sec["intro"])
            flow.header(left, right, keep=keep)
            place(flow, blocks)
            flow.gap(8)
        flow.finish()
        suffix = T["f_oppgaver"] if kind == "oppg" else T["f_lf"]
        out = os.path.join(OUTDIR, spec.get("subdir", ""), f"{spec['file']}_{suffix}.pdf")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        doc.subset_fonts()
        doc.save(out, garbage=4, deflate=True, clean=True)
        print(f"{os.path.getsize(out) / 1e6:5.2f} MB  {len(doc):3d} s  {out}")


if __name__ == "__main__":
    ix = load_index()
    for s in sys.argv[1:]:
        build(s, ix)

# README – spec-format
# {
#   "file": "Sett03_Egenverdier_og_diagonalisering", "subdir": "Temasett",
#   "title": "Temasett 3 – Egenverdier og diagonalisering", "kicker": "Temasett",
#   "intro": "Typst-tekst (forsiden)", "intro_lf": "...", "exam_style": false,
#   "sections": [ {"name": "Del A – TMA4400", "intro": "kort", "items": [
#        {"ref": "TMA4400_2025h:L3"},                     # fra indeks
#        {"ref": "TMA4100_2019h:5", "stars": 3, "note": "..."},
#        {"own": "T03_1"} ]} ]                              # own/T03_1.typ, own/T03_1_lf.typ, own/T03_1.json
# }
# exam_style=true: items kan ha "nr" ("1.1"…) og "points".
