# Felles regler for alle agenter (limes inn øverst i hver brief av hovedagenten)

Kurs: {{KODE}} {{NAVN}}. Eksamen {{DATO}}, {{FORMAT}} (varighet, hjelpemidler, formelark ja/nei, oppgavetyper og poeng).
Arbeidsmappe (kalt `W/`): `{{W}}`. Kursmappe (bare lesing): `{{ROT}}`.
Kjør Python slik (zsh deler ikke opp variabler, så bruk funksjonen):
```
cd "{{W}}" && py() { .venv/bin/python -W ignore "$@"; }
py tools.py heads "<pdf relativt til kursmappen>"
```
Les `W/PENSUM.md` først. Språk i alt du skriver: {{SPRAK}}.

FORBUDT å åpne eller lese (holdes blinde for studenten): {{BLINDE}}.
Skriptene nekter å åpne dem. Ikke omgå det med andre verktøy (pdftotext, Read, cat).

Skriv bare i `W/` og bare i filene oppgaven din gjelder. Ikke installer noe. Ikke slett noe.
Trenger du noe du ikke har lov til, skriv det i rapporten i stedet for å prøve en omvei.

Sluttrapport: maks {{N}} linjer, på {{SPRAK}}: filer, antall, hva som er kontrollert og hvordan,
tvilstilfeller, og hva du IKKE fikk gjort. Ikke lim inn filinnhold.
