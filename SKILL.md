---
name: eksamensprepp
description: Bruk når noen forbereder seg til en eksamen i et fag og vil ha eksamensanalyse (hva går igjen, poeng per tema), øvingssett bygd av gamle eksamensoppgaver, teorihefter, prøveeksamener, sammendrag, egenlaget fasit, drilltrener eller forklaringsvideoer, eller vil ha hjelp i en studieøkt (åpne sett og LF, forklare steg i en løsning, sjekke håndskrevne utregninger, lage flere oppgaver). Også ved "eksamensopplegg", "øvingssett", "temasett", "prøveeksamen", "exam prep", "mock exam", "gamle eksamener".
---

# Eksamensprepp

Bygger og bruker et eksamensopplegg for ett fag: analyse av gamle eksamener, teorihefter, temasett klippet fra
ekte eksamensoppgaver med løsningsforslag, prøveeksamener, og støtte mens studenten regner.

**Kjerneprinsipp:** alt rettes mot det som faktisk gir poeng på årets eksamen, og ingenting kalles riktig før det
er kontrollert av noe annet enn den som laget det.

## Velg del
| Brukeren vil | Les |
|---|---|
| vite hva som går igjen og hva som bør prioriteres | `referanser/1-analyse.md` |
| ha øvingssett: hefter, temasett, prøveeksamener | `referanser/1-analyse.md`, så `referanser/2-bygg.md` |
| regne nå: åpne filer, få forklart steg, få sjekket arbeid, få flere oppgaver | `referanser/3-studieokt.md` |
| ha sammendrag av faget, eller fasit til en eksamen uten LF | `referanser/4-sammendrag-og-fasit.md` |
| ha drilltrener, forklaringsside eller video | `referanser/5-ekstra.md` |
| «hele pakka» | 1 → 2, og tilby 4 og 5 til slutt |

Les `referanser/fallgruver.md` før du starter Del 2, og når et verktøy oppfører seg rart.
Studieøkt (Del 3) trenger ingen oppsett: les referansen og svar.

## Spør først: én runde, før noe bygges
Still disse samlet (AskUserQuestion der det finnes). Hopp over det brukeren alt har sagt. Anbefal et valg, og følg
svaret også når det går mot anbefalingen.
1. **Kursmappe og kilder:** hvor ligger gamle eksamener, LF, forelesninger, øvinger, formelark, pensumliste?
   Hvem lager eksamen i år, og hvilke gamle eksamener er deres?
2. **Blinde eksamener:** hvilke (typisk de 1–2 nyeste) skal holdes helt utenfor, så de kan tas usett til slutt?
3. **Omfang:** hefter, temasett, prøveeksamener (hvor mange?), eller bare noe av det? Finnes noe fra før som skal gjenbrukes?
4. **Oppgavekilder:** bare ekte eksamensoppgaver, eller egenlagde der ekte mangler? Oppgaver fra relaterte eller eldre emner?
5. **Språk** i heftene og oversikten.
6. **Levering:** hvilken mappe? Skal noe deles (e-post, GitHub privat/offentlig) etterpå?
7. **Mål og nivå:** målkarakter, hva som er vanskelig, dager igjen (styrer planen i oversikten).

**Mangler kursmappen, eller er den tynn** (få eksamener, ingen LF): be brukeren lage én mappe for faget og laste ned
alt fra emnesiden, med undermapper for eksamen, forelesninger og øvinger. Tips om Claude in Chrome
(claude.ai/chrome): brukeren logger inn på Blackboard selv, og ber Claude i nettleseren laste ned alle PDF-er og liste
hva den fant. Har du selv Chrome-verktøyene (`mcp__claude-in-chrome__*`), kan du tilby å gjøre det, men aldri logg
inn for brukeren. Nevn også at emnets offentlige side ofte har eldre eksamener. Bygg ikke før gamle eksamener med LF finnes.

Vis så en kort plan med akseptkriterier og vent på ja før den lange jobben. Den bruker mange agenter (omtrent
15–30) og tar 1–2 timer: si det.

## Regler som gjelder hele veien
- **Pensum er strengt.** En oppgave brukes bare når alle deloppgaver er innenfor pensum. Tvil = `grense` = ikke med.
  Utelatte oppgaver listes med grunn i oversikten.
- **Forelesning og øving avgjør pensum.** Søk der før noe kalles «ute»; sidetall i boka alene avgjør ingenting.
- **Blinde eksamener leses av én agent som bare skriver struktur.** Hovedagenten åpner dem aldri. `kurs.json → blinde`
  får skriptene til å nekte. Sjekk tidlig om andre kilder er nesten-kopier, og hold dem også utenfor.
- **Ekte oppgaver klippes som vektor fra original-PDF-en,** merket med kilde, med offisielt LF klippet uendret.
- **Egenlagde oppgaver ligger på eksamensnivå,** ikke vanskeligere, med forelesningenes notasjon, og merkes «Egenlaget».
- **Alle tall kontrollregnes med skript** (hefter, egne oppgaver, fasit). Deretter uavhengig kontroll av en agent som
  ikke skrev det, og visuell kontroll av hver ferdige side.
- **Feil i slides eller fasit:** kontroller, skriv riktig versjon med kildehenvisning, rapporter til brukeren.
  Originalfiler endres aldri.
- **Hjelpefiler holdes utenfor kursmappen.** Arbeidsmappen er et eget sted; bare ferdige PDF-er og `kilder.zip`
  havner i leveringsmappen.
- **Spør før noe slettes, overskrives, sendes eller publiseres.** `finalize.py` stopper hvis leveringsmappen finnes.
- **Nøkler og innlogging** hentes bare fra dette prosjektets egne filer, aldri fra andre prosjekter.
- **Rapporter ærlig:** hva som er kontrollert og hvordan, hva som ikke er det, og hva som ble utelatt.

## Arbeidsmappe og skript (Del 2 og 4)
```
bash <denne skillens mappe>/skript/oppsett.sh "<arbeidsmappe utenfor kursmappen>"
cd "<arbeidsmappe>" && cp kurs.eksempel.json kurs.json     # fyll inn
py() { .venv/bin/python -W ignore "$@"; }
```
| Skript | Gjør |
|---|---|
| `tools.py heads/lines/grid/crop/overlay/check/sider/overflow` | finn og kontroller utklipp; render sider til PNG |
| `catalog.py` | samler indeksen til `catalog.tsv` |
| `validate.py` | regelsjekk av sett og prøveeksamener mot `kurs.json` |
| `build.py sets/<spec>.json` | bygger oppgave-PDF og LF-PDF |
| `kompiler.py Txx --verifiser` | kompilerer hefte, kjører kontrollskript, rendrer sider |
| `render_own.py <id>` | rendrer egenlaget oppgave og LF til PNG |
| `gen_oversikt.py` | lager oversikten (tall regnes ut) |
| `finalize.py [--zip MB] [--oppdater]` | kopierer til levering, lagrer `kilder.zip` |

Mangler `uv`: spør brukeren, og installer med kommandoen `oppsett.sh` skriver ut.
Agentinstrukser ligger i `briefer/` (kopieres til arbeidsmappen). Fyll ut `{{…}}`-feltene; `00_FELLES.md` limes
inn øverst i hver. Heftemal og eksempler ligger i `maler/`.

## Agenter
- Du er navet: du skriver briefene, agentene deler bare filer i arbeidsmappen og snakker ikke med hverandre.
- Hver brief har: hva agenten skal lage, hvilke filer den får skrive i, forbudte filer, og et rapportformat med linjetak.
- Sterkeste modell til skriving, utvalg og faglig kontroll; rimeligere modell til indeksering og visuell kontroll.
- Start kontrollagenter så snart en bunke er ferdig, ikke når alt er ferdig.
- Påstander fra agenter som endrer innhold, sjekker du selv mot kilden før du handler på dem.

## Ferdig betyr
- `validate.py`: 0 feil. `kompiler.py --alle --verifiser`: alle OK. Kontrollskript for egne oppgaver: alle OK.
- Hver side i hver PDF er sett på av en agent som ikke bygde den.
- Kontrollfunn er rettet eller listet som åpne.
- Leveringsmappen er sjekket (antall filer, noen PDF-er åpnet), og `kilder.zip` ligger der.
- Brukeren har fått: hva som er laget, feil funnet i kursmaterialet, hva som er utelatt, og hva som ikke er kontrollert.
