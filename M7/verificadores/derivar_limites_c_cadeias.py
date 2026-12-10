#!/usr/bin/env python3
"""Deriva exatamente os limites em c impostos pelos 25 termos das cadeias M=7."""
import sympy as sp
from itertools import combinations

p,q,r,s,v,h,a,b,c = sp.symbols("p q r s v h a b c", real=True)
Q={1:(0,0),2:(p,1),3:(1,0),4:(q,h),5:(r,a),6:(s,b),7:(v,c)}
def E(i,j,k):
    ti,zi=Q[i]; tj,zj=Q[j]; tk,zk=Q[k]
    return sp.factor((tk-ti)*(zj-zi)-(tj-ti)*(zk-zi))

chains={
"C1":[(1,2,3,1),(1,3,4,-1),(1,4,5,1),(1,5,6,-1),(1,6,7,1)],
"C2":[(1,2,4,1),(2,3,4,-1),(2,4,5,1),(2,5,6,-1),(2,6,7,1)],
"C3":[(1,2,5,1),(2,3,5,-1),(3,4,5,1),(3,5,6,-1),(3,6,7,1)],
"C4":[(1,2,6,1),(2,3,6,-1),(3,4,6,1),(4,5,6,-1),(4,6,7,1)],
"C5":[(1,2,7,1),(2,3,7,-1),(3,4,7,1),(4,5,7,-1),(5,6,7,1)],
}
# Under 0<p<1<q<r<s<v, each coefficient sign is fixed.
expected = {
 (1,6,7): ("upper", b*v/s),
 (2,6,7): ("upper", (b*(v-p)+s-v)/(s-p)),
 (3,6,7): ("upper", b*(v-1)/(s-1)),
 (4,6,7): ("upper", (b*(v-q)+h*(s-v))/(s-q)),
 (1,2,7): ("upper", v/p),
 (2,3,7): ("lower", -(v-1)/(1-p)),
 (3,4,7): ("upper", h*(v-1)/(q-1)),
 (4,5,7): ("lower", (a*(v-q)+h*(r-v))/(r-q)),
 (5,6,7): ("upper", (a*(s-v)+b*(v-r))/(s-r)),
}

seen={}
for name, entries in chains.items():
    for i,j,k,sign in entries:
        expr=sp.factor(sign*E(i,j,k))
        coeff=sp.factor(sp.diff(expr,c))
        if coeff != 0:
            root=sp.factor(- (expr-coeff*c)/coeff)
            seen[(i,j,k)] = (coeff, root)

assert set(seen)==set(expected), (set(seen),set(expected))
for triple,(direction,bound) in expected.items():
    coeff,root=seen[triple]
    assert sp.factor(root-bound)==0, (triple,root,bound)
    if triple==(1,6,7): assert sp.factor(coeff+s)==0
    if triple==(2,6,7): assert sp.factor(coeff-(p-s))==0
    if triple==(3,6,7): assert sp.factor(coeff-(1-s))==0
    if triple==(4,6,7): assert sp.factor(coeff-(q-s))==0
    if triple==(1,2,7): assert sp.factor(coeff+p)==0
    if triple==(2,3,7): assert sp.factor(coeff-(1-p))==0
    if triple==(3,4,7): assert sp.factor(coeff-(1-q))==0
    if triple==(4,5,7): assert sp.factor(coeff-(r-q))==0
    if triple==(5,6,7): assert sp.factor(coeff-(r-s))==0

print("OK: 25 termos das cadeias analisados.")
print("OK: 9 termos dependem de c; os outros 16 são independentes de c.")
print("OK: os nove pontos-limite foram conferidos por identidade simbólica.")
for triple,(direction,bound) in expected.items():
    print(f"E{triple}: c {direction} {sp.factor(bound)}")
