# Del 2: Bygge Øvingssett

Resultat i leveringsmappen: `0_Oversikt.pdf`, `1_Teori/Txx_<tema>.pdf`, `2_Temasett/SettNN_<tema>_oppgaver.pdf` +
`_losningsforslag.pdf`, `3_Prøveeksamener/Proveeksamen_N_oppgaver.pdf` + `_losningsforslag.pdf`, og `kilder.zip`.

Forutsetter Del 1 (`W/PENSUM.md` og `W/analyse.md`) og at brukeren har svart på spørsmålene i SKILL.md.

## Fase 0: Oppsett (5 min)
```
bash <skill>/skript/oppsett.sh "<arbeidsmappe>"      # utenfor kursmappen
cd "<arbeidsmappe>" && cp kurs.eksempel.json kurs.json  # fyll inn: rot, levering, temaer, blinde, proveeksamen …
py() { .venv/bin/python -W ignore "$@"; }
py kompiler.py T00_eksempel --verifiser && py own/verify_EKS.py   # røyktest
```
- `temaer` i kurs.json: 8–14 koder (T01 …) etter eksamenstema, ikke etter uke, med mindre brukeren ba om uker.
- `blinde`: filmønstre for eksamenene som skal holdes usett. Skriptene nekter å åpne dem.
- Skal noe sendes eller deles til slutt: test leveringskanalen NÅ med en fil på realistisk størrelse.
- Fyll ut `briefer/00_FELLES.md` én gang og lim den inn øverst i hver brief du sender ut.

## Fase 1: Blinde eksamener og indeks (parallelt)
- **Én agent** får `BLIND_FORMAT.md` og skriver `format/format.json` (bare struktur). Du selv åpner aldri de blinde
  filene. Melder agenten om nesten-kopier i andre kilder: legg dem i `forbudte_ref` og `blinde`, og gi beskjed til
  agenter som allerede er i gang.
- **Indeksagenter** får `SPEC.md`, én bunke kilder hver (ca. 8–12 eksamener per agent). Rimeligere modell holder.
  Resultat: `index/<exam_id>.json`. Kjør `py catalog.py` når de er ferdige.

## Fase 2: Hefter og egenlagde oppgaver (parallelt med fase 1)
- **Hefteforfattere** får `TEORI_BRIEF.md`, 3–4 hefter hver. Sterkeste modell.
- **Oppgaveforfattere** får `EGNE_BRIEF.md` for oppgavetyper som opplagt mangler i gamle eksamener
  (f.eks. flervalg når bare årets emne har det).

## Fase 3: Utvalg
- **Én agent** får `UTVALG_BRIEF.md` og lager `sets/Sett*.json`, `sets/Prove*.json`, `own_needed.json`, `UTVALG.md`.
- Nye bestillinger i `own_needed.json` går til oppgaveforfattere (fase 2-briefen).
- `py validate.py` skal gi 0 feil. Bygg: `py build.py sets/*.json`.

## Fase 4: Uavhengig kontroll (ingen agent kontrollerer eget arbeid)
| Kontroll | Brief | Gjør |
|---|---|---|
| Hefter | `REVIEW_TEORI.md`, én agent per 3–4 hefter | finner feil, skriver review-fil |
| Utklipp | `VERIFY_CLIPS.md`, én agent per 4–5 sett | ser på hver side, retter koordinater |
| Egne oppgaver + prøveeksamener + dekning | `REVIEW_SETT.md` | score, bytter, hull |
Send funnene tilbake til forfatteragentene (SendMessage) med ferdig erstatningstekst: «rett disse, hold sidetallet,
kjør verify på nytt, se på sidene, rapporter kort». Du utfører selv foreslåtte bytter i settene, kjører
`validate.py`, bygger på nytt og lar en agent se på de endrede settene én gang til.
Påstander fra agenter som endrer innhold (f.eks. «fasiten bruker en annen konvensjon») sjekker du selv mot kilden.

## Fase 5: Samle og levere
```
py kompiler.py --alle --verifiser     # stopper hvis et hefte eller kontrollskript feiler
py validate.py && py build.py sets/*.json
py gen_oversikt.py                    # tall regnes ut; tekst og plan kommer fra kurs.json
py finalize.py                        # kopierer til "levering" og lagrer kilder.zip; sletter aldri noe
```
- Finnes leveringsmappen fra før, stopper `finalize.py`. Spør brukeren før `--oppdater`.
- Kontroller kopien: antall filer, og åpne to-tre PDF-er fra leveringsmappen.
- Sluttmelding til brukeren: hva som er laget (antall), hva som er kontrollert og hvordan, feil funnet i
  kursmaterialet (kilde + side), hva som er utelatt og hvorfor, og hva som IKKE er kontrollert.

## Dokumentkonvensjoner
- Hver oppgave har kildelinje: «Oppgave 7 ★★★ · KODE desember 2019, oppg. 5 · middels · ~15 min». Egenlagde: «Egenlaget».
- Offisielle LF klippes uendret. Rettelser står som egen merknad («Merk: …»), originalen endres aldri.
- Prøveeksamener har samme deler, antall, poeng og varighet som den ekte, og poengfordeling i løsningene.
- Utklipp beholder originalspråket. Alt annet følger språket brukeren valgte.

## Variant: kurset har allerede temasett
Lag bare det som mangler. Trenger du oppgaver fra ferdige sett til prøveeksamener, indekser sett-PDF-ene som kilder
(exam_id per sett) i stedet for å indeksere eksamenene på nytt.

## Deling (bare hvis brukeren har bedt om det)
- E-post: connectorer har ofte lavere vedleggsgrense enn tjenesten (10 MB sett i praksis). `py finalize.py --zip 9.6`.
- GitHub: spør om privat/offentlig. Før push: søk i PDF-tekst og metadata etter navn, e-post og lokale stier; ikke
  last opp eksamener som ligger bak innlogging; commit med noreply-adresse.
