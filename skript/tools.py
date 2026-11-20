#!/usr/bin/env python
"""Hjelpeverktøy for indeksering av eksamensoppgaver og visuell kontroll.

Kjør fra arbeidsmappen med venv-pythonen:  .venv/bin/python -W ignore tools.py <kommando> ...

  lines <pdf> [side]          tekstlinjer med koordinater: "p<side> y0-y1 x0 | tekst" (side 0-indeksert)
  heads <pdf>                 bare linjer som ser ut som oppgaveoverskrifter (Oppgave N, Problem N, 1.1, a) ...)
  grid <pdf> <side> <ut.png>  hel side med y-rutenett hvert 25. pt (for skannede sider / matte som bilder)
  crop <pdf> <side> <y0> <y1> <ut.png> [x0 x1]   render et utsnitt
  sider <pdf> <utmappe> [dpi] render alle sider til PNG (for å SE på ferdige PDF-er)
  overlay <index.json> <utmappe>   tegn alle oppg_clips/lf_clips som rammer på sidene -> PNG per side
  check <index.json>          valider skjema og koordinater
  overflow <pdf>              finn tekst som går utenfor sidekanten

Relative PDF-stier tolkes mot kursmappen ("rot" i kurs.json). Blinde filer nektes.
Koordinater er PDF-punkter (1/72 tomme), origo øverst til venstre (PyMuPDF), side 0-indeksert. A4 = 595 x 842 pt.
"""
import json
import os
import re
import sys

import pymupdf as fitz

from kurs import P, TEMAER


def page_lines(doc, pno):
    page = doc[pno]
    d = page.get_text("dict")
    rows = []
    for b in d["blocks"]:
        for l in b.get("lines", []):
            txt = "".join(s["text"] for s in l["spans"]).strip()
            if not txt:
                continue
            x0, y0, x1, y1 = l["bbox"]
            rows.append((round(y0, 1), round(y1, 1), round(x0, 1), txt))
    rows.sort()
    return rows


def cmd_lines(pdf, page=None):
    doc = fitz.open(P(pdf))
    pages = [int(page)] if page is not None else range(len(doc))
    for p in pages:
        r = doc[p].rect
        print(f"=== side {p}  ({r.width:.0f}x{r.height:.0f})")
        for y0, y1, x0, t in page_lines(doc, p):
            print(f"p{p} {y0:6.1f}-{y1:6.1f} x{x0:5.1f} | {t[:110]}")


HEAD = re.compile(r"^(Oppg[aå]ve|Problem|Oppgave)\s*\d+|^\d+(\.\d+)?\s*[a-z]?\)|^\d+\.\d+\s|^[a-h]\)|^\(?[a-h]\)|^\d+\s*$|^\d+\s+[A-ZÆØÅa-zæøå]")


def cmd_heads(pdf):
    doc = fitz.open(P(pdf))
    for p in range(len(doc)):
        for y0, y1, x0, t in page_lines(doc, p):
            if HEAD.match(t) and x0 < 150:
                print(f"p{p} {y0:6.1f}-{y1:6.1f} x{x0:5.1f} | {t[:90]}")


def render(page, clip=None, dpi=80):
    return page.get_pixmap(dpi=dpi, clip=clip)


def cmd_grid(pdf, page, out):
    doc = fitz.open(P(pdf))
    pg = doc[int(page)]
    shape = pg.new_shape()
    W, H = pg.rect.width, pg.rect.height
    y = 0
    while y < H:
        shape.draw_line((0, y), (W, y))
        shape.finish(color=(1, 0, 0) if y % 100 == 0 else (1, 0.7, 0.7), width=0.4)
        pg.insert_text((2, y + 8), str(y), fontsize=7, color=(1, 0, 0))
        y += 25
    shape.commit()
    pg.get_pixmap(dpi=90).save(out)
    print(out)


def cmd_crop(pdf, page, y0, y1, out, x0=None, x1=None):
    doc = fitz.open(P(pdf))
    pg = doc[int(page)]
    r = pg.rect
    clip = fitz.Rect(float(x0) if x0 else r.x0, float(y0),
                     float(x1) if x1 else r.x1, float(y1))
    pg.get_pixmap(dpi=100, clip=clip).save(out)
    print(out)


def cmd_overlay(index, outdir):
    os.makedirs(outdir, exist_ok=True)
    ix = json.load(open(index))
    for kind in ("oppg", "lf"):
        pdf = ix.get(f"{kind}_pdf")
        if not pdf:
            continue
        doc = fitz.open(P(pdf))
        marks = {}
        for t in ix["tasks"]:
            for c in t.get(f"{kind}_clips", []):
                marks.setdefault(c["page"], []).append((t["task"], c, t.get("pensum")))
        for p in sorted(marks):
            pg = doc[p]
            sh = pg.new_shape()
            for tid, c, pen in marks[p]:
                r = fitz.Rect(c.get("x0", pg.rect.x0 + 2), c["y0"], c.get("x1", pg.rect.x1 - 2), c["y1"])
                col = (0, 0.6, 0) if pen == "inn" else (0.9, 0, 0) if pen == "ut" else (0.9, 0.5, 0)
                sh.draw_rect(r)
                sh.finish(color=col, width=1.6)
                pg.insert_text((r.x1 - 40, r.y0 + 12), str(tid), fontsize=11, color=col)
            sh.commit()
            f = os.path.join(outdir, f"{ix['exam_id']}_{kind}_p{p}.png")
            pg.get_pixmap(dpi=60).save(f)
            print(f)


SCHEMA_T = {"task", "title", "topic", "pensum", "reason", "stars", "difficulty",
            "type", "oppg_clips", "lf_clips"}
TOPICS = set(TEMAER)


def cmd_check(index):
    ix = json.load(open(index))
    ok = True
    for k in ("exam_id", "course", "label", "oppg_pdf", "lf_status", "tasks"):
        if k not in ix:
            print("MANGLER felt", k); ok = False
    docs = {}
    for kind in ("oppg", "lf"):
        if ix.get(f"{kind}_pdf"):
            docs[kind] = fitz.open(P(ix[f"{kind}_pdf"]))
    for t in ix["tasks"]:
        miss = SCHEMA_T - set(t)
        if miss:
            print(t.get("task"), "mangler", miss); ok = False
        if t.get("topic") not in TOPICS and t.get("pensum") == "inn":
            print(t["task"], "ukjent topic", t.get("topic")); ok = False
        if t.get("pensum") not in ("inn", "ut", "grense"):
            print(t["task"], "pensum må være inn/ut/grense"); ok = False
        for kind in ("oppg", "lf"):
            for c in t.get(f"{kind}_clips", []):
                d = docs.get(kind)
                if d is None:
                    print(t["task"], kind, "clip men ingen pdf"); ok = False; continue
                if not (0 <= c["page"] < len(d)):
                    print(t["task"], kind, "ugyldig side", c); ok = False; continue
                H = d[c["page"]].rect.height
                if not (0 <= c["y0"] < c["y1"] <= H + 1):
                    print(t["task"], kind, "ugyldig y", c, "H=", H); ok = False
        if t.get("pensum") == "inn" and not t.get("oppg_clips"):
            print(t["task"], "inn i pensum men ingen oppg_clips"); ok = False
    print("OK" if ok else "FEIL FUNNET", f"({len(ix['tasks'])} oppgaver)")
    sys.exit(0 if ok else 1)


def cmd_sider(pdf, outdir, dpi=65):
    os.makedirs(outdir, exist_ok=True)
    doc = fitz.open(pdf if os.path.exists(pdf) else P(pdf))
    stem = os.path.splitext(os.path.basename(pdf))[0]
    for i, pg in enumerate(doc):
        f = os.path.join(outdir, f"{stem}_s{i + 1:02d}.png")
        pg.get_pixmap(dpi=int(dpi)).save(f)
        print(f)


def cmd_overflow(pdf):
    doc = fitz.open(pdf if os.path.exists(pdf) else P(pdf))
    n = 0
    for i, pg in enumerate(doc):
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                x0, y0, x1, y1 = l["bbox"]
                if x1 > pg.rect.width - 8 or x0 < 8 or y1 > pg.rect.height - 8:
                    n += 1
                    print(f"side {i + 1}: tekst utenfor kant ({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f}): "
                          + "".join(sp["text"] for sp in l["spans"])[:70])
    print("OK, ingen overflyt" if n == 0 else f"{n} linjer utenfor kant")


if __name__ == "__main__":
    c, *a = sys.argv[1:]
    {"lines": cmd_lines, "heads": cmd_heads, "grid": cmd_grid, "crop": cmd_crop,
     "overlay": cmd_overlay, "check": cmd_check, "sider": cmd_sider,
     "overflow": cmd_overflow}[c](*a)
