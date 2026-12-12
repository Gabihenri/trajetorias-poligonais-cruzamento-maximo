#!/usr/bin/env python3
"""Auditoria M15 com aritmética simbólica SymPy. Executar: python M15/verificadores/verificar_M15.py"""
import itertools
import sympy as sp

M = 15
theta = [sp.Rational(i, 16) * sp.pi for i in range(M)]
c = [
    sp.Rational(0), sp.Rational(31447069,100000000),
    sp.Rational(1850711,50000000), sp.Rational(33996653,100000000),
    sp.Rational(5001189,100000000), sp.Rational(33996653,100000000),
    sp.Rational(311237,10000000), sp.Rational(31447069,100000000),
    sp.Rational(0), sp.Rational(87161,312500),
    sp.Rational(-3862091,100000000), sp.Rational(4774261,20000000),
    sp.Rational(-1577187,20000000), sp.Rational(9421499,50000000),
    sp.Rational(-1338041,10000000)
]
bits = [0,1]*6 + [0]

def t(i,j):
    d = theta[j]-theta[i]
    return (c[i]*sp.cos(d)-c[j])/sp.sin(d)

def positive(expr, label):
    expr = sp.trigsimp(sp.expand_trig(expr))
    if expr.is_positive is not True:
        raise AssertionError(f"{label}: sinal não certificado; is_positive={expr.is_positive}; valor={sp.N(expr,40)}")

def nonzero(expr, label):
    expr = sp.trigsimp(sp.expand_trig(expr))
    if expr.is_zero is not False:
        raise AssertionError(f"{label}: não nulidade não certificada; is_zero={expr.is_zero}; valor={sp.N(expr,40)}")

nineq=0
for i in range(1,M-1):
    for j in range(M):
        if j in (i-1,i,i+1): continue
        tij,tl,tr=t(i,j),t(i,i-1),t(i,i+1)
        pair=(tij-tl,tr-tij) if bits[i-1]==0 else (tl-tij,tij-tr)
        for k,e in enumerate(pair):
            positive(e,f"reta interna {i+1}, cruzamento {j+1}, desigualdade {k+1}")
            nineq+=1
for j in range(2,M):
    positive(t(0,j)-t(0,1),f"extremo esquerdo, cruzamento {j+1}")
    nineq+=1
for j in range(M-2):
    positive(t(M-1,M-2)-t(M-1,j),f"extremo direito, cruzamento {j+1}")
    nineq+=1

ndet=0
for i,j,k in itertools.combinations(range(M),3):
    mat=sp.Matrix([[-sp.sin(theta[q]),sp.cos(theta[q]),-c[q]] for q in (i,j,k)])
    nonzero(mat.det(),f"trinca {(i+1,j+1,k+1)}")
    ndet+=1
assert nineq==338, nineq
assert ndet==455, ndet
print(f"PASSOU: {nineq}/338 desigualdades estritas e {ndet}/455 determinantes não nulos.")
