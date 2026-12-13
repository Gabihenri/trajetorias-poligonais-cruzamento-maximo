#!/usr/bin/env python3
"""M20 rational interval certificate. Standard library only; no float sign tests."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

N=20
C=list(map(F,("0","-2.0002173","0.31148301","-1.9927603","0.29839817","-2.02791376","0.29105912","-1.99968357","0.3026742","-2.00485254","0.33445253","-1.99229475","0.51963967","-1.9566011","0.9074325","-1.11969173","1.85908737","-0.07660003","1.98449975","0.5")))
LEFT=F(-10)
RIGHT=F(15)

def atan_bounds(q,n):
    s=sum((F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n)),F(0))
    u=F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(s,s+u),max(s,s+u)
a5,a239=atan_bounds(5,100),atan_bounds(239,30)
PI=(16*a5[0]-4*a239[1],16*a5[1]-4*a239[0])

def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    z=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(z),max(z)
def div(a,b):
    assert not b[0]<=0<=b[1],("denominator interval contains zero",b)
    return mul(a,(1/b[1],1/b[0]))
def taylor(x,kind,n=24):
    s=F(0)
    for k in range(n):
        p=2*k+(1 if kind=="sin" else 0)
        s+=F((-1)**k)*x**p/factorial(p)
    p=2*n+(1 if kind=="sin" else 0)
    u=x**p/factorial(p)
    return min(s,s+F((-1)**n)*u),max(s,s+F((-1)**n)*u)
@lru_cache(None)
def trig(k,kind):
    k%=40
    if kind=="sin":
        if k>20:
            z=trig(40-k,kind); return -z[1],-z[0]
        if k>10: return trig(20-k,kind)
        return taylor(F(k,20)*PI[0],kind)[0],taylor(F(k,20)*PI[1],kind)[1]
    if k>20: return trig(40-k,kind)
    if k>10:
        z=trig(20-k,kind); return -z[1],-z[0]
    return taylor(F(k,20)*PI[1],kind)[0],taylor(F(k,20)*PI[0],kind)[1]
def crossing(i,j):
    num=sub(mul((C[i],C[i]),trig(j-i,"cos")),(C[j],C[j]))
    return div(num,trig(j-i,"sin"))
def determinant(i,j,k):
    return add(add(mul((C[i],C[i]),trig(k-j,"sin")),
                   mul((C[j],C[j]),trig(i-k,"sin"))),
               mul((C[k],C[k]),trig(j-i,"sin")))
def main():
    dets=[determinant(*q) for q in combinations(range(N),3)]
    assert len(dets)==1140 and all(x[0]>0 or x[1]<0 for x in dets)
    ordering=[]
    for i in range(1,N-1):
        a,b=crossing(i,i-1),crossing(i,i+1)
        if a[1]<b[0]: lo,hi=a,b
        elif b[1]<a[0]: lo,hi=b,a
        else: raise AssertionError(("adjacent vertices not ordered",i))
        for j in range(N):
            if abs(i-j)>=2:
                x=crossing(i,j)
                ordering.extend((sub(x,lo),sub(hi,x)))
    assert len(ordering)==612 and all(x[0]>0 for x in ordering)
    endpoints=[]
    for j in range(1,N):
        endpoints.append(sub(crossing(0,j),(LEFT,LEFT)))
    for j in range(N-1):
        endpoints.append(sub((RIGHT,RIGHT),crossing(N-1,j)))
    assert len(endpoints)==38 and all(x[0]>0 for x in endpoints)
    print("M20 rational interval certificate: PASS")
    print("triple determinants: 1140/1140")
    print("interior ordering inequalities: 612/612 (306 crossings)")
    print("finite endpoint inequalities: 38/38")
    print("minimum determinant margin:",float(min(min(abs(x[0]),abs(x[1])) for x in dets)))
    print("minimum ordering margin:",float(min(x[0] for x in ordering)))
    print("minimum endpoint margin:",float(min(x[0] for x in endpoints)))
    print("endpoint parameters:",LEFT,RIGHT)
if __name__=="__main__": main()
