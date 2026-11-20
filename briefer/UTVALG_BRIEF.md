# Brief: utvalg til temasett og prøveeksamener
{{FELLES}}

Du har `W/catalog.tsv` (kjør `py catalog.py` først), `W/index/*.json`, egenlagde oppgaver i `W/own/*.json`,
`W/format/format.json` (strukturen til de blinde eksamenene) og `W/analyse.md`. Se på en oppgave med
`py tools.py crop "<pdf>" <side> <y0> <y1> <ut.png>`.

## Absolutte regler
1. Bare `pensum = inn`. Aldri `grense`.
2. Aldri noe fra {{forbudte kilder}}. Aldri åpne de blinde filene.
3. Foretrekk oppgaver med LF. Uten LF: bestill egenlaget LF (`own_lf`) eller velg en annen.
4. {{Brukerens valg: ekte oppgaver først / egenlagde der ekte mangler / oppgaver fra faglærers egne eksamener prioriteres}}

## A. Temasett → `W/sets/SettNN.json` (ett per tema, {{min}}–{{maks}} oppgaver)
Deler: A «{{årets emne}}», B «Gamle eksamensoppgaver» (stjerner ↓, så lett → vanskelig), C «Årets øvinger» (maks 3,
bare når de dekker noe eksamenene mangler), D «Egenlagde».
Dekk alle nøkkelbegrepene for temaet i PENSUM.md; mangler det oppgaver for et begrep, bestill en egenlaget.
Maks 2–3 av samme oppgavetype, unntatt ★★★-kjernetyper. Foretrekk nyere eksamener og faglærers egne.

## B. Prøveeksamener → `W/sets/ProveNN.json` ({{antall}} stk)
Format nøyaktig som den ekte eksamenen: {{deler, antall, poeng, nummerering, varighet}}.
Temafordeling per eksamen: {{oppskrift fra format.json/analysen}}. Til sammen skal prøveeksamenene dekke hele pensum.
Hver oppgave brukes høyst én gang på tvers av prøveeksamenene. Maks {{n}} oppgave(r) fra samme kildeeksamen per sett.
Hver oppgave får `"points"`; langsvar får `"lf_note"` med forslag til poengfordeling etter mønster fra sensorveiledningen.

## Spec-format
```json
{"file": "Sett03_Egenverdier", "subdir": "Temasett", "title": "Temasett 3 – Egenverdier", "kicker": "Temasett",
 "intro": "Ren tekst, 2–4 setninger. Unngå tegnene # $ * _ @ <.",
 "sections": [{"name": "Del A – …", "items": [{"ref": "KODE_2025h:3"}, {"ref": "KODE_2019h:5", "note": "merknad under oppgaven"}]},
              {"name": "Del D – Egenlagde", "items": [{"own": "T03_L1"}]}]}
```
Prøveeksamen: `"exam_style": true`, `"subdir": "Prøveeksamener"`, `"file": "Proveeksamen_1"`, items med `"nr"` og `"points"`.
Valgfritt per item: `stars`, `title`, `note`, `lf_note`, `own_lf`, `min`. Tekst i note/lf_note: ikke bruk < og >.

## C. Bestillinger → `W/sets/own_needed.json`
`[{"id": "T01_L1", "topic": "T01", "type": "langsvar", "difficulty": 2, "for": ["Sett01", "Prove02"], "spec": "hva oppgaven skal teste"}]`

## D. Leveranse
Kjør `py validate.py` til 0 feil. Skriv `W/sets/UTVALG.md`: én linje per oppgave (ref, hvorfor valgt), tabell per
prøveeksamen, og pensumbegrep → hvor det dekkes. Rapporter også alt du valgte bort på grunn av reglene.
