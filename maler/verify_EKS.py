"""Eksempel på kontrollskript for egenlagde oppgaver (én fil per forfatter: own/verify_<prefiks>.py).
Flervalg: avgjør ALLE alternativene og krev at nøyaktig ett er riktig og at bokstaven stemmer med LF-fila.
Langsvar: regn ut mellomregninger og sluttsvar, og sjekk at poengene summerer riktig."""
import os
import re

import numpy as np
import sympy as sp

from sjekk import check, ferdig

H = os.path.dirname(os.path.abspath(__file__))

# --- EKS_F1 (flervalg): hvilken metode er koden?
n = 40
x = np.linspace(1, 3, n + 1)
h = x[1] - x[0]
y = np.log(x) / x
S = h * (np.sum(y) - (y[0] + y[-1]) / 2)
alt = {"A": h * np.sum(y[:-1]), "B": h * np.sum(np.log(x[:-1] + h / 2) / (x[:-1] + h / 2)),
       "C": h * np.sum(y[1:]), "D": np.trapezoid(y, x) if hasattr(np, "trapezoid") else np.trapz(y, x),
       "E": h * np.sum(y[1:-1])}
riktige = [k for k, v in alt.items() if abs(v - S) < 1e-12]
check(riktige == ["D"], f"EKS_F1: nøyaktig ett riktig alternativ (fant {riktige})")
lf = open(os.path.join(H, "EKS_F1_lf.typ")).read()
check(re.search(r"Riktig svar: \*\((\w)\)\*", lf).group(1) == "D", "EKS_F1: bokstaven i LF stemmer")

# --- EKS_L1 (langsvar): LU, løsning og determinant
A = sp.Matrix([[3, 1, 2], [-3, 1, -3], [6, -4, 11]])
L = sp.Matrix([[1, 0, 0], [-1, 1, 0], [2, -3, 1]])
U = sp.Matrix([[3, 1, 2], [0, 2, -1], [0, 0, 4]])
b = sp.Matrix([3, -8, 25])
check(L * U == A, "EKS_L1: LU = A")
check(A.solve(b) == sp.Matrix([1, -2, 1]), "EKS_L1: x = (1, -2, 1)")
check(A.det() == 24 and (2 * A.inv()).det() == sp.Rational(1, 3), "EKS_L1: det(A) = 24, det(2A^-1) = 1/3")
check(4 + 4 + 2 == 10, "EKS_L1: poeng summerer til 10")
ferdig()
