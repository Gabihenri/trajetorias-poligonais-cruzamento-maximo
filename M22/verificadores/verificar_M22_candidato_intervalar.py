#!/usr/bin/env python3
"""Certificado racional intervalar para um candidato admissível M=22.

É um resultado parcial: certifica uma trajetória com
a(P)=sin(99*pi/1100), mas não prova que esse valor seja o supremo A_22.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

N = 22
DEN = 1100
LEFT = F(-11)
ANGLE_NUMS = [v for k in range(11) for v in (100*k, 100*k+1)]
C_TEXT = [
    "0", "-3.02211794", "3.02574093", "-3.02750209", "2.98018641",
    "-2.99450779", "3.02686243", "-2.99512008", "2.98166111",
    "-3.00762757", "3.02090101", "-3.02181043", "2.97557519",
    "-2.98811897", "3.00209553", "-3.02918995", "2.99815596",
    "-3.01938449", "3.01127490", "-2.99991192", "2.97643388",
    "0.04042691",
]
C = [F(x) for x in C_TEXT]

def atan_bounds(q, n):
    s = sum((F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), F(0))
    u = F((-1)**n, (2*n+1)*q**(2*n+1))
    return min(s, s+u), max(s, s+u)

a5, a239 = atan_bounds(5, 30), atan_bounds(239, 12)
PI = (16*a5[0]-4*a239[1], 16*a5[1]-4*a239[0])

def add(a, b): return a[0]+b[0], a[1]+b[1]
def neg(a): return -a[1], -a[0]
def sub(a, b): return add(a, neg(b))

def mul(a, b):
    z = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return min(z), max(z)

def div(a, b):
    assert not (b[0] <= 0 <= b[1]), ("denominator interval contains zero", b)
    return mul(a, (1/b[1], 1/b[0]))

def taylor(x, kind, n=8):
    s = F(0)
    for k in range(n):
        p = 2*k + (1 if kind == "sin" else 0)
        s += F((-1)**k) * x**p / factorial(p)
    p = 2*n + (1 if kind == "sin" else 0)
    u = x**p / factorial(p)
    return min(s, s+F((-1)**n)*u), max(s, s+F((-1)**n)*u)

KSET = {ANGLE_NUMS[j]-ANGLE_NUMS[i] for i in range(N) for j in range(N)}
KSET |= {-k for k in tuple(KSET)}
TRIG = {}
for k in sorted(KSET):
    a = k % (2*DEN)
    sin_sign = 1
    if a > DEN:
        sin_sign = -1
        a = 2*DEN-a
    cos_sign = 1
    if 2*a > DEN:
        a = DEN-a
        cos_sign = -1
    if 2*a == DEN:
        TRIG[k] = ((F(1), F(1)), (F(0), F(0)))
        continue
    if a == 0:
        TRIG[k] = ((F(0), F(0)), (F(1), F(1)))
        continue
    xl, xh = F(a, DEN)*PI[0], F(a, DEN)*PI[1]
    si = (taylor(xl, "sin")[0], taylor(xh, "sin")[1])
    # cos(x)=sin(pi/2-x). This avoids using the alternating-series
    # remainder theorem for the cosine Taylor series near pi/2, where
    # its first terms are not monotonically decreasing.
    ylo = PI[0]/2 - xh
    yhi = PI[1]/2 - xl
    co = (taylor(ylo, "sin")[0], taylor(yhi, "sin")[1])
    if sin_sign < 0: si = (-si[1], -si[0])
    if cos_sign < 0: co = (-co[1], -co[0])
    TRIG[k] = (si, co)

def trig(k, kind): return TRIG[k][0 if kind == "sin" else 1]

@lru_cache(None)
def crossing(i, j):
    d = ANGLE_NUMS[j]-ANGLE_NUMS[i]
    numerator = sub(mul((C[i], C[i]), trig(d, "cos")), (C[j], C[j]))
    return div(numerator, trig(d, "sin"))

def determinant(i, j, k):
    d1 = ANGLE_NUMS[k]-ANGLE_NUMS[j]
    d2 = ANGLE_NUMS[i]-ANGLE_NUMS[k]
    d3 = ANGLE_NUMS[j]-ANGLE_NUMS[i]
    x = mul((C[i], C[i]), trig(d1, "sin"))
    y = mul((C[j], C[j]), trig(d2, "sin"))
    z = mul((C[k], C[k]), trig(d3, "sin"))
    return add(add(x, y), z)

def positive(I): return I[0] > 0
def excludes_zero(I): return I[0] > 0 or I[1] < 0

def main():
    dets = [determinant(*q) for q in combinations(range(N), 3)]
    assert len(dets) == 1540
    assert all(excludes_zero(x) for x in dets)
    det_margin = min(min(abs(x[0]), abs(x[1])) for x in dets)

    ordering = []
    for i in range(1, N-1):
        t_left, t_right = crossing(i, i-1), crossing(i, i+1)
        lo, hi = (t_right, t_left) if i % 2 else (t_left, t_right)
        assert lo[1] < hi[0], ("adjacent vertices not strictly ordered", i)
        for j in range(N):
            if abs(j-i) >= 2:
                x = crossing(i, j)
                ordering.extend((sub(x, lo), sub(hi, x)))
    assert len(ordering) == 760
    assert all(positive(x) for x in ordering)
    order_margin = min(x[0] for x in ordering)

    left_vertex, right_vertex = crossing(0, 1), crossing(N-1, N-2)
    endpoint = []
    for j in range(2, N):
        x = crossing(0, j)
        endpoint.extend((sub(x, (LEFT, LEFT)), sub(left_vertex, x)))
    for j in range(N-2):
        x = crossing(N-1, j)
        endpoint.extend((sub(x, (LEFT, LEFT)), sub(right_vertex, x)))
    assert len(endpoint) == 80
    assert all(positive(x) for x in endpoint)
    endpoint_margin = min(x[0] for x in endpoint)

    separations = []
    for i, j in combinations(range(N), 2):
        if j-i >= 2:
            d = abs(ANGLE_NUMS[j]-ANGLE_NUMS[i])
            separations.append(min(d, DEN-d))
    assert min(separations) == 99

    print("M22 candidate interval certificate: PASS")
    print(f"triple determinants certified: {len(dets)}/1540")
    print(f"minimum determinant margin lower bound: {float(det_margin):.15g}")
    print(f"interior ordering inequalities certified: {len(ordering)}/760")
    print(f"minimum ordering margin lower bound: {float(order_margin):.15g}")
    print(f"finite endpoint inequalities certified: {len(endpoint)}/80")
    print(f"minimum endpoint margin lower bound: {float(endpoint_margin):.15g}")
    print("endpoint parameters: t=-11 on both extreme supports")
    print("minimum nonconsecutive projective angle: 99*pi/1100")
    print("Conclusion: admissible candidate; A_22 >= sin(99*pi/1100).")

if __name__ == "__main__":
    main()
