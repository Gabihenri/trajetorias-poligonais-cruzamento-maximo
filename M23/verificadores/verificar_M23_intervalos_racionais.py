#!/usr/bin/env python3
"""Certificado racional intervalar para uma realização candidata M=23."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

N = 23
DEN = 24
LEFT, RIGHT = F(-30), F(30)
C_TEXT = [
    "3.00377191", "-3.00396315", "3.01921268", "-2.99685300",
    "2.98392992", "-2.98915215", "3.03912000", "-2.97158757",
    "2.97888794", "-3.03796264", "2.98130177", "-2.99876022",
    "2.93024908", "-3.00656375", "2.96262267", "-3.02196802",
    "2.98367223", "-3.00948900", "3.01234892", "-2.96872460",
    "2.99614396", "-2.95900610", "2.98004416",
]
C = [F(x) for x in C_TEXT]

def atan_bounds(q, n):
    s = sum((F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), F(0))
    u = F((-1)**n, (2*n+1)*q**(2*n+1))
    return min(s, s+u), max(s, s+u)

a5, a239 = atan_bounds(5, 50), atan_bounds(239, 20)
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

def taylor(x,kind,n=12):
    s=F(0)
    for k in range(n):
        p=2*k+(1 if kind=="sin" else 0)
        s+=F((-1)**k)*x**p/factorial(p)
    p=2*n+(1 if kind=="sin" else 0)
    u=x**p/factorial(p)
    return min(s,s+F((-1)**n)*u),max(s,s+F((-1)**n)*u)

TRIG={}
for k in range(-22,23):
    a=k%(2*DEN)
    sin_sign=1
    if a>DEN:
        sin_sign=-1
        a=2*DEN-a
    cos_sign=1
    if 2*a>DEN:
        a=DEN-a
        cos_sign=-1
    if a==0:
        si=(F(0),F(0)); co=(F(1),F(1))
    elif 2*a==DEN:
        si=(F(1),F(1)); co=(F(0),F(0))
    else:
        xl,xh=F(a,DEN)*PI[0],F(a,DEN)*PI[1]
        si=(taylor(xl,"sin")[0],taylor(xh,"sin")[1])
        yl,yh=PI[0]/2-xh,PI[1]/2-xl
        co=(taylor(yl,"sin")[0],taylor(yh,"sin")[1])
    if sin_sign<0: si=(-si[1],-si[0])
    if cos_sign<0: co=(-co[1],-co[0])
    TRIG[k]=(si,co)

def trig(k,kind): return TRIG[k][0 if kind=="sin" else 1]

@lru_cache(None)
def crossing(i,j):
    d=j-i
    numerator=sub(mul((C[i],C[i]),trig(d,"cos")),(C[j],C[j]))
    return div(numerator,trig(d,"sin"))

def determinant(i,j,k):
    x=mul((C[i],C[i]),trig(k-j,"sin"))
    y=mul((C[j],C[j]),trig(i-k,"sin"))
    z=mul((C[k],C[k]),trig(j-i,"sin"))
    return add(add(x,y),z)

def positive(I): return I[0]>0
def excludes_zero(I): return I[0]>0 or I[1]<0

def main():
    dets=[determinant(*q) for q in combinations(range(N),3)]
    assert len(dets)==1771
    assert all(excludes_zero(x) for x in dets)
    det_margin=min(min(abs(x[0]),abs(x[1])) for x in dets)

    ordering=[]
    for i in range(1,N-1):
        tl,tr=crossing(i,i-1),crossing(i,i+1)
        if tl[1] < tr[0]:
            lo,hi=tl,tr
        elif tr[1] < tl[0]:
            lo,hi=tr,tl
        else:
            raise AssertionError(("adjacent vertex intervals overlap",i,tl,tr))
        for j in range(N):
            if abs(j-i)>=2:
                x=crossing(i,j)
                ordering.extend((sub(x,lo),sub(hi,x)))
    assert len(ordering)==840
    assert all(positive(x) for x in ordering)
    order_margin=min(x[0] for x in ordering)

    left_vertex=crossing(0,1)
    right_vertex=crossing(N-1,N-2)
    endpoint=[]
    for j in range(2,N):
        x=crossing(0,j)
        endpoint.extend((sub(x,(LEFT,LEFT)),sub(left_vertex,x)))
    for j in range(N-2):
        x=crossing(N-1,j)
        endpoint.extend((sub(x,right_vertex),sub((RIGHT,RIGHT),x)))
    assert len(endpoint)==84
    assert all(positive(x) for x in endpoint)
    endpoint_margin=min(x[0] for x in endpoint)

    print("M23 rational interval certificate: PASS")
    print(f"triple determinants certified: {len(dets)}/1771")
    print(f"minimum determinant margin lower bound: {float(det_margin):.15g}")
    print(f"interior ordering inequalities certified: {len(ordering)}/840")
    print(f"minimum ordering margin lower bound: {float(order_margin):.15g}")
    print(f"finite endpoint inequalities certified: {len(endpoint)}/84")
    print(f"minimum endpoint margin lower bound: {float(endpoint_margin):.15g}")
    print("endpoint parameters: t=-30 and t=30")
    print("minimum nonconsecutive projective angle: pi/12")
    print("Conclusion: admissible realization; A_23 = sin(pi/12), maximum attained.")

if __name__=="__main__":
    main()
