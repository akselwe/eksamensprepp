// Felles mal for teorihefter. Importer med: #import "mal.typ": *
// Kurskode, kursnavn og språk leses fra kurs.json i arbeidsmappen (kompiler med kompiler.py, som setter root).
#let kurs = json("/kurs.json")
#let nb = kurs.at("sprak", default: "nb") == "nb"
#let tx(a, b) = if nb { a } else { b }

#let blaa = rgb("#1f4e79")
#let lysblaa = rgb("#e8f0f8")
#let graa = rgb("#f2f2f2")
#let groenn = rgb("#e9f5ec")
#let oransje = rgb("#fff3e0")
#let lilla = rgb("#f1ecf8")
#let gul = rgb("#fffde7")
#let tyrkis = rgb("#e6f4f4")

#let stjerner(n) = {
  let s = ""
  for i in range(n) { s += "★" }
  for i in range(3 - n) { s += "☆" }
  text(font: "DejaVu Sans Mono", fill: rgb("#c58b00"), size: 0.95em, s)
}

// #show: hefte.with(kode: "T03", tittel: "...", pensum: "kap./uker", eksamen: "hvor ofte og hvordan temaet kommer")
#let hefte(kode: "T00", tittel: "", pensum: "", eksamen: "", body) = {
  set document(title: kode + " " + tittel, author: kurs.kode + " eksamensprepp")
  set page(paper: "a4", margin: (x: 2cm, top: 2cm, bottom: 2cm),
    header: context {
      if counter(page).get().first() > 1 [
        #set text(size: 8pt, fill: gray)
        #kurs.kode · #kode #tittel #h(1fr) #tx("Teorihefte", "Theory booklet")
      ]
    },
    footer: context [
      #set text(size: 8pt, fill: gray)
      #h(1fr) #counter(page).display("1 / 1", both: true) #h(1fr)
    ])
  set text(lang: kurs.at("sprak", default: "nb"), font: "New Computer Modern", size: 10.5pt)
  set par(justify: true, leading: 0.6em)
  set heading(numbering: "1.1")
  show heading.where(level: 1): it => {
    v(0.8em)
    block(text(fill: blaa, size: 13pt, it))
    v(0.2em)
  }
  show heading.where(level: 2): it => block(text(fill: blaa, size: 11pt, it))
  set enum(indent: 0.5em, spacing: 0.9em)
  set list(indent: 0.5em)
  block(width: 100%, fill: blaa, inset: 12pt, radius: 4pt)[
    #set text(fill: white)
    #text(size: 9pt)[#kurs.kode #kurs.navn · #tx("Teorihefte", "Theory booklet") #kode]
    #v(-4pt)
    #text(size: 18pt, weight: "bold", tittel)
  ]
  v(4pt)
  grid(columns: (auto, 1fr), gutter: 6pt,
    [*#tx("Pensum", "Syllabus"):*], pensum,
    [*#tx("På eksamen", "On the exam"):*], eksamen,
    [*#tx("Stjerner", "Stars"):*], [#stjerner(3) #tx("går igjen på eksamen", "comes up on (almost) every exam") · #stjerner(2) #tx("sannsynlig/nyttig", "likely/useful") · #stjerner(1) #tx("sjeldnere, men pensum", "rarer, but in the syllabus")],
  )
  line(length: 100%, stroke: 0.5pt + gray)
  body
}

#let boks(farge, kant, etikett, tittel, body) = block(
  width: 100%, fill: farge, inset: 9pt, radius: 3pt, stroke: (left: 2.5pt + kant),
  breakable: true)[
  #if etikett != none or tittel != none [
    #text(weight: "bold", fill: kant)[#etikett]#if tittel != none [ #text(weight: "bold")[#tittel]] \
  ]
  #body
]

// Oppskrift med stjerner: #oppskrift(3, "Diagonalisering")[ + steg ... ]  (skriv hva som gir poeng i hvert steg)
#let oppskrift(n, tittel, body) = boks(lysblaa, blaa, [#tx("Oppskrift", "Recipe") #stjerner(n)], tittel, body)
// Teorem / definisjon med ALLE hypoteser
#let teorem(tittel, body) = boks(graa, rgb("#555555"), tx("Teorem:", "Theorem:"), tittel, body)
#let definisjon(tittel, body) = boks(graa, rgb("#555555"), tx("Definisjon:", "Definition:"), tittel, body)
// Kort gjennomregnet eksempel på eksamensnivå (kontrollregnet i verify_Txx.py)
#let eksempel(tittel, body) = boks(groenn, rgb("#2e7d32"), tx("Eksempel:", "Example:"), tittel, body)
// Typiske poengtap
#let felle(body) = boks(oransje, rgb("#e65100"), tx("Vanlig feil:", "Common mistake:"), none, body)
// Hva som gir poeng (fra sensorveiledning / løsningsforslag)
#let tips(body) = boks(lilla, rgb("#6a1b9a"), tx("Eksamenstips:", "Exam tip:"), none, body)
// Det som STÅR på formelarket (trenger ikke pugges). Bruk bare hvis eksamen har formelark.
#let paarket(body) = boks(tyrkis, rgb("#00796b"), tx("Står på formelarket:", "On the formula sheet:"), none, body)
// Det som må kunnes utenat
#let utenat(body) = boks(gul, rgb("#f9a825"), tx("Må kunne utenat:", "Memorize:"), none, body)
// Feil funnet i kursmateriale (slide/fasit): si hvor, og hva som er riktig
#let kildefeil(body) = boks(oransje, rgb("#e65100"), tx("Feil i kursmaterialet:", "Error in the course material:"), none, body)
// Liten grå henvisning
#let se(body) = text(size: 9pt, fill: gray)[→ #body]
