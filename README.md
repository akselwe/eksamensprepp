# eksamensprepp

En skill for [Claude Code](https://claude.com/claude-code) som lager et eksamensopplegg for ett fag:

- **Eksamensanalyse:** hva som går igjen på gamle eksamener, poeng per tema, og hva du bør prioritere.
- **Øvingssett:** teorihefter med stjerner etter eksamensrelevans, temasett klippet rett fra gamle
  eksamensoppgaver med løsningsforslag, og prøveeksamener i samme format som den ekte.
- **Studieøkt:** åpner sett og løsningsforslag, forklarer steg, sjekker håndskrevne utregninger og lager flere oppgaver.
- **Ekstra:** sammendrag, egenlaget fasit til eksamener uten løsningsforslag, drilltrener og forklaringsvideoer.

Du trenger ikke kunne kode. Følg oppskriften under.

## Oppskrift for deg som aldri har brukt terminalen

Oppskriften er skrevet for Mac. Du trenger et Claude-abonnement (Pro eller Max).

### 1. Åpne Terminal
Trykk `⌘ + mellomrom`, skriv `Terminal` og trykk Enter. Du får et vindu der du kan lime inn kommandoer.
Lim inn én linje om gangen, og trykk Enter etter hver.

### 2. Installer Claude Code (én gang)
```
curl -fsSL https://claude.ai/install.sh | bash
```
Lukk Terminal og åpne det på nytt når den er ferdig.

### 3. Installer uv (én gang)
Dette er verktøyet skillen bruker for å lage PDF-ene.
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Lukk Terminal og åpne det på nytt.

### 4. Last ned skillen (én gang)
1. Øverst på denne siden på GitHub: trykk den grønne knappen **Code**, og velg **Download ZIP**.
2. Fila havner i Nedlastinger. Lim så inn disse to linjene i Terminal:
```
mkdir -p ~/.claude/skills && unzip -o ~/Downloads/eksamensprepp-main.zip -d ~/.claude/skills
mv ~/.claude/skills/eksamensprepp-main ~/.claude/skills/eksamensprepp
```
Får du «No such file», har zip-fila et annet navn: se i Nedlastinger hva den heter, og bytt ut navnet i kommandoen.

### 5. Samle alle fagets filer i én mappe
Lag en mappe for faget (f.eks. `Skole/Matte 1`) og last ned **alt** som finnes i faget:
- gamle eksamener og løsningsforslag (viktigst, så langt tilbake som mulig)
- forelesningsnotater eller lysbilder
- øvinger og løsningsforslag til dem
- formelark, pensumliste og eventuelle prøveeksamener

Bruk gjerne undermapper (`Eksamen/`, `Forelesninger/`, `Øvinger/`). Jo mer du legger inn, jo bedre treffer opplegget.

**Tips: la Claude laste ned for deg.** Det er mye klikking å hente alt fra Blackboard/emnesiden manuelt.
Installer [Claude in Chrome](https://claude.ai/chrome) (utvidelse til Chrome), logg inn på Blackboard selv, og skriv
til Claude i Chrome-panelet:
```
Gå gjennom emnesiden til <fagkode> og last ned alle PDF-er (eksamener, LF, forelesninger, øvinger).
Lag en liste over alt du fant, så jeg kan se om noe mangler.
```
Flytt så filene fra Nedlastinger inn i fagmappen. Emnets offentlige nettside (f.eks. wiki.math.ntnu.no) har ofte
eldre eksamener som ikke ligger på Blackboard.

### 6. Start Claude i mappen
Skriv `cd ` (med mellomrom etter) i Terminal, dra fagmappen fra Finder inn i Terminal-vinduet, og trykk Enter. Skriv så:
```
claude
```
Første gang blir du bedt om å logge inn. Følg det som står på skjermen.

### 7. Be om det du vil ha
Skriv for eksempel:
```
/eksamensprepp lag eksamensopplegg for dette faget. Eksamen er 12. desember.
```
Claude stiller deg først noen spørsmål (hvilke eksamener du vil spare til slutt, hvor mange prøveeksamener, språk).
Svar på dem, godkjenn planen, og la den jobbe.

Andre ting du kan skrive:
```
/eksamensprepp hva går igjen på eksamen i dette faget?
/eksamensprepp åpne temasett 3
/eksamensprepp sjekk denne løsningen (lim inn bilde)
/eksamensprepp lag tre oppgaver til som ligner på oppgave 4
```

### Greit å vite
- **Full bygging tar 1–2 timer** og bruker mye av kvoten din, fordi mange agenter jobber samtidig. Analyse og studieøkt går fort.
- **Claude spør om lov** før den kjører kommandoer. Det er normalt. Den spør alltid før noe slettes, sendes eller publiseres.
- **Resultatet havner i en mappe du velger,** vanligvis `Øvingssett` i fagmappen: `0_Oversikt.pdf`, `1_Teori`, `2_Temasett`, `3_Prøveeksamener`.
- **Den kan ta feil.** Tall er kontrollregnet og alt er lest av en uavhengig agent, men les oversikten: der står det hva som er kontrollert, og hva som ikke er det.
- **Oppdatere skillen:** slett mappen `~/.claude/skills/eksamensprepp` og gjør steg 4 på nytt.

## For deg som kan litt mer
```
git clone https://github.com/akselwe/eksamensprepp ~/.claude/skills/eksamensprepp
```
- Testet på macOS. På Windows: bruk WSL.
- Video krever Node og ffmpeg (`video/`), og `npm install` første gang.
- Innhold: `SKILL.md` (hovedinstruks), `referanser/` (de fem arbeidsmåtene og kjente fallgruver), `briefer/` (instrukser til
  underagenter), `skript/` (PDF-klipping, bygging, regelsjekk), `maler/` (heftemal og eksempler), `video/` (Remotion-skjelett).

## Opphav
Laget fra tre faktiske eksamensopplegg høsten 2026 (to matematikkfag og ett datamaskinfag). Reglene i skillen
kommer fra det som gikk galt eller kostet tid der.
