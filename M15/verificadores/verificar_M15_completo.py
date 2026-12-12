#!/usr/bin/env python3
"""Certificado intervalar racional completo da configuração candidata M15.

Verifica:
(1) 338 desigualdades estritas de incidência/ordenação;
(2) 455 determinantes de triplas de retas-suporte, todos separados de zero.

Usa apenas a biblioteca padrão do Python. Todas as decisões são feitas com Fraction.
"""
from fractions import Fraction as F
from math import factorial
from itertools import combinations

def atan_inv_bounds(q, n):
    x = F(1, q)
    s = sum(((-1)**k) * x**(2*k+1) / (2*k+1) for k in range(n))
    nxt = ((-1)**n) * x**(2*n+1) / (2*n+1)
    return min(s, s+nxt), max(s, s+nxt)

# Machin; séries alternadas com resto limitado pelo primeiro termo omitido.
a5, a239 = atan_inv_bounds(5, 24), atan_inv_bounds(239, 12)
PI = (16*a5[0] - 4*a239[1], 16*a5[1] - 4*a239[0])

def neg(a): return (-a[1], -a[0])
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def sub(a,b): return add(a, neg(b))
def mul(a,b):
    z = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return min(z), max(z)
def div(a,b):
    assert not (b[0] <= 0 <= b[1]), "intervalo divisor contém zero"
    return mul(a, (1/b[1], 1/b[0]))
def scale(a,q):
    q=F(q)
    return (a[0]*q,a[1]*q) if q >= 0 else (a[1]*q,a[0]*q)

def point_taylor(x,n,kind):
    if kind == "sin":
        s=sum(((-1)**k)*x**(2*k+1)/F(factorial(2*k+1)) for k in range(n))
        nxt=((-1)**n)*x**(2*n+1)/F(factorial(2*n+1))
    else:
        s=sum(((-1)**k)*x**(2*k)/F(factorial(2*k)) for k in range(n))
        nxt=((-1)**n)*x**(2*n)/F(factorial(2*n))
    return min(s,s+nxt), max(s,s+nxt)

def sincos(k,n=12):
    # Redução a [0,pi/2] e monotonicidade nesse intervalo.
    r=min(abs(k),16-abs(k))
    xl, xu = PI[0]*r/16, PI[1]*r/16
    si=(point_taylor(xl,n,"sin")[0],point_taylor(xu,n,"sin")[1])
    co=(point_taylor(xu,n,"cos")[0],point_taylor(xl,n,"cos")[1])
    if abs(k)>8: co=neg(co)
    if k<0: si=neg(si)
    return si,co

TRIG={k:sincos(k) for k in range(-15,16)}
C=[
 F(0),F(31447069,100000000),F(1850711,50000000),
 F(33996653,100000000),F(5001189,100000000),
 F(33996653,100000000),F(311237,10000000),
 F(31447069,100000000),F(0),F(87161,312500),
 F(-3862091,100000000),F(4774261,20000000),
 F(-1577187,20000000),F(9421499,50000000),
 F(-1338041,10000000)
]
BITS=[0,1]*6+[0]

def t(i,j):
    s,co=TRIG[j-i]
    return div(sub(scale(co,C[i]),(C[j],C[j])),s)

def require_positive(interval,label):
    if interval[0] <= F(67,100):
        raise AssertionError(f"{label}: limite inferior não excede 0,67")
    return interval[0]

count=0
minimum=None
minimum_label=None
for i in range(1,14):
    for j in range(15):
        if j in (i-1,i,i+1):
            continue
        tij,tl,tr=t(i,j),t(i,i-1),t(i,i+1)
        exprs=(sub(tij,tl),sub(tr,tij)) if BITS[i-1]==0 else (sub(tl,tij),sub(tij,tr))
        for q,e in enumerate(exprs,1):
            lo=require_positive(e,("interna",i+1,j+1,q))
            if minimum is None or lo<minimum:
                minimum,minimum_label=lo,("interna",i+1,j+1,q)
            count+=1
for j in range(2,15):
    lo=require_positive(sub(t(0,j),t(0,1)),("extremo esquerdo",j+1))
    if minimum is None or lo<minimum:
        minimum,minimum_label=lo,("extremo esquerdo",j+1)
    count+=1
for j in range(13):
    lo=require_positive(sub(t(14,13),t(14,j)),("extremo direito",j+1))
    if minimum is None or lo<minimum:
        minimum,minimum_label=lo,("extremo direito",j+1)
    count+=1
assert count==338, count

def determinant_interval(rows):
    a,b,c=rows
    return add(
        sub(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),
            mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),
        mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0])))
    )

det_count=0
det_min=None
det_min_case=None
for triple in combinations(range(15),3):
    rows=[]
    for i in triple:
        si,co=TRIG[i]
        # L_i: -sin(theta_i)x + cos(theta_i)y - c_i = 0
        rows.append((neg(si),co,(-C[i],-C[i])))
    d=determinant_interval(rows)
    if d[0] <= 0 <= d[1]:
        raise AssertionError(f"determinante não separado de zero: {triple}, {d}")
    margin=min(abs(d[0]),abs(d[1]))
    if det_min is None or margin<det_min:
        det_min,det_min_case=margin,triple
    det_count+=1
assert det_count==455, det_count

print(f"APROVADO: {count}/338 desigualdades; todos os limites inferiores racionais > 67/100.")
print(f"Menor limite inferior das desigualdades: {float(minimum):.16f}; caso: {minimum_label}.")
print(f"APROVADO: {det_count}/455 determinantes; todos os intervalos excluem zero.")
print(f"Menor margem absoluta certificada dos determinantes: {float(det_min):.17g}; tripla 1-based: {tuple(i+1 for i in det_min_case)}.")
print("Conclusão geométrica: sem paralelismo entre suportes distintos e sem concorrência tripla.")
