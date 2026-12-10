#!/usr/bin/env python3
"""Triagem LP de estabilidade em inclinações crescentes para M=7.

Não é prova universal: testa, com HiGHS, sistemas excluídos em t=(0,...,6)
contra uma amostra determinística de sequências crescentes geradas por gaps
positivos. Cada LP impõe margem 1 às 50 desigualdades homogêneas.
"""
from itertools import product
import argparse
import numpy as np
from scipy.optimize import linprog

KEYS=(135,136,137,146,147,157,246,247,257,357)
BITS=("01010","10101")

def allowed(sig):
 d=dict(zip(KEYS,sig))
 return not ((d[136]==1 and (d[135]!=1 or d[146]!=1)) or
 (d[246]==1 and d[146]!=1) or (d[247]==1 and d[147]!=1) or
 (d[257]==1 and d[157]!=1) or (d[135]==-1 and d[157]==1 and d[357]!=1) or
 (d[135]==1 and d[357]==1 and d[157]!=1) or
 (d[146]==1 and d[147]!=1) or (d[246]==1 and d[247]!=1))

def symmetry(sig):
 d=dict(zip(KEYS,sig))
 mp={135:357,357:135,136:257,257:136,137:157,157:137,
     146:247,247:146,147:147,246:246}
 return tuple(d[mp[k]] for k in KEYS)

def matrix(t,sig,bits):
 t=np.asarray(t,dtype=float)
 def xrow(i,j):
  r=np.zeros(7); r[i]=1/(t[i]-t[j]); r[j]=-1/(t[i]-t[j]); return r
 rows=[]
 for i,bit in zip(range(1,6),bits):
  lo,hi=((i-1,i+1) if bit=="0" else (i+1,i-1))
  for j in range(7):
   if j in (i-1,i,i+1): continue
   rows.extend((xrow(i,j)-xrow(i,lo),xrow(i,hi)-xrow(i,j)))
 for code,sgn in zip(KEYS,sig):
  i,j,k=(int(c)-1 for c in str(code))
  r=np.zeros(7)
  r[i]=t[j]-t[k]; r[j]=t[k]-t[i]; r[k]=t[i]-t[j]
  rows.append(sgn*r)
 A=np.asarray(rows)
 assert A.shape==(50,7)
 return A

def feasible(t,sig,bits):
 A=matrix(t,sig,bits)
 return linprog(np.zeros(7),A_ub=-A,b_ub=-np.ones(50),
                bounds=[(None,None)]*7,method="highs").success

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--trials",type=int,default=30)
 ap.add_argument("--seed",type=int,default=20261210)
 ap.add_argument("--gap-min",type=float,default=.2)
 ap.add_argument("--gap-max",type=float,default=5.0)
 args=ap.parse_args()
 base={s for s in product((-1,1),repeat=10) if allowed(s)}
 universe=base|{symmetry(s) for s in base}
 t0=np.arange(7,dtype=float)
 excluded=[(s,b) for s in universe for b in BITS if not feasible(t0,s,b)]
 rng=np.random.default_rng(args.seed)
 counterexamples=[]
 lp_count=0
 for sig,bits in excluded:
  for trial in range(args.trials):
   gaps=rng.uniform(args.gap_min,args.gap_max,6)
   t=np.r_[0,np.cumsum(gaps)]
   lp_count+=1
   if feasible(t,sig,bits):
    counterexamples.append({"signature":"".join("+" if x>0 else "-" for x in sig),
      "bits":bits,"trial":trial,"t":t.tolist()})
    break
 print(f"patterns={len(universe)}")
 print(f"fixed_t_excluded_pairs={len(excluded)}")
 print(f"random_increasing_sequences_per_pair={args.trials}")
 print(f"variable_t_LPs={lp_count}")
 print(f"counterexamples={len(counterexamples)}")
 for item in counterexamples: print(item)

if __name__=="__main__": main()
