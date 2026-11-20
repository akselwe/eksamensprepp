"""Render egenlagde oppgaver for visuell sjekk.
Bruk: .venv/bin/python -W ignore render_own.py <id> [<id> ...]
Lager own/png/<id>.png og own/png/<id>_lf.png (samme bredde/font som i ferdig sett)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
import pymupdf as fitz
from build import typst_snippet, OWN

os.makedirs(os.path.join(OWN, "png"), exist_ok=True)
for oid in sys.argv[1:]:
    json.load(open(os.path.join(OWN, oid + ".json")))  # valider meta
    for suf in ("", "_lf"):
        pdf = typst_snippet(open(os.path.join(OWN, oid + suf + ".typ")).read(), "render_" + oid + suf)
        d = fitz.open(pdf)
        out = os.path.join(OWN, "png", oid + suf + ".png")
        d[0].get_pixmap(dpi=80).save(out)
        print(out, f"høyde {d[0].rect.height:.0f} pt")
