#set math.mat(delim: "[")
#set math.vec(delim: "[")
#let ro(s) = $stretch(arrow.r)^(#s)$
*LU-faktorisering (4 p).* Vi gjør Gauss-eliminasjon uten radbytter og tar vare på multiplikatorene $l_(i j)$, dvs. elementet som skal elimineres delt på pivoten. Første pivot er $3$, med $l_(21) = -3\/3 = -1$ og $l_(31) = 6\/3 = 2$. Andre pivot er $2$, med $l_(32) = -6\/2 = -3$:
$ mat(3, 1, 2; -3, 1, -3; 6, -4, 11) #ro($R_2 - (-1) R_1, med R_3 - 2 R_1$) mat(3, 1, 2; 0, 2, -1; 0, -6, 7) #ro($R_3 - (-3) R_2$) mat(3, 1, 2; 0, 2, -1; 0, 0, 4) = U . $
Ingen pivot ble null, så ingen radbytter trengs. Multiplikatorene settes inn under diagonalen i $L$:
$ L = mat(1, 0, 0; -1, 1, 0; 2, -3, 1), quad U = mat(3, 1, 2; 0, 2, -1; 0, 0, 4) . $
Kontroll: første rad i $L U$ er $(3, 1, 2)$, andre rad er $-1 dot (3, 1, 2) + (0, 2, -1) = (-3, 1, -3)$, og tredje rad er $2 dot (3, 1, 2) - 3 dot (0, 2, -1) + (0, 0, 4) = (6, -4, 11)$. Altså er $L U = A$.

*Løsning av $A bold(x) = bold(b)$ (4 p).* Siden $A = L U$, er $A bold(x) = L (U bold(x))$. Vi setter $bold(y) = U bold(x)$ og løser først $L bold(y) = bold(b)$ ved foroverinnsetting:
$ y_1 = 3, quad -y_1 + y_2 = -8 => y_2 = -5, quad 2 y_1 - 3 y_2 + y_3 = 25 => y_3 = 25 - 6 - 15 = 4 . $
Deretter løser vi $U bold(x) = bold(y)$ ved bakoverinnsetting:
$ 4 x_3 = 4 => x_3 = 1, quad 2 x_2 - x_3 = -5 => x_2 = -2, quad 3 x_1 + x_2 + 2 x_3 = 3 => x_1 = (3 + 2 - 2)/3 = 1 . $
Løsningen er $bold(x) = (1, -2, 1)$. Kontroll: $A bold(x) = (3 - 2 + 2, med -3 - 2 - 3, med 6 + 8 + 11) = (3, -8, 25) = bold(b)$.

*Determinanten (2 p).* Produktregelen gir $det(A) = det(L) det(U)$. Determinanten til en triangulær matrise er produktet av diagonalelementene, så $det(L) = 1$ og
$ det(A) = det(U) = 3 dot 2 dot 4 = 24 . $
Siden $det(A) != 0$, er $A$ inverterbar. (Like godt: $U$ har pivot i alle tre kolonnene.) For en $3 times 3$-matrise $B$ er $det(c B) = c^3 det(B)$, og $det(A) det(A^(-1)) = det(A A^(-1)) = det(I) = 1$. Dermed er
$ det(2 A^(-1)) = 2^3 det(A^(-1)) = 8/24 = 1/3 . $

_Poengfordeling:_ $4 + 4 + 2 = 10$. Delpoeng: eliminasjonen og $U$ (2 p), multiplikatorene med riktig fortegn på riktig plass i $L$ (2 p); foroverinnsetting $bold(y) = (3, -5, 4)$ (2 p), bakoverinnsetting $bold(x) = (1, -2, 1)$ (2 p); $det(A) = 24$ med begrunnelse og inverterbarhet (1 p), $det(2 A^(-1)) = 1\/3$ (1 p). Løses $A bold(x) = bold(b)$ riktig uten å bruke faktoriseringen, gis høyst 2 p på den delen.

_Typiske feil:_ å sette $-l_(i j)$ i stedet for $l_(i j)$ i $L$ (da blir $L U != A$), og å svare $det(2 A^(-1)) = 2\/24$ (faktoren $2$ skal opphøyes i $n = 3$).
