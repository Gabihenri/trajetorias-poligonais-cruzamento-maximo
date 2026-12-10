#!/usr/bin/env python3
"""Verifica 72 certificados universais de Gordan para M=7; requer SymPy."""
import csv
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "certificados_gordan_universais_gaps_72.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
D = sp.symbols("d1:7")
T = [sp.Integer(0)]
for gap in D:
    T.append(T[-1] + gap)

def rows_and_positive_scales(signature, bits):
    rows, scales = [], []
    def xrow(i, j):
        den = T[i] - T[j]
        row = [sp.Integer(0)] * 7
        row[i], row[j] = 1 / den, -1 / den
        return row
    for i, bit in zip(range(1, 6), bits):
        lo, hi = ((i-1, i+1) if bit == "0" else (i+1, i-1))
        for j in range(7):
            if j in (i-1, i, i+1):
                continue
            for left, right in ((xrow(i,j), xrow(i,lo)),
                                (xrow(i,hi), xrow(i,j))):
                rows.append([sp.cancel(left[k]-right[k]) for k in range(7)])
    for code, sign in zip(KEYS, signature):
        i, j, k = (int(c)-1 for c in str(code))
        row = [sp.Integer(0)] * 7
        row[i] = sign * (T[j]-T[k])
        row[j] = sign * (T[k]-T[i])
        row[k] = sign * (T[i]-T[j])
        rows.append(row)
    scaled = []
    for row in rows:
        denoms = [sp.denom(x) for x in row if x != 0]
        q = sp.lcm(denoms) if denoms else sp.Integer(1)
        prow = [sp.expand(sp.cancel(q*x)) for x in row]
        if q.subs({gap:1 for gap in D}) < 0:
            q, prow = -q, [-x for x in prow]
        qp = sp.Poly(sp.expand(q), *D)
        assert not qp.is_zero and all(c >= 0 for c in qp.coeffs())
        scaled.append(prow)
        scales.append(q)
    assert len(scaled) == 50
    return scaled, scales

def main():
    with DATA.open(newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    assert len(records) == 72
    assert len({(r["signature"], r["bits"]) for r in records}) == 72
    for item in records:
        sig = tuple(1 if c == "+" else -1 for c in item["signature"])
        assert len(sig) == 10 and len(item["bits"]) == 5
        support = [int(x) for x in item["support_rows"].split()]
        assert len(support) == 4 and len(set(support)) == 4
        B, q = rows_and_positive_scales(sig, item["bits"])
        mu = [sp.Rational(0)] * 50
        for i in support:
            assert 1 <= i <= 50
            mu[i-1] = sp.Rational(1,4)
        assert sum(mu) == 1
        for j in range(7):
            assert sp.expand(sum(mu[i]*B[i][j] for i in range(50))) == 0
        assert any(mu[i] > 0 and q[i] != 0 for i in range(50))
    print("certificados universais verificados: 72")
    print("identidades polinomiais exatas: 504")
    print("suporte de cada mu: 4 pesos iguais a 1/4")
    print("escalas q_i: polinômios não nulos com coeficientes não negativos")
    print("conclusão: inviabilidade para todo d_i > 0")

if __name__ == "__main__":
    main()
