"""Kontrollregning for T00_eksempel.typ. Hvert gjennomregnet eksempel og hvert tall i heftet får en check().
Kjør: .venv/bin/python -W ignore teori/verify_T00_eksempel.py   (eller kompiler.py T00_eksempel --verifiser)"""
import sympy as sp

from sjekk import check, ferdig

A = sp.Matrix([[4, 1], [2, 3]])
lam = sp.symbols("lambda")
check(sp.expand((A - lam * sp.eye(2)).det()) == lam**2 - 7 * lam + 10, "Eks.: karakteristisk polynom")
check(set(A.eigenvals()) == {2, 5}, "Eks.: egenverdier 2 og 5")
check(A * sp.Matrix([1, -2]) == 2 * sp.Matrix([1, -2]), "Eks.: (1,-2) hører til 2")
check(A * sp.Matrix([1, 1]) == 5 * sp.Matrix([1, 1]), "Eks.: (1,1) hører til 5")
ferdig()
