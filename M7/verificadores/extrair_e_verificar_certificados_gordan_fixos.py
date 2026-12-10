#!/usr/bin/env python3
"""Extrai e verifica certificados racionais de Gordan para M=7, t_i=i-1.
Requer numpy e scipy para a extração; a validação final usa Fraction.
Gera M7/certificados_gordan_fixos_323.json (ou o caminho informado).
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, json
import numpy as np
from scipy.optimize import linprog

KEYS=(135,136,137,146,147,157,246,247,257,357)
BITS=("01010","10101")
T=tuple(map(F,range(7)))

def allowed(sig):
 d=dict(zip(KEYS,sig))
 return not ((d[136]==1 and (d[135]!=1 or d[146]!=1)) or
 (d[246]==1 and d[146]!=1) or (d[247]==1 and d[147]!=1) or
 (d[257]==1 and d[157]!=1) or (d[135]==-1 and d[157]==1 and d[357]!=1) or
 (d[135]==1 and d[357]==1 and d[157]!=1) or
 (d[146]==1 and d[147]!=1) or (d[246]==1 and d[247]!=1))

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
  lo,hi=((i-1,i+1) if bit=="0" else (i+1,i-1))
  for j in range(7):
   if j in (i-1,i,i+1): continue
   a,b=xrow(i,j),xrow(i,lo)
   c,d=xrow(i,hi),xrow(i,j)
   rows.extend([[u-v for u,v in zip(a,b)],[u-v for u,v in zip(c,d)]])
 for code,sgn in zip(KEYS,sig):
  i,j,k=(int(c)-1 for c in str(code))
  r=[F(0)]*7
  r[i]=T[j]-T[k]; r[j]=T[k]-T[i]; r[k]=T[i]-T[j]
  rows.append([sgn*x for x in r])
 assert len(rows)==50
 return rows

def rationalize(A, lam):
 q=[F(float(x)).limit_denominator(10**6) for x in lam]
 total=sum(q)
 if not total: return None
 q=[x/total for x in q]
 if any(x<0 for x in q): return None
 if any(sum(A[i][j]*q[i] for i in range(50)) for j in range(7)): return None
 return q

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--output",default=str(Path(__file__).resolve().parents[1]/"certificados_gordan_fixos_323.json"))
 args=ap.parse_args()
 base={s for s in product((-1,1),repeat=10) if allowed(s)}
 universe=base|{symmetry(s) for s in base}
 certs=[]; viable=0; infeasible=0
 for sig in sorted(universe):
  for bits in BITS:
   A=matrix(sig,bits)
   Af=np.array([[float(x) for x in row] for row in A])
   primal=linprog(np.zeros(7),A_ub=-Af,b_ub=-np.ones(50),
                  bounds=[(None,None)]*7,method="highs")
   if primal.success:
    viable+=1; continue
   infeasible+=1
   dual=linprog(np.zeros(50),A_eq=np.vstack([Af.T,np.ones(50)]),
                b_eq=np.r_[np.zeros(7),1],bounds=[(0,None)]*50,method="highs")
   cert=rationalize(A,dual.x) if dual.success else None
   if cert is None:
    raise RuntimeError(f"Sem certificado racional exato: {sig}, {bits}")
   certs.append({"signature":"".join("+" if x>0 else "-" for x in sig),
    "bits":bits,"lambda":[[i+1,x.numerator,x.denominator]
      for i,x in enumerate(cert) if x]})
 payload={"format":"gordan-certificates-v1","t":[0,1,2,3,4,5,6],
          "keys":list(KEYS),"systems":len(universe)*2,
          "certificate_count":len(certs),"certificates":certs}
 Path(args.output).write_text(json.dumps(payload,separators=(",",":"))+"\n",encoding="utf-8")
 # Recheck every saved vector independently with exact arithmetic.
 for item in certs:
  sig=tuple(1 if c=="+" else -1 for c in item["signature"])
  A=matrix(sig,item["bits"]); lam=[F(0)]*50
  for row,num,den in item["lambda"]: lam[row-1]=F(num,den)
  assert all(x>=0 for x in lam) and sum(lam)==1
  assert all(sum(A[i][j]*lam[i] for i in range(50))==0 for j in range(7))
 print(f"systems={len(universe)*2} numeric_viable={viable} numeric_infeasible={infeasible} exact_certificates={len(certs)}")

if __name__=="__main__": main()
