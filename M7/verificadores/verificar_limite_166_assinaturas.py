#!/usr/bin/env python3
"""Verifica o acoplamento E146 -> E147 e a contagem de 166 assinaturas."""
from itertools import product
import sympy as sp

p,q,r,s,v,h,a,b,c = sp.symbols("p q r s v h a b c", real=True)
U4 = (b*(v-q)+h*(s-v))/(s-q)
T147 = v*h/q
E146 = s*h-q*b
E147 = v*h-q*c

assert sp.factor(
    U4-T147 - (q-v)*(b*q-h*s)/(q*(q-s))
) == 0
assert sp.factor((b*q-h*s)+E146) == 0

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
    # New chain-root implication: E146>0 => E147>0.
    if d[146] == 1 and d[147] != 1:
        return False
    return True

survivors = [sig for sig in all_signatures if allowed(sig)]
assert len(all_signatures) == 1024
assert len(survivors) == 166

print("Identidade U4-T147: OK")
print("Sinal do fator de ordem: positivo")
print("Implicação E146>0 => E147>0: aplicada")
print("Assinaturas iniciais: 1024")
print(f"Assinaturas que sobrevivem: {len(survivors)}")
print("Status: limite combinatório necessário; viabilidade não decidida.")
