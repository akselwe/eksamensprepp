# Del 5: Ekstra – drilltrener, forklaringssider og videoer

Lag disse bare når brukeren har bedt om dem. De tar tid, og de er verdt det for stoff som må automatiseres
(drill) eller som er vanskelig å forstå uten å se det bevege seg (video).

## Drilltrener (interaktiv side)
For oppgavetyper som kommer hver gang og kan genereres tilfeldig (koding/dekoding, tabellutfylling, bitoppdeling,
standardregning).
1. Les konvensjonene fra offisielle LF: poengregler (f.eks. +0,5 / −0,25), tabeller, avrunding. Bruk eksamens tabell,
   ikke bokas, når de avviker.
2. Én selvstendig HTML-fil: generator per modus, sjekker, poeng. `localStorage` i try/catch.
3. Kontroller før publisering:
   - syntakssjekk av skriptet;
   - kjør generator og sjekker mot en UAVHENGIG referanse (eget Python-skript) på flere tilfeller, inkludert et kjent
     eksamenssvar;
   - skjermbilde av hver modus (hodeløs nettleser) og SE på dem.
4. Publiser som privat side. Si hva som er kontrollert.

## Forklaringsside (én idé, interaktiv)
- Én HTML-fil med figur, glidebryter og eksamenssvar-boks.
- MathJax: `https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg-full.js`.
- SVG: farger via CSS-klasser. `var(--x)` i SVG-attributter virker ikke.
- **Se på siden før du publiserer** (skjermbilde). Kan du ikke det, si at den er usett.
- Kommer det en vag klage («dårlig»), still ett konkret spørsmål om hva som er galt før du gjetter.

## Forklaringsvideoer (Remotion + tale)
Skjelettet ligger i `video/`. Krever Node, ffmpeg, og første gang `npm install` (flere hundre MB).
1. `src/script.ts`: per video 6–8 replikker `{id, text}`. Én replikk = ett lydklipp = ett visuelt steg. 1–2 setninger,
   tall skrevet med bokstaver, avslutt med et eksamenstips.
2. `npx tsx scripts/voice.mts`: lager lyd per replikk og skriver `src/durations.json`. Bruker ElevenLabs hvis
   `ELEVENLABS_API_KEY` og `ELEVENLABS_VOICE_ID` står i prosjektets EGEN `.env`, ellers systemstemmen (macOS `say`).
   Hent aldri nøkler fra andre prosjekter. `FORCE=1` lager alle klipp på nytt.
3. Én React-komponent per video; animasjonene styres av hvilken replikk som spilles (`useLine()` i `common.tsx`).
4. Kontrollsløyfe:
   ```
   npx tsc --noEmit -p .
   npx remotion still src/index.ts <Komp> out/stills/x.png --frame=<n>      # én om gangen, og SE på bildet
   npx remotion render src/index.ts <Komp> out/<navn>.mp4
   ffprobe -v error -show_entries format=duration:stream=codec_type -of csv=p=0 out/<navn>.mp4   # både video og lyd?
   ffmpeg -i out/<navn>.mp4 -vf "fps=12/<varighet>,scale=480:-1,tile=4x3" -frames:v 1 out/ark.png  # 12 bilder over hele videoen
   ```
5. Du kan ikke høre lyden. Si det, og be brukeren høre på én video (tempo, uttale) før du lager resten.
Lengden styres av talen: 6–8 replikker gir 1–1,5 minutt.
