#!/usr/bin/env python3
"""Certifica as desigualdades-limite da família perturbativa de M22.

A família usa ângulos duplicados no limite eps=0 e c_22(eps)=6 eps.
O programa NÃO tenta avaliar os cruzamentos dos pares quase paralelos no
limite; prova que os demais cruzamentos ficam estritamente depois do
vértice finito. Os vértices dos pares quase paralelos tendem a +infinito.
A continuidade então fornece um eps_0>0 para o qual a cadeia é admissível.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

N = 22
DEN = 1100
LEFT = F(-11)
# At eps=0, the two supports of each pair have the same direction.
ANGLE_NUMS = [100*(i//2) for i in range(N)]
# First 21 offsets are fixed rational decimals from the certified M22
# witness. The final offset is c_22(eps)=6 eps, hence c_22(0)=0.
C_TEXT = [
    "0", "-3.02211794", "3.02574093", "-3.02750209", "2.98018641",
    "-2.99450779", "3.02686243", "-2.99512008", "2.98166111",
    "-3.00762757", "3.02090101", "-3.02181043", "2.97557519",
    "-2.98811897", "3.00209553", "-3.02918995", "2.99815596",
    "-3.01938449", "3.01127490", "-2.99991192", "2.97643388", "0",
]
C = [F(x) for x in C_TEXT]

def atan_bounds(q, n):
    s = sum((F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), F(0))
    u = F((-1)**n, (2*n+1)*q**(2*n+1))
    return min(s, s+u), max(s, s+u)

a5, a239 = atan_bounds(5, 30), atan_bounds(239, 12)
PI = (16*a5[0]-4*a239[1], 16*a5[1]-4*a239[0])

def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    z=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(z),max(z)
def div(a,b):
    assert not (b[0] <= 0 <= b[1]), ("denominator interval contains zero",b)
    return mul(a,(1/b[1],1/b[0]))

def taylor_sin(x,n=8):
    s=sum((F((-1)**k)*x**(2*k+1)/factorial(2*k+1) for k in range(n)),F(0))
    p=2*n+1
    u=x**p/factorial(p)
    return min(s,s+F((-1)**n)*u),max(s,s+F((-1)**n)*u)

KSET={ANGLE_NUMS[j]-ANGLE_NUMS[i] for i in range(N) for j in range(N)}
KSET|={-k for k in tuple(KSET)}
TRIG={}
for k in sorted(KSET):
    a=k%(2*DEN)
    ss=1
    if a>DEN:
        ss=-1
        a=2*DEN-a
    cs=1
    if 2*a>DEN:
        a=DEN-a
        cs=-1
    if a==0:
        si=(F(0),F(0)); co=(F(1),F(1))
    elif 2*a==DEN:
        si=(F(1),F(1)); co=(F(0),F(0))
    else:
        xl,xh=F(a,DEN)*PI[0],F(a,DEN)*PI[1]
        si=(taylor_sin(xl)[0],taylor_sin(xh)[1])
        yl,yh=PI[0]/2-xh,PI[1]/2-xl
        co=(taylor_sin(yl)[0],taylor_sin(yh)[1])
    if ss<0: si=(-si[1],-si[0])
    if cs<0: co=(-co[1],-co[0])
    TRIG[k]=(si,co)

def trig(k,kind): return TRIG[k][0 if kind=="sin" else 1]

@lru_cache(None)
def crossing(i,j):
    d=ANGLE_NUMS[j]-ANGLE_NUMS[i]
    assert d != 0, ("paired parallel supports must not be crossed in the limit",i,j)
    numerator=sub(mul((C[i],C[i]),trig(d,"cos")),(C[j],C[j]))
    return div(numerator,trig(d,"sin"))

def determinant(i,j,k):
    d1=ANGLE_NUMS[k]-ANGLE_NUMS[j]
    d2=ANGLE_NUMS[i]-ANGLE_NUMS[k]
    d3=ANGLE_NUMS[j]-ANGLE_NUMS[i]
    x=mul((C[i],C[i]),trig(d1,"sin"))
    y=mul((C[j],C[j]),trig(d2,"sin"))
    z=mul((C[k],C[k]),trig(d3,"sin"))
    return add(add(x,y),z)

def excludes_zero(I): return I[0]>0 or I[1]<0
def positive(I): return I[0]>0

def main():
    # At eps=0, all 1540 support triples are nonconcurrent.
    dets=[determinant(*q) for q in combinations(range(N),3)]
    assert len(dets)==1540
    assert all(excludes_zero(x) for x in dets), next(x for x in dets if not excludes_zero(x))
    det_margin=min(min(abs(x[0]),abs(x[1])) for x in dets)

    # Each near-parallel adjacent pair has c_B-c_A<0. For eps>0,
    # its intersection parameter on either support tends to +infinity.
    pair_gaps=[C[2*k+1]-C[2*k] for k in range(11)]
    assert all(x<0 for x in pair_gaps),pair_gaps

    # Every interior support has one finite adjacent vertex (the adjacent
    # support from the neighboring direction pair). All nonconsecutive
    # intersections lie strictly beyond it; the other endpoint tends +inf.
    interior=[]
    for i in range(1,N-1):
        finite_neighbor=i+1 if i%2 else i-1
        bound=crossing(i,finite_neighbor)
        for j in range(N):
            if abs(j-i)>=2:
                interior.append(sub(crossing(i,j),bound))
    assert len(interior)==380
    assert all(positive(x) for x in interior)
    interior_margin=min(x[0] for x in interior)

    # Both finite endpoints t=-11 lie before every nonconsecutive
    # intersection; the other endpoint of each extreme segment tends +inf.
    endpoint=[]
    for j in range(2,N):
        endpoint.append(sub(crossing(0,j),(LEFT,LEFT)))
    for j in range(N-2):
        endpoint.append(sub(crossing(N-1,j),(LEFT,LEFT)))
    assert len(endpoint)==40
    assert all(positive(x) for x in endpoint)
    endpoint_margin=min(x[0] for x in endpoint)

    print("M22 perturbative limiting certificate: PASS")
    print(f"nonconcurrent support triples at eps=0: {len(dets)}/1540")
    print(f"minimum absolute determinant lower bound: {float(det_margin):.15g}")
    print(f"finite interior order inequalities at eps=0: {len(interior)}/380")
    print(f"minimum interior margin lower bound: {float(interior_margin):.15g}")
    print(f"finite endpoint inequalities at eps=0: {len(endpoint)}/40")
    print(f"minimum endpoint margin lower bound: {float(endpoint_margin):.15g}")
    print("all 11 paired offsets satisfy c_(2k+2)(0)-c_(2k+1)(0)<0")
    print("Conclusion: by continuity, an admissible family exists for all sufficiently small eps>0.")

if __name__=="__main__":
    main()
