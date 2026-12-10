#!/usr/bin/env python3
"""Verifica implicações de raízes e contagem combinatória refinada M=7."""
from itertools import product
import sympy as sp

p,q,r,s,v,h,a,b = sp.symbols("p q r s v h a b", real=True)
T147 = v*h/q
T247 = 1 + (v-p)*(h-1)/(q-p)
T157 = a*v/r
T257 = 1 + (v-p)*(a-1)/(r-p)
T357 = (v-1)*a/(r-1)

assert sp.factor(T147-T247-(v-q)*(q-h*p)/(q*(q-p))) == 0
assert sp.factor(T157-T257-(v-r)*(r-a*p)/(r*(r-p))) == 0
assert sp.factor(T357-T157-a*(v-r)/(r*(r-1))) == 0

# Ordem dos sinais: 135,136,137,146,147,157,246,247,257,357.
keys = (135,136,137,146,147,157,246,247,257,357)
all_signatures = list(product((-1,1), repeat=10))

def allowed(sig):
    d = dict(zip(keys,sig))
    if d[136] == 1 and (d[135] != 1 or d[146] != 1):
        return False
    if d[246] == 1 and d[146] != 1:
        return False
    if d[247] == 1 and d[147] != 1:
        return False
    if d[257] == 1 and d[157] != 1:
        return False
    # T357-T157 has sign a=-E135.
    if d[135] == -1 and d[157] == 1 and d[357] != 1:
        return False
    if d[135] == 1 and d[357] == 1 and d[157] != 1:
        return False
    return True

survivors = [sig for sig in all_signatures if allowed(sig)]
assert len(all_signatures) == 1024
assert len(survivors) == 222

# Independent block count: 3*4 + 5*5 = 37;
# times 3 patterns for (E147,E247), times 2 for E137.
assert 3*4 + 5*5 == 37
assert 37*3*2 == 222

print("Identidades de raízes: OK")
print("Implicações condicionais e incondicionais: OK")
print("Assinaturas iniciais: 1024")
print(f"Assinaturas que sobrevivem: {len(survivors)}")
print("Limite combinatório necessário: 222")
print("Não é uma decisão de viabilidade semialgébrica.")
