#!/usr/bin/env python3
"""Verifica as três identidades automáticas L2 < U4, U6, U7 para M=7."""
import sympy as sp

p, q, r, s, v, h, a, b = sp.symbols("p q r s v h a b", real=True)
L2 = (a*(v-q) + h*(r-v))/(r-q)
U4 = (b*(v-q) + h*(s-v))/(s-q)
U6 = h*(v-1)/(q-1)
U7 = (a*(s-v) + b*(v-r))/(s-r)

W = a*(q-s) + b*(r-q) + h*(s-r)
C345 = h*(r-1) - a*(q-1)

cases = [
    (U4-L2, -(q-v)*W, (r-q)*(s-q), "L2<U4"),
    (U6-L2, (q-v)*(-C345), (q-1)*(r-q), "L2<U6"),
    (U7-L2, -(r-v)*W, (r-q)*(s-r), "L2<U7"),
]

for difference, numerator, denominator, label in cases:
    assert sp.simplify(difference - numerator/denominator) == 0, label
    print(f"{label}: identidade exata verificada")

print("Condições de sinal: q-v<0, r-v<0, W>0, C345>0.")
print("Conclusão: as três diferenças são estritamente positivas.")
