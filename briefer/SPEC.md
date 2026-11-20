# Brief: indeksering av gamle eksamener
{{FELLES}}

Mål: temasett og prøveeksamener bygges av EKSAKTE vektorutklipp av gamle eksamensoppgaver og de originale
løsningsforslagene (LF). Din jobb: for hver kilde du får tildelt, lag én indeksfil som beskriver hver
oppgave: tema, om den er innenfor årets pensum, relevans, og NØYAKTIGE utklippskoordinater for oppgaven
og for LF-delen som hører til.

Dine kilder: {{LISTE: exam_id → oppgave-PDF, LF-PDF}}.

Verktøy:
```
py tools.py heads "<pdf>"                       # oppgaveoverskrifter med y-koordinater
py tools.py lines "<pdf>" [side]                # alle tekstlinjer med koordinater
py tools.py grid "<pdf>" <side> <ut.png>        # skannede sider / matte som bilder: rutenett for å lese av y
py tools.py crop "<pdf>" <side> <y0> <y1> <ut.png>
py tools.py overlay index/<exam_id>.json png/<dittnavn>   # rammer for alle utklipp -> PNG (SE på dem med Read)
py tools.py check index/<exam_id>.json          # skjemavalidering
```
Tekstuttrekk lyver ofte (egne fonter, matte som bilder, håndskrift). Stol på bildene, ikke teksten.

## Indeksformat: `W/index/<exam_id>.json`
```json
{
  "exam_id": "KODE_2025h",            // KODE_<år><h|v|k|prove>; øving: "Oving07"
  "course": "KODE",
  "label": "KODE desember 2025",      // kort; vises som kilde på hver oppgave
  "oppg_pdf": "Eksamen/…/x.pdf",      // relativt til kursmappen
  "lf_pdf": "Eksamen/…/x_lf.pdf",     // null hvis mangler; samme fil som oppg_pdf hvis blandet
  "lf_status": "ok",                  // ok | skannet | mangler | blandet
  "language": "bokmål",
  "tasks": [{
    "task": "5",                      // nummer slik det står i eksamen ("4a-b" hvis bare noen deler klippes)
    "title": "Taylorpolynom grad 2 og feilestimat",
    "topic": "T11",                   // kode fra temalisten
    "skills": ["Taylors teorem", "restledd"],
    "pensum": "inn",                  // inn | ut | grense
    "reason": "én setning; særlig viktig for ut/grense",
    "stars": 3, "difficulty": 2,      // 1–3 hver; nivå målt mot årets eksamen
    "type": "langsvar",               // langsvar | flervalg | {{andre typer kurset har}}
    "points": 10,                     // slik det står i kilden, null hvis ikke oppgitt
    "est_minutes": 15,
    "oppg_clips": [{"page": 0, "y0": 482.0, "y1": 645.0}],   // side 0-indeksert, PDF-punkter
    "lf_clips":   [{"page": 1, "y0": 320.0, "y1": 560.0}],
    "notes": ""
  }]
}
```
## Utklippsregler
- y0 ca. 4 pt over overskriften, y1 ca. 4 pt før neste oppgave. Ta med figurer og tabeller som hører til.
- Aldri sidetopptekst/-bunntekst («Side 1 av 2», «Maks poeng»). Oppgave over sideskift: flere clips i rekkefølge.
- Full sidebredde er standard; oppgi x0/x1 bare når det trengs.
- Blandet fil (oppgave og løsning i samme PDF): oppg_clips skal ALDRI inneholde løsningstekst.
- Flervalg: spørsmål + alle alternativer + figur.
- Lag oppføring for ALLE oppgaver i kilden, også `ut` (de trenger ikke clips).
- VERIFISER: kjør `overlay` og SE på hvert bilde. Rammene skal dekke hele oppgaven og ikke noe mer. Kjør `check` til den sier OK.

## Temaliste
{{TABELL: kode | tema med nøkkelbegreper}}

## Pensum: streng regel
- `inn`: hele oppgaven, alle deloppgaver, er innenfor PENSUM.md.
- `ut`: handler om noe utenfor.
- `grense`: du er i tvil. Er du i tvil, er svaret `grense`. Bare `inn` blir brukt.
- Én deloppgave utenfor pensum: kan de andre delene klippes ut alene og stå på egne ben, lag én oppføring
  med task "4a-b" og skriv i notes hva som er utelatt. Ellers er hele oppgaven `ut`.
- Før du setter `ut` på grunn av et sidetall i boka: søk i forelesninger og øvinger. Er det gjennomgått, er det `inn`.
Eksplisitt ute: {{LISTE}}. Eksplisitt inne: {{LISTE}}.

## Stjerner
3 = oppgavetypen har gått igjen på eksamenene til årets faglærer. 2 = sannsynlig/nyttig. 1 = sjeldnere eller nytt.
{{Konkrete eksempler per nivå fra eksamensanalysen}}

Rapport: antall oppgaver per kilde (inn/ut/grense), problemer (skannet LF, manglende LF, rar layout), tvilstilfeller.
