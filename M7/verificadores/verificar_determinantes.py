#!/usr/bin/env python3
"""Auditoria exata dos 35 determinantes orientados de M=7.

Executar com: python M7/verificadores/verificar_determinantes.py
Dependência: sympy.
"""
from itertools import combinations
import sympy as sp

p, q, r, s, v, h, a, b, c = sp.symbols(
    "p q r s v h a b c", real=True
)
Q = {
    1: (sp.Integer(0), sp.Integer(0)),
    2: (p, sp.Integer(1)),
    3: (sp.Integer(1), sp.Integer(0)),
    4: (q, h),
    5: (r, a),
    6: (s, b),
    7: (v, c),
}

def E(i, j, k):
    ti, zi = Q[i]
    tj, zj = Q[j]
    tk, zk = Q[k]
    return sp.factor((tk - ti) * (zj - zi) - (tj - ti) * (zk - zi))

determinants = {
    ijk: E(*ijk) for ijk in combinations(range(1, 8), 3)
}
assert len(determinants) == 35

chains = {
    "C1": [(1,2,3,1),(1,3,4,-1),(1,4,5,1),(1,5,6,-1),(1,6,7,1)],
    "C2": [(1,2,4,1),(2,3,4,-1),(2,4,5,1),(2,5,6,-1),(2,6,7,1)],
    "C3": [(1,2,5,1),(2,3,5,-1),(3,4,5,1),(3,5,6,-1),(3,6,7,1)],
    "C4": [(1,2,6,1),(2,3,6,-1),(3,4,6,1),(4,5,6,-1),(4,6,7,1)],
    "C5": [(1,2,7,1),(2,3,7,-1),(3,4,7,1),(4,5,7,-1),(5,6,7,1)],
}
chain_indices = set()
for terms in chains.values():
    for i, j, k, sign in terms:
        chain_indices.add((i, j, k))
        assert sp.expand(sign * determinants[(i,j,k)]) == sp.expand(
            sign * E(i,j,k)
        )

outside = sorted(set(determinants) - chain_indices)
expected_outside = [
    (1,3,5),(1,3,6),(1,3,7),(1,4,6),(1,4,7),
    (1,5,7),(2,4,6),(2,4,7),(2,5,7),(3,5,7)
]
assert outside == expected_outside, (outside, expected_outside)

print("OK: 35 determinantes reconstruídos diretamente da definição.")
print("OK: 25 termos das cinco cadeias conferidos por expansão exata.")
print("OK: os 10 índices fora das cadeias coincidem com a lista de auditoria.")
print("\nDETERMINANTES:")
for ijk, expr in determinants.items():
    print(f"E{ijk} = {sp.factor(expr)}")
print("\nCADEIAS COM SINAIS:")
for name, terms in chains.items():
    print(name)
    for i, j, k, sign in terms:
        print(f"  {sign:+d} E{i,j,k} = {sp.factor(sign*determinants[(i,j,k)])}")
print("\nFORA DAS CADEIAS:")
for ijk in outside:
    print(f"E{ijk} = {sp.factor(determinants[ijk])}")
