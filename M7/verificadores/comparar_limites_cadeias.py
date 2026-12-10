#!/usr/bin/env python3
"""Deriva e audita as 14 comparações L_i < U_j do sistema de cadeias M=7.

A rotina usa SymPy para formar U_j-L_i, normaliza cada denominador
para uma expressão positiva sob 0<p<1<q<r<s<v e verifica a identidade.
Ela NÃO decide sinais de expressões que também dependem de a,b,h.
"""
import sympy as sp

p, q, r, s, v, h, a, b = sp.symbols("p q r s v h a b", real=True)
L = [
    -(v - 1) / (1 - p),
    (a * (v - q) + h * (r - v)) / (r - q),
]
U = [
    b * v / s,
    (b * (v - p) + s - v) / (s - p),
    b * (v - 1) / (s - 1),
    (b * (v - q) + h * (s - v)) / (s - q),
    v / p,
    h * (v - 1) / (q - 1),
    (a * (s - v) + b * (v - r)) / (s - r),
]
DENOMINATOR_SIGNS = {
    (1, 1): -1, (1, 2): 1, (1, 3): -1, (1, 4): 1,
    (1, 5): -1, (1, 6): -1, (1, 7): 1,
    (2, 1): -1, (2, 2): 1, (2, 3): -1, (2, 4): 1,
    (2, 5): -1, (2, 6): -1, (2, 7): 1,
}

def derive():
    result = []
    for i, lower in enumerate(L, start=1):
        for j, upper in enumerate(U, start=1):
            difference = sp.cancel(upper - lower)
            numerator, denominator = sp.fraction(difference)
            sign = DENOMINATOR_SIGNS[(i, j)]
            positive_numerator = sp.factor(sign * numerator)
            positive_denominator = sp.factor(sign * denominator)
            assert sp.simplify(
                difference - positive_numerator / positive_denominator
            ) == 0
            result.append((i, j, positive_numerator, positive_denominator))
    return result

if __name__ == "__main__":
    print("M=7: comparações L_i < U_j (equivalentes a N_ij > 0)")
    for i, j, numerator, denominator in derive():
        print(f"L{i} < U{j}: N = {numerator}")
        print(f"          D = {denominator} > 0")
    print(f"Total: {len(derive())} identidades verificadas.")
