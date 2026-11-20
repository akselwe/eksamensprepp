# Brief: egenlagde oppgaver
{{FELLES}}

Egenlagde oppgaver brukes bare der gode eksamensoppgaver mangler. Dine bestillinger: {{id → tema, type, nivå, hva oppgaven skal teste}}
(eller: les `W/sets/own_needed.json` og ta id-ene {{…}}).

Stil og nivå: som årets eksamen/prøveeksamen ({{stier}}; render sider og SE på dem). Ikke vanskeligere,
selv om øvingene er det. Samme notasjon som forelesningene. Nye tall og funksjoner: ikke kopier eksisterende oppgaver.
Flervalg: {{antall}} alternativer, nøyaktig ett riktig, distraktorer = typiske feil (fortegn, glemt hypotese, feil metode).

## Filformat (én oppgave = tre filer i `W/own/`), se `EKS_L1.*` og `EKS_F1.*`
- `<id>.typ`: bare oppgaveteksten (ingen #set page). Bredde ca. 505 pt, 11 pt.
- `<id>_lf.typ`: løsning i samme stil som offisielle LF, med begrunnelsene som kreves for full score,
  poengfordeling («Poengfordeling: 4 + 3 + 3 = 10») og typiske feil. Flervalg: «Riktig svar: *(C)*» + hvorfor
  de vanligste gale alternativene er gale.
- `<id>.json`: `{"title", "topic", "type", "stars", "difficulty", "est_minutes", "kilde": "Egenlaget", "skills": [], "verified": true}`.
  Sett `verified: true` FØRST når kontrollskriptet går gjennom.
- Figurer: matplotlib → SVG i `W/own/img/<id>.svg`, inkluder med absolutt sti i `#image(...)`.

## Kontroll (obligatorisk)
- `W/own/verify_<prefiks>.py` (én fil per agent, se `verify_EKS.py`): regn ut alle svar og mellomregninger.
  Flervalg: avgjør ALLE alternativene, krev nøyaktig ett riktig og at bokstaven stemmer med LF-fila.
- Mutasjonstest: endre ett tall i en oppgave, se at skriptet feiler, endre tilbake.
- `py render_own.py <id> …` og SE på hver PNG (oppgave og LF).
Rapport: id-er, utskriften fra kontrollskriptet (kort), og hva som IKKE er maskinkontrollert (fritekstforklaringer).
