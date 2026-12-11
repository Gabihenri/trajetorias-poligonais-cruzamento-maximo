#!/usr/bin/env python3
"""Certificado simbólico para una familia admisible de 8 segmentos con a(P)->sqrt(2)/2.

Requiere sympy. No usa aritmética de punto flotante.
"""
import sympy as sp
from itertools import combinations

e = sp.symbols("e", positive=True)

# P_i(e) = P_i^* + e U_i, i=0,...,8.
base = [
    (1, 0), (0, 0), (0, 0), (-1, -1), (0, 0),
    (0, -1), (0, 0), (1, -1), (-1, 1),
]
U = [
    (0, 0),
    (sp.Rational(-1992569, 1000000), sp.Rational(37917, 62500)),
    (sp.Rational(1993079, 1000000), sp.Rational(122911, 200000)),
    (sp.Rational(-329531, 250000), sp.Rational(-50951, 250000)),
    (sp.Rational(1162313, 1000000), sp.Rational(835379, 500000)),
    (sp.Rational(1438493, 1000000), sp.Rational(-11183, 200000)),
    (sp.Rational(-42393, 62500), sp.Rational(37361, 25000)),
    (sp.Rational(59073, 125000), sp.Rational(-900847, 1000000)),
    (sp.Rational(1226553, 1000000), sp.Rational(348117, 500000)),
]
P = [
    sp.Matrix([sp.Rational(x), sp.Rational(y)]) + e * sp.Matrix(U[i])
    for i, (x, y) in enumerate(base)
]

def det(a, b):
    return sp.expand(a[0] * b[1] - a[1] * b[0])

def lead0(poly):
    """Return (lowest exponent, its coefficient) at e=0."""
    poly = sp.Poly(sp.expand(poly), e)
    if poly.is_zero:
        return None
    degree = min(m[0] for m, _ in poly.terms())
    return degree, sp.factor(poly.coeff_monomial(e**degree))

def numerator(expr):
    return sp.factor(sp.together(expr).as_numer_denom()[0])

segments = {i: (P[i-1], P[i]) for i in range(1, 9)}
pairs = [(i, j) for i in range(1, 9) for j in range(i + 2, 9)]

# 1) The 42 strict side-separation products have negative first nonzero
# coefficient at e=0. Hence all are negative for every sufficiently small e>0.
products = {}
for i, j in pairs:
    A, B = segments[i]
    C, D = segments[j]
    v, w = B - A, D - C
    a1 = det(v, C - A)
    a2 = det(v, D - A)
    b1 = det(w, A - C)
    b2 = det(w, B - C)
    products[(i, j)] = (sp.factor(a1 * a2), sp.factor(b1 * b2))

for pair, pair_products in products.items():
    for product in pair_products:
        lead = lead0(product)
        assert lead is not None and lead[1] < 0, (pair, lead)

# 2) Construct all 21 pairwise intersection points as rational functions.
X = {}
for i, j in pairs:
    A, B = segments[i]
    C, D = segments[j]
    v, w = B - A, D - C
    denominator = det(v, w)
    t = sp.factor(det(C - A, w) / denominator)
    point = sp.Matrix([sp.factor(A[k] + t * v[k]) for k in range(2)])
    X[(i, j)] = point

# 3) The 21 intersection points are pairwise distinct for all sufficiently
# small positive e: for every pair, at least one coordinate difference has
# a nonzero numerator polynomial at e=0.
for p, q in combinations(pairs, 2):
    differences = [numerator(X[p][k] - X[q][k]) for k in range(2)]
    assert any(lead0(d) is not None for d in differences), (p, q)

# 4) No third segment line passes through any of the 21 crossing points
# for sufficiently small positive e. This is stronger than excluding a
# third segment through the crossing point: we exclude even its supporting line.
for (i, j), point in X.items():
    for k in range(1, 9):
        if k in (i, j):
            continue
        A, B = segments[k]
        collinearity_numerator = numerator(det(B - A, point - A))
        assert lead0(collinearity_numerator) is not None, ((i, j), k)

# 5) Consecutive segment directions are not collinear for sufficiently
# small positive e, so consecutive segments cannot overlap on a line.
for k in range(1, 8):
    v = P[k] - P[k-1]
    w = P[k+1] - P[k]
    assert lead0(det(v, w)) is not None, k

# 6) All segments are nondegenerate for sufficiently small positive e.
for i in range(1, 9):
    v = P[i] - P[i-1]
    if i == 2:
        assert any(sp.simplify(c / e) != 0 for c in v)
    else:
        assert any(sp.simplify(c.subs(e, 0)) != 0 for c in v)

print("OK: 21 pairs, 42 strict crossing products, 210 distinctness tests,")
print("126 no-third-line tests, 7 adjacent noncollinearity tests.")
print("All conditions hold for every sufficiently small positive epsilon.")
