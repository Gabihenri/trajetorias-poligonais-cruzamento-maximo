#!/usr/bin/env python3
"""Extrai certificados racionais de Gordan para sistemas LP inviaveis (M=7, t_i=i-1).

A classificacao inicial e numerica. Cada certificado aceito e depois conferido
com Fraction, sem ponto flutuante. O script reporta separadamente os casos
para os quais a racionalizacao nao produziu certificado exato.
"""
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.optimize import linprog

KEYS=(135,136,137,146,147,157,246,247,257,357)
BITS=((0,1,0,1,0),(1,0,1,0,1))
T=tuple(map(F,range(7)))

def allowed(sig):
 d=dict(zip(KEYS,sig))
 return not (
  (d[136]==1 and (d[135]!=1 or d[146]!=1)) or
  (d[246]==1 and d[146]!=1) or
  (d[247]==1 and d[147]!=1) or
  (d[257]==1 and d[157]!=1) or
  (d[135]==-1 and d[157]==1 and d[357]!=1) or
  (d[135]==1 and d[357]==1 and d[157]!=1) or
  (d[146]==1 and d[147]!=1) or
  (d[246]==1 and d[247]!=1))

def symmetry(sig):
 d=dict(zip(KEYS,sig))
 m={135:357,357:135,136:257,257:136,137:157,157:137,
    146:247,247:146,147:147,246:246}
 return tuple(d[m[k]] for k in KEYS)

def xrow(i,j):
 r=[F(0)]*7
 r[i]=1/(T[i]-T[j]); r[j]=-1/(T[i]-T[j])
 return r

def matrix(sig,bits):
 rows=[]
 for i,bit in zip(range(1,6),bits):
  lo,hi=((i-1,i+1) if bit==0 else (i+1,i-1))
  for j in range(7):
   if j in (i-1,i,i+1): continue
   a,b=xrow(i,j),xrow(i,lo)
   c,d=xrow(i,hi),xrow(i,j)
   rows.extend([[u-v for u,v in zip(a,b)],
                [u-v for u,v in zip(c,d)]])
 for code,sgn in zip(KEYS,sig):
  i,j,k=(int(c)-1 for c in str(code))
  r=[F(0)]*7
  r[i]=T[j]-T[k]; r[j]=T[k]-T[i]; r[k]=T[i]-T[j]
  rows.append([sgn*x for x in r])
 assert len(rows)==50
 return rows

def exact_certificate(A, lam):
 q=[F(float(x)).limit_denominator(10**6) for x in lam]
 total=sum(q)
 if total==0: return None
 q=[x/total for x in q]
 if any(x<0 for x in q): return None
 if any(sum(A[i][j]*q[i] for i in range(50))!=0 for j in range(7)):
  return None
 return q

def main():
 base=[s for s in product((-1,1),repeat=10) if allowed(s)]
 universe=set(base)|{symmetry(s) for s in base}
 numeric_infeasible=0
 exact=0
 unresolved=0
 for sig in sorted(universe):
  for bits in BITS:
   A=matrix(sig,bits)
   Af=np.array([[float(x) for x in row] for row in A])
   primal=linprog(np.zeros(7),A_ub=-Af,b_ub=-np.ones(50),
                  bounds=[(None,None)]*7,method="highs")
   if primal.success: continue
   numeric_infeasible+=1
   dual=linprog(np.zeros(50),
      A_eq=np.vstack([Af.T,np.ones(50)]),
      b_eq=np.r_[np.zeros(7),1],
      bounds=[(0,None)]*50,method="highs")
   cert=exact_certificate(A,dual.x) if dual.success else None
   if cert is None:
    unresolved+=1
    continue
   exact+=1
   support=[f"{i+1}:{v.numerator}/{v.denominator}" for i,v in enumerate(cert) if v]
   print("CERT", "".join("+" if x>0 else "-" for x in sig),
         "".join(map(str,bits)), ";".join(support))
 print(f"SUMMARY universe={len(universe)} numeric_infeasible={numeric_infeasible} exact_rational={exact} unresolved={unresolved}")

if __name__=="__main__":
 main()
