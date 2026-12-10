#!/usr/bin/env python3
"""Verificação exata da trajetória inteira M=6 da tentativa 912. Requer SymPy."""
import sympy as sp

P = [
    sp.Matrix([-902, 111]), sp.Matrix([937, -416]),
    sp.Matrix([-653, 582]), sp.Matrix([-152, -424]),
    sp.Matrix([-343, 990]), sp.Matrix([-929, -387]),
    sp.Matrix([-207, 757]),
]
v = [P[i+1]-P[i] for i in range(6)]
t, u = sp.symbols("t u", real=True)
expected = {
 (0,2):(sp.Rational(162155,528669),sp.Rational(332464,528669)),
 (0,3):(sp.Rational(958315,2499689),sp.Rational(588615,2499689)),
 (0,4):(sp.Rational(254649,2841125),sp.Rational(1911074,2841125)),
 (0,5):(sp.Rational(164334,1242155),sp.Rational(930051,2484310)),
 (1,3):(sp.Rational(770687,1028821),sp.Rational(549771,1028821)),
 (1,4):(sp.Rational(1293238,1387129),sp.Rational(479050,1387129)),
 (1,5):(sp.Rational(1077821,1269758),sp.Rational(908079,1269758)),
 (2,4):(sp.Rational(187782,1279393),sp.Rational(516268,1279393)),
 (2,5):(sp.Rational(191937,649738),sp.Rational(763125,1299476)),
 (3,5):(sp.Rational(457801,619706),sp.Rational(1091611,1239412)),
}
points=[]
for i in range(6):
    for j in range(i+2,6):
        sol=sp.solve(P[i]+t*v[i]-P[j]-u*v[j],(t,u),dict=True)
        assert len(sol)==1
        ti,uj=sp.factor(sol[0][t]),sp.factor(sol[0][u])
        assert (ti,uj)==expected[(i,j)]
        assert 0<ti<1 and 0<uj<1
        points.append(sp.simplify(P[i]+ti*v[i]))
assert len({tuple(p) for p in points})==10
sines=[]
for i in range(6):
    for j in range(i+2,6):
        det=sp.det(sp.Matrix.hstack(v[i],v[j]))
        s=sp.simplify(abs(det)/(sp.sqrt(v[i].dot(v[i]))*sp.sqrt(v[j].dot(v[j]))))
        sines.append(((i+1,j+1),s))
minimum=min((float(s),pair,s) for pair,s in sines)
assert minimum[1]==(4,6)
print("OK: 10/10 pares resolvidos por aritmética racional exata.")
print("OK: 20 parâmetros estritamente entre 0 e 1.")
print("OK: 10 pontos de cruzamento dois a dois distintos.")
print("Par mínimo:", minimum[1], "a(P) =", minimum[0])
