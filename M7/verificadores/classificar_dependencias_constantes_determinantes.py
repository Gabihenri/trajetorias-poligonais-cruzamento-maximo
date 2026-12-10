#!/usr/bin/env python3
"""Auditoria exata das dependencias universais entre os 10 determinantes externos.

A matriz D(t) tem 10 linhas (uma por E_ijk) e 7 colunas. Cada entrada
e linear nas inclinacoes t_1,...,t_7. Ao expandir os coeficientes de t_l
nas sete coordenadas, obtemos uma matriz racional 49 x 10. Seu nucleo
descreve todas as dependencias constantes entre as dez linhas, validas
identicamente para quaisquer inclinacoes.
"""
import sympy as sp

KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
t = sp.symbols("t1:8")
D = []
for code in KEYS:
    i, j, k = (int(c)-1 for c in str(code))
    row = [sp.Integer(0)] * 7
    row[i] = t[j] - t[k]
    row[j] = t[k] - t[i]
    row[k] = t[i] - t[j]
    D.append(row)

C = sp.zeros(49, 10)
for r, row in enumerate(D):
    for j, entry in enumerate(row):
        p = sp.Poly(sp.expand(entry), *t)
        for col, monomial in enumerate(t):
            C[7*j+col, r] = p.coeff_monomial(monomial)

expected = sp.Matrix([-1, 0, 1, 0, 0, -1, 0, 0, 0, 1])
assert C.rank() == 9
assert C.nullspace() == [expected]
assert C * expected == sp.zeros(49, 1)
print("rank(C)=9")
print("dim ker(C)=1")
print("kernel generator:", list(expected))
print("all constant rational dependencies are scalar multiples of this vector")
