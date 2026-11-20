"""Lager katalog over alle indekserte oppgaver: catalog.tsv + oppsummering per tema."""
import collections
import glob
import json
import os

W = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in sorted(glob.glob(os.path.join(W, "index", "*.json"))):
    e = json.load(open(f))
    for t in e["tasks"]:
        rows.append(dict(ref=f"{e['exam_id']}:{t['task']}", course=e["course"], label=e["label"],
                         topic=t.get("topic", ""), pensum=t.get("pensum"), stars=t.get("stars"),
                         diff=t.get("difficulty"), type=t.get("type"), min=t.get("est_minutes"),
                         title=t.get("title", ""), skills="; ".join(t.get("skills", []) or []),
                         reason=t.get("reason", ""), notes=t.get("notes", ""),
                         lf="ja" if t.get("lf_clips") else "nei"))
cols = ["ref", "topic", "pensum", "stars", "diff", "type", "min", "lf", "title", "skills", "reason", "notes"]
with open(os.path.join(W, "catalog.tsv"), "w") as fo:
    fo.write("\t".join(cols) + "\n")
    for r in rows:
        fo.write("\t".join(str(r[c]).replace("\t", " ").replace("\n", " ") for c in cols) + "\n")
c = collections.Counter((r["topic"], r["pensum"]) for r in rows)
topics = sorted({r["topic"] for r in rows if r["topic"]})
print(f"{len(rows)} oppgaver fra {len(glob.glob(os.path.join(W, 'index', '*.json')))} kilder")
print("tema   inn  grense  ut   (inn ⋆3/⋆2/⋆1)")
for tp in topics:
    s = collections.Counter(r["stars"] for r in rows if r["topic"] == tp and r["pensum"] == "inn")
    print(f"{tp:5s} {c[(tp, 'inn')]:4d} {c[(tp, 'grense')]:6d} {c[(tp, 'ut')]:4d}   ({s[3]}/{s[2]}/{s[1]})")
