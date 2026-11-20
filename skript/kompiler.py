"""Kompilerer teorihefter (Typst) og rendrer sidene til PNG så de kan SES på.

Bruk:  .venv/bin/python -W ignore kompiler.py T03 [T04 ...]     # teori/T03.typ -> teori/T03.pdf + png/teori/T03_sNN.png
       .venv/bin/python -W ignore kompiler.py --alle --verifiser  # alle hefter; kjører også teori/verify_Txx.py
Avslutter med kode 1 hvis et hefte ikke kompilerer, mangler verify-skript, eller verify-skriptet feiler.
"""
import glob
import os
import subprocess
import sys

import pymupdf as fitz
import typst

from kurs import W

TE = os.path.join(W, "teori")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if "--alle" in sys.argv:
    args = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(TE, "T*.typ")))
feil = 0
for k in args:
    src, pdf = os.path.join(TE, k + ".typ"), os.path.join(TE, k + ".pdf")
    try:
        typst.compile(src, output=pdf, root=W)
    except Exception as e:
        print(f"FEIL {k}: {e}"); feil += 1; continue
    d = fitz.open(pdf)
    out = os.path.join(W, "png", "teori")
    os.makedirs(out, exist_ok=True)
    for i, pg in enumerate(d):
        pg.get_pixmap(dpi=70).save(os.path.join(out, f"{k}_s{i + 1:02d}.png"))
    msg = f"OK {k}: {len(d)} sider -> {out}/{k}_sNN.png"
    if "--verifiser" in sys.argv:
        v = os.path.join(TE, f"verify_{k}.py")
        if not os.path.exists(v):
            print(f"FEIL {k}: mangler {v}"); feil += 1; continue
        r = subprocess.run([sys.executable, "-W", "ignore", v], capture_output=True, text=True)
        ok = sum(1 for l in r.stdout.splitlines() if l.startswith("OK  "))
        if r.returncode != 0:
            print(f"FEIL {k}: verify feilet\n{r.stdout[-800:]}{r.stderr[-400:]}"); feil += 1; continue
        msg += f" · {ok} kontroller OK"
    print(msg)
sys.exit(1 if feil else 0)
