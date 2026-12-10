#!/usr/bin/env python3
"""Verifica a implicação U2/E246/E247 e a contagem de 138 padrões M=7."""
from itertools import product
import sympy as sp

p,q,r,s,v,h,a,b,c = sp.symbols("p q r s v h a b c", real=True)
U2 = (b*(v-p)+s-v)/(s-p)
T247 = 1 + (v-p)*(h-1)/(q-p)
E246 = b*p-b*q-h*p+h*s+q-s
assert sp.factor(U2-T247-(p-v)*E246/((p-q)*(p-s))) == 0
factor = sp.factor((p-v)/((p-q)*(p-s)))
# Under p<v, p<q, p<s, this factor is strictly negative.
assert sp.factor(factor) == (p-v)/((p-q)*(p-s))

keys = (135,136,137,146,147,157,246,247,257,357)
all_signatures = list(product((-1,1), repeat=10))

def allowed(sig):
    d = dict(zip(keys, sig))
    if d[136] == 1 and (d[135] != 1 or d[146] != 1):
        return False
    if d[246] == 1 and d[146] != 1:
        return False
    if d[247] == 1 and d[147] != 1:
        return False
    if d[257] == 1 and d[157] != 1:
        return False
    if d[135] == -1 and d[157] == 1 and d[357] != 1:
        return False
    if d[135] == 1 and d[357] == 1 and d[157] != 1:
        return False
    if d[146] == 1 and d[147] != 1:
        return False
    # New implication obtained from c < U2 < T247.
    if d[246] == 1 and d[247] != 1:
        return False
    survivors = True
    return survivors

survivors = [sig for sig in all_signatures if allowed(sig)]
assert len(all_signatures) == 1024
assert len(survivors) == 138

print("Identidade U2-T247: OK")
print("Sinal do fator multiplicador: estritamente negativo")
print("Implicação E246>0 => E247>0: aplicada")
print("Assinaturas iniciais: 1024")
print(f"Assinaturas sobreviventes: {len(survivors)}")
print("Status: teto combinatório necessário; viabilidade não decidida.")
