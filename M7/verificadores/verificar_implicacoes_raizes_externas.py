#!/usr/bin/env python3
"""Auditoria exata das novas implicações de sinais externos para M=7."""
from itertools import product
import sympy as sp

p, q, r, v, h, a = sp.symbols("p q r v h a", real=True)

T147 = v*h/q
T247 = 1 + (v-p)*(h-1)/(q-p)
T157 = a*v/r
T257 = 1 + (v-p)*(a-1)/(r-p)

assert sp.factor(
    T147-T247 - (v-q)*(q-h*p)/(q*(q-p))
) == 0
assert sp.factor(
    T157-T257 - (v-r)*(r-a*p)/(r*(r-p))
) == 0

# Ordem dos dez sinais externos:
# 135,136,137,146,147,157,246,247,257,357.
triples = (135,136,137,146,147,157,246,247,257,357)
all_patterns = list(product((-1, 1), repeat=10))

def allowed(sig):
    d = dict(zip(triples, sig))
    # Implicações previamente provadas:
    if d[136] == 1 and (d[135] != 1 or d[146] != 1):
        return False
    if d[246] == 1 and d[146] != 1:
        return False
    # Novas implicações por ordenação estrita de raízes:
    if d[247] == 1 and d[147] != 1:
        return False
    if d[257] == 1 and d[157] != 1:
        return False
    return True

survivors = [x for x in all_patterns if allowed(x)]
assert len(all_patterns) == 1024
assert len(survivors) == 288

print("Identidade T147-T247: OK")
print("Identidade T157-T257: OK")
print("Implicações de sinais aplicadas: 4")
print(f"Assinaturas iniciais: {len(all_patterns)}")
print(f"Assinaturas que sobrevivem às implicações: {len(survivors)}")
print("Redução combinatória: 1024 -> 288")
print("Escopo: teto necessário; não decide viabilidade semialgébrica.")
