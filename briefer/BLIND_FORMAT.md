# Brief: struktur for de blinde eksamenene (bare én agent får denne)
{{FELLES uten forbudslisten}}

Studenten skal ta disse eksamenene usett til slutt: {{FILER}}. Du er den eneste som åpner dem
(sett `EP_BLIND=1` foran kommandoene). Du skal beskrive FORMEN, aldri innholdet.

Skriv `W/format/format.json`:
```json
{"exams": [{"id": "…", "tasks": [
   {"nr": "2.3", "topic": "T07", "kind": "langsvar", "points": 10,
    "skill": "generisk ferdighet, f.eks. 'implisitt derivasjon og tangent'", "difficulty": 2, "minutes": 20}]}],
 "observasjoner": ["hvor mange oppgaver per tema", "typisk rekkefølge", "andel teori/regning"]}
```
FORBUDT i fila og i rapporten: funksjoner, tall, matriser, svaralternativer, ordlyd, figurer, navn på kontekster.
Test: kunne noen gjenskape en oppgave fra det du skrev? Da er det for mye.

Sjekk også, og rapporter tydelig: ligner noen av de blinde oppgavene sterkt på oppgaver i andre kilder
(tidligere prøveeksamener, øvinger)? Oppgi da hvilken KILDE som må holdes utenfor (exam_id / filnavn),
uten å si hva oppgaven er. Dette må hovedagenten vite før forfatterne starter.
