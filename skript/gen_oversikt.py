"""Lager out/0_Oversikt.pdf fra kurs.json, indeksen, spec-filene og de ferdige heftene.

Bruk: .venv/bin/python -W ignore gen_oversikt.py
Faste tekster hentes fra kurs.json:
  "oversikt": {"om": "...", "bruk": ["punkt", ...], "kvalitet": ["punkt", ...], "merknader": ["..."]}
  "plan": [["16.11", "T01–T03 + Sett01–03"], ...]
Tall (antall oppgaver, sider, kilder, utelatte grensetilfeller) regnes ut, de skrives aldri for hånd.
Tekstene er ren tekst: tegn som # $ * _ blir escapet.
"""
import collections
import glob
import json
import os

import pymupdf as fitz
import typst

from kurs import K, KODE, NAVN, SPRAK, T, TEMAER, W

O = K.get("oversikt", {})
NB = SPRAK == "nb"


def esc(s):
    s = str(s)
    for ch in "\\#$*_@<>[]`":
        s = s.replace(ch, "\\" + ch)
    return s


index = {}
for f in glob.glob(os.path.join(W, "index", "*.json")):
    e = json.load(open(f))
    for t in e["tasks"]:
        index[f"{e['exam_id']}:{t['task']}"] = (e, t)

teori_rows = []
for k, n in TEMAER.items():
    pdf = os.path.join(W, "teori", f"{k}.pdf")
    if os.path.exists(pdf):
        teori_rows.append(f"[{k}], [{esc(n)}], [{len(fitz.open(pdf))}]")


def spec_rows(pattern, mock):
    rows = []
    for f in sorted(glob.glob(os.path.join(W, "sets", pattern))):
        s = json.load(open(f))
        n = own = pts = 0
        for sec in s["sections"]:
            for it in sec["items"]:
                n += 1
                own += "own" in it
                pts += it.get("points") or 0
        last = str(pts) if mock else str(own)
        rows.append(f"[{esc(s['title'])}], [{n}], [{last}]")
    return rows


sett_rows, prove_rows = spec_rows("Sett*.json", False), spec_rows("Prove*.json", True)
pc = collections.Counter(t.get("pensum") for _, t in index.values())
grense = sorted((f"{e['label']}, {T['oppg_kort']} {t['task']}", t.get("reason", ""))
                for e, t in index.values() if t.get("pensum") == "grense")


def punkt(xs):
    return "\n".join(f"- {esc(x)}" for x in xs)


def tabell(cols, head, rows):
    if not rows:
        return ""
    return (f'#table(columns: {cols}, stroke: 0.4pt + luma(200), inset: 4pt, '
            f'fill: (x, y) => if y == 0 {{ rgb("#e8f0f8") }},\n  {head},\n  ' + ",\n  ".join(rows) + "\n)")


L = (dict(om="Hva dette er", bruk="Slik bruker du det", plan="Plan fram til eksamen", teori="Teorihefter",
          sett="Temasett", prove="Prøveeksamener", kval="Metode og kvalitetssikring", merk="Merknader",
          blind="Holdt blinde", grense="Utelatte grensetilfeller", tema="Tema", sider="Sider", ant="Oppgaver",
          egne="Egenlagde", dato="Dato", hva="Hva", kode="Kode", grunn="Begrunnelse")
     if NB else
     dict(om="What this is", bruk="How to use it", plan="Plan until the exam", teori="Theory booklets",
          sett="Topic sets", prove="Mock exams", kval="Method and quality assurance", merk="Notes",
          blind="Kept unseen", grense="Excluded borderline problems", tema="Topic", sider="Pages", ant="Problems",
          egne="Self-made", dato="Date", hva="What", kode="Code", grunn="Reason"))

parts = [f'''#set page(paper: "a4", margin: 2cm)
#set text(lang: "{SPRAK}", font: "New Computer Modern", size: 10.5pt)
#set par(justify: true)
#show heading: it => block(text(fill: rgb("#1f4e79"), it))
#block(width: 100%, fill: rgb("#1f4e79"), inset: 12pt, radius: 4pt)[
  #set text(fill: white)
  #text(size: 9pt)[{esc(KODE)} {esc(NAVN)}]
  #v(-4pt)
  #text(size: 18pt, weight: "bold")[{T["oversikt"]}]
]
''']
if O.get("om"):
    parts.append(f"= {L['om']}\n{esc(O['om'])}\n")
if O.get("bruk"):
    parts.append(f"= {L['bruk']}\n{punkt(O['bruk'])}\n")
if K.get("plan"):
    parts.append(f"= {L['plan']}\n" + tabell("(auto, 1fr)", f"[*{L['dato']}*], [*{L['hva']}*]",
                                             [f"[{esc(a)}], [{esc(b)}]" for a, b in K["plan"]]))
if teori_rows:
    parts.append(f"= {L['teori']}\n" + tabell("(auto, 1fr, auto)", f"[*{L['kode']}*], [*{L['tema']}*], [*{L['sider']}*]", teori_rows))
if sett_rows:
    parts.append(f"= {L['sett']}\n" + tabell("(1fr, auto, auto)", f"[*{L['sett']}*], [*{L['ant']}*], [*{L['egne']}*]", sett_rows))
if prove_rows:
    parts.append(f"= {L['prove']}\n" + tabell("(1fr, auto, auto)", f"[*{L['prove']}*], [*{L['ant']}*], [*{T['poeng'].capitalize()}*]", prove_rows))
if K.get("blinde_beskrivelse"):
    parts.append(f"= {L['blind']}\n{punkt(K['blinde_beskrivelse'])}\n")
kval = list(O.get("kvalitet", []))
kval.append((f"Indeksert {len(index)} oppgaver fra {len(glob.glob(os.path.join(W, 'index', '*.json')))} kilder: "
             f"{pc['inn']} i pensum, {pc['grense']} grensetilfeller (ikke brukt), {pc['ut']} utenfor pensum.") if NB else
            (f"Indexed {len(index)} problems from {len(glob.glob(os.path.join(W, 'index', '*.json')))} sources: "
             f"{pc['inn']} in syllabus, {pc['grense']} borderline (not used), {pc['ut']} outside syllabus."))
parts.append(f"= {L['kval']}\n{punkt(kval)}\n")
if O.get("merknader"):
    parts.append(f"= {L['merk']}\n{punkt(O['merknader'])}\n")
if grense:
    parts.append(f"= {L['grense']}\n#set text(size: 9pt)\n" + tabell("(auto, 1fr)", f"[*{T['oppgave']}*], [*{L['grunn']}*]",
                                                                      [f"[{esc(a)}], [{esc(b)}]" for a, b in grense]))

os.makedirs(os.path.join(W, "tmp"), exist_ok=True)
os.makedirs(os.path.join(W, "out"), exist_ok=True)
src = os.path.join(W, "tmp", "oversikt.typ")
open(src, "w").write("\n".join(parts))
out = os.path.join(W, "out", "0_Oversikt.pdf" if NB else "0_Overview.pdf")
typst.compile(src, output=out, root="/")
print(out, f"({len(fitz.open(out))} sider)")
