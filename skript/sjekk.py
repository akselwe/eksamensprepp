"""Liten hjelper for kontrollskript (verify_*.py): tell OK/FEIL og avslutt med kode 1 ved feil.

    from sjekk import check, ferdig
    check(sp.simplify(svar - sp.Rational(1, 3)) == 0, "Eks. 2: det(2A^-1) = 1/3")
    check(abs(tall - 1.80) < 5e-3, "Eks. 4: buelengde 1.80")
    ferdig()
"""
import sys

_n = {"ok": 0, "feil": 0}


def check(cond, desc):
    if bool(cond):
        _n["ok"] += 1
        print("OK  ", desc)
    else:
        _n["feil"] += 1
        print("FEIL", desc)


def ferdig():
    print(f"\n{_n['ok']} OK, {_n['feil']} FEIL")
    sys.exit(1 if _n["feil"] else 0)
