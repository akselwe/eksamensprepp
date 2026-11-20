# Brief: visuell kontroll av ferdige sett
{{FELLES}}

Dine sett: {{…}}. PDF-ene ligger i `W/out/Temasett/` og `W/out/Prøveeksamener/`. De bygges fra `W/sets/<navn>.json`
med koordinater fra `W/index/<exam_id>.json`. Byggeren strammer inn til innholdet i båndet [y0, y1].

For hvert sett:
1. `py tools.py sider out/<…>.pdf png/verify_<dittnavn>` for begge PDF-ene, og SE på alle sidene (Read). Zoom med
   høyere dpi eller `crop` der noe er tvilsomt. Kjør også `py tools.py overflow out/<…>.pdf`.
2. Hver oppgave: hele oppgaven er med (første linje, alle deloppgaver, alle alternativer, figurer, matriser);
   ingenting fremmed (nabooppgave, topptekst, og ALDRI løsningstekst i oppgave-PDF-en); teksten er lesbar.
3. Hver løsning: hører til RIKTIG oppgave, er komplett (siste linje/svar med), og har ikke med en annen løsning.
4. Rett selv: feil koordinater → finn riktige med `lines`/`crop`/`grid`, rediger BARE indeksfilene for oppgaver i
   dine sett, `py tools.py check …`, `py build.py sets/<navn>.json`, se på nytt.
   Kan en oppgave ikke reddes, skriv det i rapporten. Ikke bytt oppgave selv.
5. Forsiden: tabellen stemmer, nummereringen henger sammen.
Rapport per sett: OK, eller hva som ble funnet og rettet (ref + hva), og hva som gjenstår. List endrede indeksfiler.
