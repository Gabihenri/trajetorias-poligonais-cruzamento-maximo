#!/usr/bin/env python3
"""Independent rational-interval certificate for the M17 support construction.
Standard library only. No floating-point sign decisions.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial

M=17
C=[F(x) for x in ("0","-2","-0.499840","-1.214752","2","0.772553","2","0.499840","2","-2","-0.499840","-2","-1.051188","-2","-0.499840","-2","2")]

def atan_bounds(q,n):
    s=sum((F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n)),F(0))
    u=F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(s,s+u),max(s,s+u)
a5,a239=atan_bounds(5,80),atan_bounds(239,20)
PI=(16*a5[0]-4*a239[1],16*a5[1]-4*a239[0])

def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    z=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(z),max(z)
def div(a,b):
    assert not b[0]<=0<=b[1]
    return mul(a,(1/b[1],1/b[0]))
def taylor(x,kind,n=20):
    s=F(0)
    for k in range(n):
        p=2*k+1 if kind=="sin" else 2*k
        s+=F((-1)**k)*x**p/factorial(p)
    p=2*n+1 if kind=="sin" else 2*n
    u=x**p/factorial(p)
    return min(s,s+F((-1)**n)*u),max(s,s+F((-1)**n)*u)
@lru_cache(None)
def trig(k,kind):
    k%=36
    if kind=="sin":
        if k>18:
            z=trig(36-k,"sin"); return -z[1],-z[0]
        if k>9: return trig(18-k,"sin")
        xl,xh=F(k,18)*PI[0],F(k,18)*PI[1]
        return taylor(xl,"sin")[0],taylor(xh,"sin")[1]
    if k>18: return trig(36-k,"cos")
    if k>9:
        z=trig(18-k,"cos"); return -z[1],-z[0]
    xl,xh=F(k,18)*PI[0],F(k,18)*PI[1]
    return taylor(xh,"cos")[0],taylor(xl,"cos")[1]
def cross(i,j):
    num=sub(mul((C[i],C[i]),trig(j-i,"cos")),(C[j],C[j]))
    return div(num,trig(j-i,"sin"))
def determinant(i,j,k):
    return add(add(mul((C[i],C[i]),trig(k-j,"sin")),
                   mul((C[j],C[j]),trig(i-k,"sin"))),
               mul((C[k],C[k]),trig(j-i,"sin")))
def main():
    ds=[determinant(*q) for q in combinations(range(M),3)]
    assert len(ds)==680 and all(x[0]>0 or x[1]<0 for x in ds)
    orders=[]
    for i in range(1,M-1):
        left,right=cross(i,i-1),cross(i,i+1)
        for j in range(M):
            if abs(i-j)>=2:
                x=cross(i,j)
                orders.append(mul(sub(x,left),sub(x,right)))
    assert len(orders)==210 and all(x[1]<0 for x in orders)
    checks=[]
    lv,rv=cross(0,1),cross(16,15)
    checks.extend([sub(lv,(F(-10),F(-10))),sub((F(10),F(10)),rv)])
    for x in (cross(0,j) for j in range(2,M)):
        checks.extend([sub(x,(F(-10),F(-10))),sub(lv,x)])
    for x in (cross(16,j) for j in range(15)):
        checks.extend([sub(x,rv),sub((F(10),F(10)),x)])
    assert len(checks)==62 and all(x[0]>0 for x in checks)
    print("M17 rational interval certificate: PASS")
    print("triple determinants: 680/680")
    print("interior orderings: 210/210")
    print("endpoint inequalities: 62/62")
    print("minimum determinant margin:",float(min(min(abs(x[0]),abs(x[1])) for x in ds)))
    print("minimum ordering margin:",float(min(-x[1] for x in orders)))
    print("minimum endpoint margin:",float(min(x[0] for x in checks)))
    print("pi interval width:",float(PI[1]-PI[0]))
if __name__=="__main__": main()
