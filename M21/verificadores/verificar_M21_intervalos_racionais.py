#!/usr/bin/env python3
"""Certificação intervalar racional exata para a construção angular M=21.

Todos os offsets são Fraction exatas. Os limites de pi vêm da fórmula de
Machin com séries alternadas; seno e cosseno são limitados por Taylor
alternado após redução a [0, pi/2]. Nenhum teste de sinal usa float.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

N = 21
DEN = 22
LEFT, RIGHT = F(-11), F(11)
C_TEXT = [
    "0", "-2.96965638", "0.51561540", "-2.97261939", "0.40036871",
    "-3.02320076", "0.48951291", "-2.96923965", "0.38309394",
    "-2.95521160", "0.39369149", "-3.02617783", "0.55708124",
    "-2.99957195", "0.75167901", "-3.07705017", "1.30872119",
    "-1.74258683", "2.85018737", "-0.10045853", "3.01201239",
]
C = [F(x) for x in C_TEXT]

def atan_bounds(q, n):
    s = sum((F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), F(0))
    u = F((-1)**n, (2*n+1)*q**(2*n+1))
    return min(s, s+u), max(s, s+u)

a5, a239 = atan_bounds(5, 50), atan_bounds(239, 20)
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

def taylor(x, kind, n=12):
    s = F(0)
    for k in range(n):
        p = 2*k + (1 if kind == "sin" else 0)
        s += F((-1)**k) * x**p / factorial(p)
    p = 2*n + (1 if kind == "sin" else 0)
    u = x**p / factorial(p)
    return min(s, s+F((-1)**n)*u), max(s, s+F((-1)**n)*u)

TRIG = {}
for k in range(-20, 21):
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
    # Use cos(x)=sin(pi/2-x); the cosine Taylor terms are not
    # monotonically decreasing from the first term throughout [0, pi/2].
    ylo, yhi = PI[0]/2 - xh, PI[1]/2 - xl
    co = (taylor(ylo, "sin")[0], taylor(yhi, "sin")[1])
    if sin_sign < 0: si = (-si[1], -si[0])
    if cos_sign < 0: co = (-co[1], -co[0])
    TRIG[k] = (si, co)

def trig(k, kind): return TRIG[k][0 if kind == "sin" else 1]

@lru_cache(None)
def crossing(i, j):
    numerator = sub(mul((C[i], C[i]), trig(j-i, "cos")), (C[j], C[j]))
    return div(numerator, trig(j-i, "sin"))

def determinant(i, j, k):
    x = mul((C[i], C[i]), trig(k-j, "sin"))
    y = mul((C[j], C[j]), trig(i-k, "sin"))
    z = mul((C[k], C[k]), trig(j-i, "sin"))
    return add(add(x, y), z)

def positive(I): return I[0] > 0
def excludes_zero(I): return I[0] > 0 or I[1] < 0

def main():
    dets = [determinant(*q) for q in combinations(range(N), 3)]
    assert len(dets) == 1330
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
    assert len(ordering) == 684
    assert all(positive(x) for x in ordering)
    order_margin = min(x[0] for x in ordering)

    left_vertex, right_vertex = crossing(0, 1), crossing(N-1, N-2)
    endpoint = []
    for j in range(2, N):
        x = crossing(0, j)
        endpoint.extend((sub(x, (LEFT, LEFT)), sub(left_vertex, x)))
    for j in range(N-2):
        x = crossing(N-1, j)
        endpoint.extend((sub(x, right_vertex), sub((RIGHT, RIGHT), x)))
    assert len(endpoint) == 76
    assert all(positive(x) for x in endpoint)
    endpoint_margin = min(x[0] for x in endpoint)

    print("M21 rational interval certificate: PASS")
    print(f"pi interval width: {float(PI[1]-PI[0]):.3e}")
    print(f"triple determinants certified: {len(dets)}/1330")
    print(f"minimum determinant margin lower bound: {float(det_margin):.15g}")
    print(f"interior ordering inequalities certified: {len(ordering)}/684")
    print(f"minimum ordering margin lower bound: {float(order_margin):.15g}")
    print(f"finite endpoint inequalities certified: {len(endpoint)}/76")
    print(f"minimum endpoint margin lower bound: {float(endpoint_margin):.15g}")
    print("endpoint parameters: t=-11 and t=11")
    print("Conclusion: admissible realization; A_21 = sin(pi/11), maximum attained.")

if __name__ == "__main__":
    main()
