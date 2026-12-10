#!/usr/bin/env python3
"""Constrói deterministicamente uma realização inteira para qualquer M>=3.

Enumera grades racionais cada vez mais finas no cubo |eps_k|<1/4.
A prova de existência garante que uma grade eventualmente encontra uma
escolha que evita todas as degenerescências. Cada candidato é validado
com aritmética exata Fraction. O algoritmo é de busca, não uma fórmula
fechada nem uma garantia prática de tempo polinomial.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import product
import argparse
import json
from math import lcm


def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]


def intersection(a, b, c, d):
    r=(b[0]-a[0], b[1]-a[1])
    s=(d[0]-c[0], d[1]-c[1])
    q=(c[0]-a[0], c[1]-a[1])
    den=cross(r,s)
    if den == 0:
        return None
    t=Fraction(cross(q,s),den)
    u=Fraction(cross(q,r),den)
    if not (0 < t < 1 and 0 < u < 1):
        return None
    return (Fraction(a[0])+t*r[0], Fraction(a[1])+t*r[1])


def ranks(M):
    E=M//2+1
    return [i//2 if i%2==0 else E+i//2 for i in range(M+1)]


def valid(M, eps):
    y=[Fraction(k*k)+eps[k] for k in range(M+1)]
    if any(y[k+1]-2*y[k]+y[k-1] <= 0 for k in range(1,M)):
        return None
    C=[(Fraction(k),y[k]) for k in range(M+1)]
    R=ranks(M)
    P=[C[R[i]] for i in range(M+1)]
    pts=[]
    for i in range(M):
        for j in range(i+2,M):
            q=intersection(P[i],P[i+1],P[j],P[j+1])
            if q is None:
                return None
            pts.append(q)
    if len(pts) != (M-1)*(M-2)//2 or len(set(pts)) != len(pts):
        return None
    return P


def search(M, max_denominator=None):
    if M < 3:
        raise ValueError("M deve ser >=3")
    # A união das grades {a/n: |a/n|<1/4} é densa no cubo aberto.
    # A região admissível sem degenerescências é aberta e não vazia;
    # logo algum denominador n será bem-sucedido.
    n=5
    while max_denominator is None or n <= max_denominator:
        numerators=range(-(n-1)//4, (n-1)//4+1)
        vals=[Fraction(a,n) for a in numerators if abs(Fraction(a,n)) < Fraction(1,4)]
        for coeffs in product(vals, repeat=M+1):
            P=valid(M, coeffs)
            if P is not None:
                den=1
                for point in P:
                    den=lcm(den, point[0].denominator, point[1].denominator)
                integer_vertices=[[int(x*den),int(y*den)] for x,y in P]
                return {"M":M,"denominator_scale":den,
                        "epsilon":[str(x) for x in coeffs],
                        "vertices":integer_vertices,
                        "crossings":(M-1)*(M-2)//2,
                        "grid_denominator":n}
        n += 1
    raise RuntimeError("Nenhuma solução até max_denominator; aumente o limite.")


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("M",type=int)
    ap.add_argument("--max-denominator",type=int,default=None)
    args=ap.parse_args()
    print(json.dumps(search(args.M,args.max_denominator),indent=2))

if __name__=="__main__":
    main()
