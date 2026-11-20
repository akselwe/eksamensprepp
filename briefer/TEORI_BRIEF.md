# Brief: teorihefter (Typst)
{{FELLES}}

Mottaker: {{hvem studenten er, målkarakter, hva de kan fra før}}. Heftene er en ENKEL, eksamensrettet
gjennomgang: oppskrifter og akkurat den teorien som trengs for full uttelling på oppgavene som faktisk
kommer. Ikke en lærebok. Alt merkes med stjerner etter eksamensrelevans.

Dine hefter: {{Txx: tittel, uker/kapitler, forelesninger å lese, hvilken eksamensoppgave som viser nivået, kjente konvensjonsfeller}}.

Les: `W/PENSUM.md`, `W/analyse.md` (poeng per tema), malen `W/teori/mal.typ` og eksempelet
`W/teori/T00_eksempel.typ`. Kursmateriale for notasjon og vekting: {{stier}}. Eksamener som viser stilen: {{stier}}.
{{Hvis formelark: `formelark`-PDF-en. Render den til PNG og les bildet.}}

## Struktur for hvert hefte (`W/teori/Txx.typ`)
```
#import "mal.typ": *
#show: hefte.with(kode: "T03", tittel: "…", pensum: "kap./uker", eksamen: "hvor ofte og hvordan temaet har kommet")
= Oversikt                 // 4–8 punkter med stjerner: hva du må kunne, og hvilke oppgavetyper som gir poeng
= <Delemne>
#oppskrift(3, "…")[ nummererte steg, med poeng per steg slik sensorveiledning/LF fordeler dem ]
#teorem("…")[…] / #definisjon("…")[…]     // presise, med ALLE hypoteser
#eksempel("…")[ kort gjennomregnet, eksamensnivå ]
#felle[ typiske poengtap ]     #tips[ hva som gir poeng ]
#paarket[…]                // bare hvis eksamen har formelark: det som STÅR der
#kildefeil[…]              // feil du finner i slides/fasit: hvor, og hva som er riktig
= Typiske feller / kontrollspørsmål
= Må kunne utenat          // #utenat-boks
```
Lengde: 3–6 sider. Mest plass til ★★★. Alt i pensum for temaet skal være med minst kort.

## Krav
- Hvert gjennomregnet eksempel og hvert tall kontrolleres i `W/teori/verify_Txx.py`
  (`from sjekk import check, ferdig`, se `verify_T00_eksempel.py`). Skriptet skal feile hvis du endrer et tall i det.
- Kompiler og kontroller: `py kompiler.py Txx --verifiser`. SE på hver side-PNG (`png/teori/Txx_sNN.png`):
  ingenting flyter over, matematikken ser riktig ut, boksene brytes pent.
- Notasjon som i årets forelesninger. Avviker formelark, slides og gamle LF fra hverandre, si det i en `#felle`.
- Si eksplisitt hva som må vises eller begrunnes for full score.
- Finner du en feil i slides eller offisiell LF: kontroller den med et skript, skriv riktig versjon i heftet med
  `#kildefeil` (kilde + side), og ta den med i rapporten. Endre aldri originalfilene.
- Ikke henvis til konkrete oppgavenummer i temasettene (de lages parallelt). Ingen emojier.
- Typst-feller: skriv `a_n (h)` med mellomrom (ellers havner (h) i indeksen); bruk `chevron.l`, ikke `angle.l`;
  høy inline-matte trenger `display(…)`.
Rapport: filer, sidetall, antall kontroller OK per hefte, kildefeil funnet, usikkerheter.
