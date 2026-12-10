#!/usr/bin/env python3
"""Verificador simbólico exato da construção M=5. Requer SymPy."""
import sympy as sp

r = sp.sqrt(3)
t, u = sp.symbols("t u", real=True)
P = [
    sp.Matrix([2, -1]),
    sp.Matrix([-2-r, -1]),
    sp.Matrix([1+r, 1+r]),
    sp.Matrix([-1, -2-r]),
    sp.Matrix([-1, 2+r]),
    sp.Matrix([1+r/2, sp.Rational(1, 2)-r]),
]
v = [sp.simplify(P[k+1]-P[k]) for k in range(5)]

pairs = [
    (0, 2, sp.Rational(9,13)-10*r/39, r/3, sp.Matrix([r/3, -1])),
    (0, 3, (12-3*r)/13, (r-1)/2, sp.Matrix([-1, -1])),
    (0, 4, (11-6*r)/13, (2+6*r)/13, sp.Matrix([r, -1])),
    (1, 3, 1-r/3, r/3, sp.Matrix([-1, r/3])),
    (1, 4, (3-r)/2, (1+3*r)/13, sp.Matrix([(r-1)/2, (1+r)/2])),
    (2, 4, 1-r/3, sp.Rational(4,13)+10*r/39, sp.Matrix([2*r/3, 0])),
]

points = []
for i, j, te, ue, expected_point in pairs:
    sol = sp.solve(P[i] + t*v[i] - P[j] - u*v[j], (t, u), dict=True)
    assert len(sol) == 1
    ts, us = sp.simplify(sol[0][t]), sp.simplify(sol[0][u])
    assert sp.simplify(ts-te) == 0
    assert sp.simplify(us-ue) == 0
    assert bool(ts > 0) and bool(ts < 1)
    assert bool(us > 0) and bool(us < 1)
    point = sp.simplify(P[i] + ts*v[i])
    assert all(sp.simplify(point[k]-expected_point[k]) == 0 for k in range(2))
    points.append(point)

for i in range(len(points)):
    for j in range(i+1, len(points)):
        assert any(sp.simplify(points[i][k]-points[j][k]) != 0 for k in range(2))

for i, j, *_ in pairs:
    det = sp.det(sp.Matrix.hstack(v[i], v[j]))
    sine = sp.simplify(sp.Abs(det)/(sp.sqrt(v[i].dot(v[i]))*sp.sqrt(v[j].dot(v[j]))))
    assert sp.simplify(sine**2-sp.Rational(3,4)) == 0 or sp.simplify(sine-1) == 0

assert all(vec != sp.zeros(2, 1) for vec in v)
print("OK: cinco vetores não nulos.")
print("OK: seis sistemas de interseção resolvidos exatamente.")
print("OK: doze parâmetros estritamente entre 0 e 1.")
print("OK: seis pontos de cruzamento conferidos e dois a dois distintos.")
print("OK: senos angulares dos seis pares conferidos (sqrt(3)/2 ou 1).")
print("Conclusão: a construção atinge exatamente a(P)=sqrt(3)/2.")
