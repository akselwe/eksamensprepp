"""Felles oppsett for alle skriptene: leser kurs.json i arbeidsmappen.

Alle skriptene ligger i arbeidsmappen (kopiert dit av oppsett.sh), sammen med kurs.json.
P(sti) gjør relative stier absolutte mot kursmappen ("rot") og NEKTER å åpne blinde filer.
"""
import fnmatch
import json
import os
import sys

W = os.path.dirname(os.path.abspath(__file__))
_f = os.path.join(W, "kurs.json")
if not os.path.exists(_f):
    sys.exit(f"Mangler {_f}. Kopier kurs.eksempel.json til kurs.json og fyll inn.")
K = json.load(open(_f))
ROOT = os.path.expanduser(K["rot"])
KODE = K.get("kode", "")
NAVN = K.get("navn", "")
SPRAK = K.get("sprak", "nb")
TEMAER = K.get("temaer", {})
BLINDE = K.get("blinde", [])


def er_blind(path):
    """Sann hvis stien matcher et mønster i kurs.json -> "blinde" (filnavn eller relativ sti, * tillatt)."""
    rel = os.path.relpath(path, ROOT) if os.path.isabs(path) else path
    base = os.path.basename(path)
    return any(fnmatch.fnmatch(rel, m) or fnmatch.fnmatch(base, m) for m in BLINDE)


def P(path, tillat_blind=False):
    """Relative stier tolkes mot kursmappen. Blinde filer stoppes med mindre EP_BLIND=1 er satt."""
    full = path if os.path.isabs(path) else os.path.join(ROOT, path)
    if er_blind(full) and not (tillat_blind or os.environ.get("EP_BLIND") == "1"):
        sys.exit(f"STOPP: {path} er en blind eksamen (kurs.json -> blinde). "
                 "Bare formatagenten skal lese den, og da kun for struktur.")
    return full


TXT = {
    "nb": dict(oppgave="Oppgave", losning="løsning", poeng="poeng", kilde="kilde", side="side", av="av",
               oppgaver="Oppgaver", lf="Løsningsforslag", oppgavesett="Oppgavesett", nr="Nr", rel="Relevans",
               niva="Nivå", min="Min", teorihefte="Teorihefte", oversikt="Oversikt",
               ingen_lf="Det finnes ikke noe offisielt løsningsforslag til denne oppgaven.",
               diff={1: "lett", 2: "middels", 3: "vanskelig"}, egen="Egenlaget", oppg_kort="oppg.",
               f_oppgaver="oppgaver", f_lf="losningsforslag"),
    "en": dict(oppgave="Problem", losning="solution", poeng="points", kilde="source", side="page", av="of",
               oppgaver="Problems", lf="Solutions", oppgavesett="Problem set", nr="No.", rel="Relevance",
               niva="Level", min="Min", teorihefte="Theory booklet", oversikt="Overview",
               ingen_lf="There is no official solution to this problem.",
               diff={1: "easy", 2: "medium", 3: "hard"}, egen="Self-made", oppg_kort="problem",
               f_oppgaver="problems", f_lf="solutions"),
}
T = TXT.get(SPRAK, TXT["nb"])
