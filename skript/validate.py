"""Regelsjekk for alle spec-filer i sets/ (Sett*.json = temasett, Prove*.json = prøveeksamener).

Kjør: .venv/bin/python validate.py     (avslutter med kode 1 ved feil)
Reglene leses fra kurs.json. Sjekker:
  - hver ref finnes i indeksen med pensum = inn og har oppg_clips; LF finnes eller own_lf er oppgitt
  - ingen ref matcher "forbudte_ref" (f.eks. oppgaver fra blinde eksamener)
  - egenlagde oppgaver (own) finnes i own/ eller er bestilt i sets/own_needed.json
  - ingen duplikater i et sett, og ikke begge i et kjent duplikatpar ("duplikater")
  - temasett: antall oppgaver innenfor temasett.min–maks
  - prøveeksamen: riktig antall/type/poeng per del ("proveeksamen.deler"), ingen gjenbruk på tvers av
    prøveeksamener, maks N oppgaver fra samme kildeeksamen, minuttsum innenfor grensene,
    ingen ref fra "bare_temasett_ref"
"""
import collections
import fnmatch
import glob
import json
import os
import sys

from kurs import K, W

S = os.path.join(W, "sets")
err, warn = [], []

IX = {}
for f in glob.glob(os.path.join(W, "index", "*.json")):
    e = json.load(open(f))
    for t in e["tasks"]:
        IX[f"{e['exam_id']}:{t['task']}"] = (e, t)

nf = os.path.join(S, "own_needed.json")
NEED = {n["id"]: n for n in json.load(open(nf))} if os.path.exists(nf) else {}
FORBUDT = K.get("forbudte_ref", [])
BARE_SETT = K.get("bare_temasett_ref", [])
DUP = [tuple(d) for d in K.get("duplikater", [])]
PE = K.get("proveeksamen", {})
TS = K.get("temasett", {})


def m(ref, pats):
    return any(fnmatch.fnmatch(ref, p) for p in pats)


def key(it):
    return it["ref"] if "ref" in it else "own:" + it["own"]


def own_ok(oid):
    return os.path.exists(os.path.join(W, "own", oid + ".typ")) or oid in NEED


def check_item(it, where):
    if "ref" in it:
        ref = it["ref"]
        if m(ref, FORBUDT):
            err.append(f"{where}: {ref} er forbudt (kurs.json -> forbudte_ref)")
        if ref not in IX:
            err.append(f"{where}: {ref} finnes ikke i indeksen")
            return None
        e, t = IX[ref]
        if t.get("pensum") != "inn":
            err.append(f"{where}: {ref} har pensum={t.get('pensum')} (bare 'inn' er lov)")
        if not it.get("oppg_clips", t.get("oppg_clips")):
            err.append(f"{where}: {ref} mangler oppg_clips")
        if not (it.get("lf_clips") or t.get("lf_clips")):
            if "own_lf" not in it:
                warn.append(f"{where}: {ref} mangler LF og har ikke own_lf")
            elif not own_ok(it["own_lf"]):
                err.append(f"{where}: own_lf {it['own_lf']} verken finnes eller er bestilt")
        return dict(type=t.get("type"), min=it.get("min", t.get("est_minutes") or 0), src=e["exam_id"])
    oid = it["own"]
    fj = os.path.join(W, "own", oid + ".json")
    if os.path.exists(fj):
        meta = json.load(open(fj))
        if not meta.get("verified"):
            err.append(f"{where}: egenlaget {oid} er ikke merket verified (kontrollregn først)")
        if not os.path.exists(os.path.join(W, "own", oid + "_lf.typ")):
            err.append(f"{where}: egenlaget {oid} mangler {oid}_lf.typ")
    elif oid in NEED:
        meta = NEED[oid]
        warn.append(f"{where}: egenlaget {oid} er bestilt, men ikke skrevet ennå")
    else:
        err.append(f"{where}: own {oid} finnes ikke og er ikke bestilt")
        return None
    return dict(type=meta.get("type"), min=it.get("min", meta.get("est_minutes") or 0), src="own:" + oid)


def dup_check(keys, where):
    d = [k for k, c in collections.Counter(keys).items() if c > 1]
    if d:
        err.append(f"{where}: duplikater {d}")
    for a, b in DUP:
        if a in keys and b in keys:
            err.append(f"{where}: inneholder både {a} og {b} (samme oppgave)")


set_keys = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(S, "Sett*.json"))):
    name = os.path.basename(f)[:-5]
    sp = json.load(open(f))
    for k in ("file", "title", "sections"):
        if k not in sp:
            err.append(f"{name}: mangler {k}")
    keys = []
    for sec in sp.get("sections", []):
        for it in sec["items"]:
            check_item(it, name)
            keys.append(key(it))
    dup_check(keys, name)
    lo, hi = TS.get("min", 1), TS.get("maks", 99)
    if not lo <= len(keys) <= hi:
        err.append(f"{name}: {len(keys)} oppgaver (skal være {lo}–{hi})")
    for k in keys:
        set_keys[k].append(name)
    print(f"{name}: {len(keys)} oppgaver")

prove_use = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(S, "Prove*.json"))):
    name = os.path.basename(f)[:-5]
    sp = json.load(open(f))
    if not sp.get("exam_style"):
        err.append(f"{name}: exam_style skal være true")
    deler = PE.get("deler", [])
    secs = sp.get("sections", [])
    if deler and len(secs) != len(deler):
        err.append(f"{name}: {len(secs)} deler, skal være {len(deler)}")
    tot, srcs, keys, poeng = 0, [], [], 0
    for si, sec in enumerate(secs):
        d = deler[si] if si < len(deler) else {}
        if d.get("antall") and len(sec["items"]) != d["antall"]:
            err.append(f"{name} del {si + 1}: {len(sec['items'])} oppgaver, skal være {d['antall']}")
        for i, it in enumerate(sec["items"]):
            meta = check_item(it, name)
            keys.append(key(it))
            if "ref" in it and m(it["ref"], BARE_SETT):
                err.append(f"{name}: {it['ref']} er bare lov i temasett (bare_temasett_ref)")
            if d.get("nr") and it.get("nr") != f"{d['nr']}{i + 1}":
                err.append(f"{name}: nr {it.get('nr')!r}, skal være {d['nr']}{i + 1}")
            if d.get("poeng") is not None and it.get("points") != d["poeng"]:
                err.append(f"{name}: {key(it)} har {it.get('points')} poeng, skal være {d['poeng']}")
            if it.get("points") is None:
                err.append(f"{name}: {key(it)} mangler points")
            poeng += it.get("points") or 0
            if meta:
                if d.get("type") and meta["type"] != d["type"]:
                    err.append(f"{name}: {key(it)} er {meta['type']}, skal være {d['type']}")
                tot += meta["min"] or 0
                if not meta["src"].startswith("own:"):
                    srcs.append(meta["src"])
            prove_use[key(it)].append(name)
    dup_check(keys, name)
    mx = PE.get("maks_per_kilde")
    if mx:
        over = [s for s, c in collections.Counter(srcs).items() if c > mx]
        if over:
            err.append(f"{name}: mer enn {mx} oppgave(r) fra samme kilde: {over}")
    lo, hi = PE.get("min_minutter"), PE.get("maks_minutter")
    if lo and hi and not lo <= tot <= hi:
        err.append(f"{name}: minuttsum {tot} (skal være {lo}–{hi})")
    if PE.get("poengsum") and poeng != PE["poengsum"]:
        err.append(f"{name}: poengsum {poeng}, skal være {PE['poengsum']}")
    print(f"{name}: {len(keys)} oppgaver, {poeng} poeng, {tot} min")

if not PE.get("tillat_gjenbruk"):
    for k, v in prove_use.items():
        if len(v) > 1:
            err.append(f"{k} brukt i flere prøveeksamener: {v}")
for k, v in prove_use.items():
    if k in set_keys:
        warn.append(f"{k} står i både {v} og {set_keys[k]}")
used = set(set_keys) | set(prove_use)
for oid in NEED:
    if "own:" + oid not in used and not any(oid in open(f).read() for f in glob.glob(os.path.join(S, "*.json"))
                                              if not f.endswith("own_needed.json")):
        err.append(f"bestilling {oid} brukes ikke i noe sett")

print(f"\n{len(err)} feil, {len(warn)} advarsler")
for e in err:
    print("FEIL:", e)
for w in warn:
    print("ADVARSEL:", w)
sys.exit(1 if err else 0)
