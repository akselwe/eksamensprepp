#!/bin/bash
# Setter opp en arbeidsmappe for et kurs: Python-miljø, skript, briefer og heftemal.
# Bruk:  bash <skill>/skript/oppsett.sh <arbeidsmappe>
# Arbeidsmappen skal ligge UTENFOR kursmappen (hjelpefiler hører ikke hjemme blant kursfilene).
# Trygt å kjøre flere ganger: eksisterende filer overskrives ikke.
set -e
W="$1"
[ -z "$W" ] && { echo "Bruk: bash oppsett.sh <arbeidsmappe>"; exit 1; }
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$W"/{index,own/img,sets,teori,out,png,tmp,briefer,format}
if ! command -v uv >/dev/null 2>&1; then
  echo "Mangler 'uv'. Installer med:  curl -LsSf https://astral.sh/uv/install.sh | sh   (eller: brew install uv)"; exit 1
fi
[ -d "$W/.venv" ] || uv venv "$W/.venv" >/dev/null
uv pip install -q --python "$W/.venv/bin/python" pymupdf typst sympy numpy scipy matplotlib
for f in "$SKILL"/skript/*.py; do cp -n "$f" "$W/" 2>/dev/null || true; done
cp -n "$SKILL/skript/kurs.eksempel.json" "$W/" 2>/dev/null || true
cp -n "$SKILL/skript/sjekk.py" "$W/teori/" 2>/dev/null || true
cp -n "$SKILL/skript/sjekk.py" "$W/own/" 2>/dev/null || true
cp -n "$SKILL"/maler/mal.typ "$SKILL"/maler/T00_eksempel.typ "$SKILL"/maler/verify_T00_eksempel.py "$W/teori/" 2>/dev/null || true
cp -n "$SKILL"/maler/EKS_* "$W/own/" 2>/dev/null || true
cp -n "$SKILL"/maler/verify_EKS.py "$W/own/" 2>/dev/null || true
cp -n "$SKILL"/briefer/*.md "$W/briefer/" 2>/dev/null || true
"$W/.venv/bin/python" -c "import pymupdf, typst, sympy, numpy; print('Python-miljø OK')"
command -v pdftotext >/dev/null 2>&1 || echo "Merk: pdftotext mangler (brew install poppler). Ikke nødvendig, tools.py lines gjør samme jobb."
echo "Arbeidsmappe klar: $W"
echo "Neste: kopier kurs.eksempel.json til kurs.json og fyll inn. Kjør skript slik:"
echo "  cd \"$W\" && .venv/bin/python -W ignore tools.py heads \"<pdf relativt til kursmappen>\""
