#!/usr/bin/env python3
"""M18 rational-interval certificate; standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

N=18
C=[F(x) for x in ("0","-3","2.385501","-2.296713","2.375440","-1.423845","2.002497","-1.011884","2.767877","-1.081527","1.642275","-1.571453","1.970753","-1.353429","1.799922","-1.167768","3","0")]
LEFT=F(-10)
RIGHT=F(20)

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
    assert not b[0]<=0<=b[1],("division interval contains zero",b)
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
    k%=36
    if kind=="sin":
        if k>18:
            z=trig(36-k,kind); return -z[1],-z[0]
        if k>9: return trig(18-k,kind)
        return taylor(F(k,18)*PI[0],kind)[0],taylor(F(k,18)*PI[1],kind)[1]
    if k>18: return trig(36-k,kind)
    if k>9:
        z=trig(18-k,kind); return -z[1],-z[0]
    return taylor(F(k,18)*PI[1],kind)[0],taylor(F(k,18)*PI[0],kind)[1]
def crossing(i,j):
    numerator=sub(mul((C[i],C[i]),trig(j-i,"cos")),(C[j],C[j]))
    return div(numerator,trig(j-i,"sin"))
def determinant(i,j,k):
    return add(add(mul((C[i],C[i]),trig(k-j,"sin")),
                   mul((C[j],C[j]),trig(i-k,"sin"))),
               mul((C[k],C[k]),trig(j-i,"sin")))
def main():
    dets=[determinant(*q) for q in combinations(range(N),3)]
    assert len(dets)==816
    assert all(x[0]>0 or x[1]<0 for x in dets)
    order_margins=[]
    for i in range(1,N-1):
        a,b=crossing(i,i-1),crossing(i,i+1)
        if a[1]<b[0]: lo,hi=a,b
        elif b[1]<a[0]: lo,hi=b,a
        else: raise AssertionError(("adjacent vertices unordered",i))
        for j in range(N):
            if abs(i-j)>=2:
                x=crossing(i,j)
                order_margins.extend((sub(x,lo),sub(hi,x)))
    assert len(order_margins)==480
    assert all(x[0]>0 for x in order_margins)
    endpoint_margins=[]
    for j in range(1,N):
        x=crossing(0,j)
        endpoint_margins.append(sub(x,(LEFT,LEFT)))
    for j in range(N-1):
        x=crossing(N-1,j)
        endpoint_margins.append(sub((RIGHT,RIGHT),x))
    assert len(endpoint_margins)==34
    assert all(x[0]>0 for x in endpoint_margins)
    print("M18 rational interval certificate: PASS")
    print("triple determinants: 816/816")
    print("interior ordering inequalities: 480/480 (240 crossings between endpoints)")
    print("finite endpoint inequalities: 34/34")
    print("minimum determinant margin:",float(min(min(abs(x[0]),abs(x[1])) for x in dets)))
    print("minimum ordering margin:",float(min(x[0] for x in order_margins)))
    print("minimum endpoint margin:",float(min(x[0] for x in endpoint_margins)))
    print("endpoint parameters:",LEFT,RIGHT)
if __name__=="__main__": main()
