#!/usr/bin/env python3
"""Certificação racional intervalar da candidata M=19.

Todos os decimais dos offsets são convertidos em Fraction exata.
Os limites de pi usam a fórmula de Machin e séries alternadas de arctan.
Seno/cosseno são limitados por Taylor alternado em [0, pi/2].
Nenhuma decisão de sinal usa ponto flutuante.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

M = 19
C_TEXT = [
    "0", "-2.0002173", "0.31148301", "-1.9927603", "0.29839817",
    "-2.02791376", "0.29105912", "-1.99968357", "0.3026742",
    "-2.00485254", "0.33445253", "-1.99229475", "0.51963967",
    "-1.9566011", "0.9074325", "-1.11969173", "1.85908737",
    "-0.07660003", "1.98449975",
]
C = [F(x) for x in C_TEXT]

def atan_bounds_inv(q, n):
    s = sum((F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), F(0))
    nxt = F((-1)**n, (2*n+1)*q**(2*n+1))
    return min(s, s+nxt), max(s, s+nxt)

a5, a239 = atan_bounds_inv(5, 80), atan_bounds_inv(239, 20)
PI = (16*a5[0]-4*a239[1], 16*a5[1]-4*a239[0])

def add(a,b): return a[0]+b[0], a[1]+b[1]
def neg(a): return -a[1], -a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    z=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(z),max(z)
def div(a,b):
    assert not (b[0] <= 0 <= b[1]), "interval denominator contains zero"
    return mul(a,(1/b[1],1/b[0]))

def alternating_bounds(x, kind, n=18):
    s=F(0)
    for k in range(n):
        power = 2*k+1 if kind == "sin" else 2*k
        s += F((-1)**k) * x**power / factorial(power)
    power = 2*n+1 if kind == "sin" else 2*n
    nxt = x**power / factorial(power)
    return min(s,s+F((-1)**n)*nxt), max(s,s+F((-1)**n)*nxt)

@lru_cache(None)
def trig(k, kind):
    k %= 40
    if k == 10: return (F(1), F(1)) if kind == "sin" else (F(0), F(0))
    if kind == "sin":
        if k > 20:
            z=trig(40-k,"sin"); return -z[1],-z[0]
        if k > 10: return trig(20-k,"sin")
        xl, xh = F(k,20)*PI[0], F(k,20)*PI[1]
        return alternating_bounds(xl,"sin")[0], alternating_bounds(xh,"sin")[1]
    if k > 20: return trig(40-k,"cos")
    if k > 10:
        z=trig(20-k,"cos"); return -z[1],-z[0]
    xl, xh = F(k,20)*PI[0], F(k,20)*PI[1]
    # cos(x)=sin(pi/2-x) gives a valid alternating-series enclosure
    # on the full reduced interval, unlike the direct cosine series.
    ylo, yhi = PI[0]/2 - xh, PI[1]/2 - xl
    return alternating_bounds(ylo,"sin")[0], alternating_bounds(yhi,"sin")[1]

def crossing_parameter(i,j):
    # Parameter t on support i at its intersection with support j.
    num = sub(mul((C[i],C[i]),trig(j-i,"cos")),(C[j],C[j]))
    return div(num,trig(j-i,"sin"))

def determinant_support(i,j,k):
    # Zero iff the three support lines are concurrent.
    x=mul((C[i],C[i]),trig(k-j,"sin"))
    y=mul((C[j],C[j]),trig(i-k,"sin"))
    z=mul((C[k],C[k]),trig(j-i,"sin"))
    return add(add(x,y),z)

def strictly_excludes_zero(I):
    return I[0] > 0 or I[1] < 0

def main():
    # 969 triples: exact interval certificate of non-concurrency.
    dets=[determinant_support(*q) for q in combinations(range(M),3)]
    assert len(dets)==969
    assert all(strictly_excludes_zero(x) for x in dets)
    det_margin=min(min(abs(x[0]),abs(x[1])) for x in dets)

    # 272 interior ordering inequalities: every non-neighbor support
    # intersects support i strictly between its two adjacent vertices.
    orders=[]
    for i in range(1,M-1):
        left=crossing_parameter(i,i-1)
        right=crossing_parameter(i,i+1)
        for j in range(M):
            if abs(j-i)>=2:
                x=crossing_parameter(i,j)
                orders.append(mul(sub(x,left),sub(x,right)))
    assert len(orders)==272
    assert all(x[1] < 0 for x in orders)
    order_margin=min(-x[1] for x in orders)

    # Finite endpoints: t=-10 on first support, t=10 on last.
    first_vertex=crossing_parameter(0,1)
    last_vertex=crossing_parameter(M-1,M-2)
    first_cross=[crossing_parameter(0,j) for j in range(2,M)]
    last_cross=[crossing_parameter(M-1,j) for j in range(M-2)]
    assert all(x[0] > -10 and x[1] < first_vertex[0] for x in first_cross)
    assert all(x[0] > last_vertex[1] and x[1] < 10 for x in last_cross)

    print("M=19 interval certificate: PASS")
    print(f"pi interval width: {float(PI[1]-PI[0]):.3e}")
    print(f"triple determinants certified: {len(dets)}/969")
    print(f"minimum determinant margin (lower bound): {float(det_margin):.12g}")
    print(f"interior orderings certified: {len(orders)}/272")
    print(f"minimum ordering margin (lower bound): {float(order_margin):.12g}")
    print("finite endpoints: t=-10 and t=10 certified")
    print("Conclusion: admissible realization verified; A_19 = sin(pi/10).")

if __name__ == "__main__":
    main()
