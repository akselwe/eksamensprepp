"""Kopierer ferdige PDF-er til leveringsmappen og (valgfritt) deler dem i zip-filer.

Bruk:  .venv/bin/python finalize.py              # kopier til "levering" i kurs.json
       .venv/bin/python finalize.py --zip 9.6    # lag også zip-deler på maks 9.6 MB hver i zip/

Sletter ALDRI noe. Finnes leveringsmappen fra før, stopper skriptet og ber deg spørre brukeren;
kjør da med --oppdater for å kopiere over (filer som ikke lages på nytt blir liggende urørt).
Lager også kilder.zip i leveringsmappen: hele arbeidsmappen uten .venv/tmp/png, slik at
byggeskript, indeks og kilder til heftene ikke går tapt.
"""
import glob
import os
import re
import shutil
import sys
import zipfile

from kurs import K, KODE, TEMAER, W

DEST = os.path.expanduser(K["levering"])
D = K.get("mapper", {"teori": "1_Teori", "sett": "2_Temasett", "prove": "3_Prøveeksamener"})


def slug(s):
    s = s.replace("æ", "ae").replace("ø", "o").replace("å", "a").replace("Æ", "Ae").replace("Ø", "O").replace("Å", "A")
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")[:60]


def copy_all():
    if os.path.isdir(DEST) and os.listdir(DEST) and "--oppdater" not in sys.argv:
        sys.exit(f"STOPP: {DEST} finnes og er ikke tom. Spør brukeren, og kjør så med --oppdater "
                 "(kopierer over, sletter ingenting) eller velg en ny mappe i kurs.json -> levering.")
    n = 0
    t = os.path.join(DEST, D["teori"])
    os.makedirs(t, exist_ok=True)
    for k, navn in TEMAER.items():
        src = os.path.join(W, "teori", f"{k}.pdf")
        if os.path.exists(src):
            shutil.copy(src, os.path.join(t, f"{k}_{slug(navn)}.pdf")); n += 1
    for sub, dst in (("Temasett", D["sett"]), ("Prøveeksamener", D["prove"])):
        files = sorted(glob.glob(os.path.join(W, "out", sub, "*.pdf")))
        if files:
            os.makedirs(os.path.join(DEST, dst), exist_ok=True)
        for f in files:
            shutil.copy(f, os.path.join(DEST, dst, os.path.basename(f))); n += 1
    for f in glob.glob(os.path.join(W, "out", "*.pdf")):
        shutil.copy(f, os.path.join(DEST, os.path.basename(f))); n += 1
    print(f"{n} PDF-er kopiert til {DEST}")


def save_sources():
    z = os.path.join(DEST, "kilder.zip")
    skip = {".venv", "tmp", "png", "zip", "out", "__pycache__"}
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(W):
            dirs[:] = [d for d in dirs if d not in skip]
            for f in files:
                if f.endswith((".png", ".pdf")) and "own" not in root:
                    continue
                p = os.path.join(root, f)
                zf.write(p, os.path.relpath(p, W))
    print(f"Kilder (skript, indeks, hefter, egne oppgaver) lagret i {z} ({os.path.getsize(z) / 1e6:.1f} MB)")


def make_zips(limit_mb):
    limit = limit_mb * 1e6
    files = sorted(glob.glob(os.path.join(DEST, "**", "*.pdf"), recursive=True))
    zdir = os.path.join(W, "zip")
    os.makedirs(zdir, exist_ok=True)
    groups, cur, size = [], [], 0
    for f in files:
        s = os.path.getsize(f)
        if cur and size + s > limit:
            groups.append(cur); cur, size = [], 0
        cur.append(f); size += s
    if cur:
        groups.append(cur)
    stem = f"{KODE}_eksamensprepp"
    for i, g in enumerate(groups, 1):
        name = f"{stem}.zip" if len(groups) == 1 else f"{stem}_del{i}av{len(groups)}.zip"
        p = os.path.join(zdir, name)
        with zipfile.ZipFile(p, "w", zipfile.ZIP_DEFLATED) as z:
            for f in g:
                z.write(f, os.path.join(stem, os.path.relpath(f, DEST)))
        assert zipfile.ZipFile(p).testzip() is None
        print(f"{os.path.getsize(p) / 1e6:5.1f} MB  {len(g):3d} filer  {p}")


if __name__ == "__main__":
    copy_all()
    save_sources()
    if "--zip" in sys.argv:
        make_zips(float(sys.argv[sys.argv.index("--zip") + 1]))
