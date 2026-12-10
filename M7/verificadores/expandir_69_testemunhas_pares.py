#!/usr/bin/env python3
"""Expande as 67 testemunhas racionais para os 69 pares assinatura-orientacao.
As duas assinaturas extremas admitem ambas as orientacoes: a transformacao
z -> -z troca todos os sinais externos e complementa os cinco bits internos.
Tudo e revalidado com Fraction antes de gravar o CSV de 69 linhas.
"""
import csv
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"67_testemunhas_t_crescente.csv"
TARGET=ROOT/"69_testemunhas_pares_t_crescente.csv"
KEYS=(135,136,137,146,147,157,246,247,257,357)
T=tuple(F(i) for i in range(7))

def xrow(i,j):
 r=[F(0)]*7; r[i]=1/(T[i]-T[j]); r[j]=-1/(T[i]-T[j]); return r

def interior(bits):
 out=[]
 for i,b in zip(range(1,6),bits):
  lo,hi=((i-1,i+1) if b=="0" else (i+1,i-1))
  for j in range(7):
   if j not in (i-1,i,i+1):
    a=xrow(i,j); c=xrow(i,lo); d=xrow(i,hi)
    out.extend([[u-v for u,v in zip(a,c)],[u-v for u,v in zip(d,a)]])
 return out

def determinant(p,i,j,k):
 ti,zi=p[i]; tj,zj=p[j]; tk,zk=p[k]
 return (tk-ti)*(zj-zi)-(tj-ti)*(zk-zi)

def validate(row):
 sig=row["signature"]; bits=row["bits"]
 z=[F(row[f"z{i}"]) for i in range(1,8)]
 assert len(sig)==10 and len(bits)==5
 vals=[sum(a*b for a,b in zip(r,z)) for r in interior(bits)]
 assert len(vals)==40 and min(vals)>0,(sig,bits,min(vals))
 p=list(zip(T,z))
 ds=[determinant(p,i,j,k) for i,j,k in combinations(range(7),3)]
 assert len(ds)==35 and all(ds)
 actual="".join("+" if determinant(p,*[int(c)-1 for c in str(key)])>0 else "-" for key in KEYS)
 assert actual==sig,(actual,sig)
 return min(vals),min(abs(x) for x in ds)

def main():
 with SOURCE.open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
 assert len(rows)==67
 out=list(rows)
 by={r["signature"]:r for r in rows}
 for sig in ("++++++++++","----------"):
  r=by[sig]
  new={"signature":"".join("-" if c=="+" else "+" for c in sig),
       "bits":"".join("1" if c=="0" else "0" for c in r["bits"])}
  for i in range(1,8): new[f"z{i}"]=str(-F(r[f"z{i}"]))
  out.append(new)
 assert len(out)==69
 seen=set()
 for r in out:
  key=(r["signature"],r["bits"])
  assert key not in seen,key
  seen.add(key)
  m,d=validate(r)
  r["min_interior_margin"]=str(m)
  r["min_abs_determinant"]=str(d)
 fields=["signature","bits"]+[f"z{i}" for i in range(1,8)]+["min_interior_margin","min_abs_determinant"]
 with TARGET.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(out)
 print("69 pares assinatura-orientacao distintos; todos validados exatamente.")
 print("Inclui 67 testemunhas de origem e 2 imagens adicionais por z -> -z.")
if __name__=="__main__": main()
