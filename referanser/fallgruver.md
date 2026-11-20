# Fallgruver (alt her har skjedd)

## Verktøy
| Problem | Løsning |
|---|---|
| Ingen LaTeX, Typst-binær, qpdf, ghostscript eller Python-pakker | `oppsett.sh` lager et eget miljø med uv. Typst kjøres via Python-pakken. Ikke prøv å installere systemverktøy. |
| zsh: `PY=".venv/bin/python -W ignore"; $PY x.py` → «no such file» | Bruk funksjon: `py() { .venv/bin/python -W ignore "$@"; }` |
| zsh: `echo ====TITTEL` → «not found» | Ikke start et ord med `=`. |
| `timeout` finnes ikke på macOS; `sed -i` krever `''` | Kjør uten; bruk små Python-skript med `assert s.count(gammel) == 1` for endringer. |
| `cat > fil` uten heredoc henger | Skriv filer med skriveverktøyet eller heredoc. |
| Kommandoer piped til `tail -1` skjuler feil | Kjør én om gangen når noe «ikke gjør noe». |
| Sikkerhetssjekk av kommandoer svarer ikke på flere minutter | Bruk skrive-/redigeringsverktøy imens, prøv igjen senere. |

## PDF
| Problem | Løsning |
|---|---|
| Tekstuttrekk gir søppel (egne fonter, Inspera-matte som bilder, håndskrift) | Render siden til PNG og les bildet (`tools.py grid/crop/sider`). |
| Oppgavefila er egentlig løsningen, eller begge er blandet | `lf_status: blandet`; klipp oppgave og løsning hver for seg. |
| Skannede løsninger | `tools.py grid` og les y av rutenettet. |
| Ett utklipp som egen PDF blir 100+ KB (fonter gjentas) | Byggeren limer inn fra ett åpent kildedokument (`show_pdf_page`), og kjører `subset_fonts`. |
| Overskrift alene nederst på siden | Byggeren holder overskrift og første blokk sammen; sjekk likevel visuelt. |
| Tekst utenfor høyre kant | `tools.py overflow <pdf>`. |
| To agenter redigerer samme indeksfil | Hver kontrollagent endrer bare indeksfiler for oppgaver i egne sett. |

## Typst
| Problem | Løsning |
|---|---|
| `a_n(h)` setter (h) i indeksen | `a_n (h)` |
| `angle.l` «unknown symbol modifier» | `chevron.l` / `chevron.r` |
| Høy inline-matte overlapper neste linje | `display(…)`, og `#set enum(spacing: …)` |
| `<` og `>` i merknader (HTML) forsvinner | Skriv «mindre enn», eller bruk ≤ ≥ |
| `# $ * _ @` i intro-tekster | Ren tekst uten disse tegnene |

## Innhold
- **Pensum:** ikke kall noe «ute» ut fra sidetall i boka. Søk i forelesninger og øvinger først.
- **Blinde eksamener lekker lett:** prøveeksamen i år kan være nesten lik fjorårets. Finn det ut FØR forfatterne starter.
- **Konvensjoner spriker** mellom formelark, slides og gamle LF (normalisering, fortegn, indeksering). Sjekk hver kilde;
  skriv en merknad der oppgaven brukes.
- **Feil i slides og fasit finnes.** Kontroller numerisk, skriv riktig versjon med kildehenvisning, endre aldri originalen.
- **Forfatterens kontrollskript beviser lite alene.** Uavhengig kontroll fant falske teoremer, feil avrunding og
  misvisende eksamensråd som skriptene ikke dekket.
- **«Kommer på hver eksamen»** må telles, ikke antas.

## Levering
- E-postconnector: 10 MB per vedlegg i praksis. Test med en realistisk fil før den lange jobben.
- Skyopplasting kan mangle skrivetilgang selv etter ny innlogging. Ha en reserveløsning avtalt.
- Arbeidsmapper i midlertidige områder forsvinner. `finalize.py` lagrer `kilder.zip` i leveringsmappen.
- Aldri tøm en eksisterende leveringsmappe. Aldri publiser eller send uten uttrykkelig ja.
