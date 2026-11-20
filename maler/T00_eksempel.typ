// Eksempelhefte som viser malen i bruk. Kopier strukturen, ikke innholdet.
#import "mal.typ": *
#show: hefte.with(kode: "T00", tittel: "Egenverdier og diagonalisering (eksempel)",
  pensum: "Kap. 3.7–3.8 · uke 36",
  eksamen: "Langsvar på 2 av 3 eksamener (10 p). Flervalg om egenverdier 1 av 3.")

= Oversikt
- #stjerner(3) Finn egenverdier og egenvektorer, og skriv $A = P D P^(-1)$.
- #stjerner(2) Bruk diagonaliseringen til å regne ut $A^n$.
- #stjerner(1) Avgjør om en matrise kan diagonaliseres.

= Egenverdier og egenvektorer
#definisjon("Egenverdi og egenvektor")[
  $lambda$ er en egenverdi for den kvadratiske matrisen $A$ hvis det finnes $bold(v) != bold(0)$ med $A bold(v) = lambda bold(v)$.
]
#oppskrift(3, "Diagonalisering av en 2 × 2-matrise")[
  + Løs $det(A - lambda I) = 0$. _(3 p)_
  + For hver $lambda$: løs $(A - lambda I) bold(v) = bold(0)$. _(4 p)_
  + Sett egenvektorene som kolonner i $P$ og egenverdiene i samme rekkefølge i $D$. _(3 p)_
]
#eksempel("Eksamensnivå")[
  $A = mat(4, 1; 2, 3)$ gir $lambda^2 - 7 lambda + 10 = 0$, altså $lambda_1 = 2$ og $lambda_2 = 5$, med egenvektorer $(1, -2)$ og $(1, 1)$.
]
#felle[Å sette egenverdiene i $D$ i en annen rekkefølge enn kolonnene i $P$.]
#tips[Skriv karakteristisk polynom eksplisitt. Sensorveiledningen gir poeng for det selv om røttene blir feil.]

= Må kunne utenat
#utenat[
  $det mat(a, b; c, d) = a d - b c$, og $A^n = P D^n P^(-1)$.
]
