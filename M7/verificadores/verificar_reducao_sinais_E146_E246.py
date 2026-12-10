#!/usr/bin/env python3
"""Verifica a redução necessária dos sinais externos E135,E136,E146,E246 (M=7)."""
from itertools import product
import sympy as sp

p, q, r, s, h, a, b = sp.symbols("p q r s h a b", real=True)
T146 = h*s/q
T246 = (h*(s-p) - (s-q))/(q-p)
E146 = h*s - q*b
E246 = h*(s-p) - b*(q-p) - (s-q)
C356 = b*(r-1) - a*(s-1)

# Identidades exatas.
assert sp.factor(E146 - q*(T146-b)) == 0
assert sp.factor(E246 - (q-p)*(T246-b)) == 0
assert sp.factor(
    T146-T246 - (s-q)*(q-h*p)/(q*(q-p))
) == 0

# Enumera os 16 padrões dos quatro sinais, na ordem:
# (sgn E135, sgn E136, sgn E146, sgn E246).
all_patterns = list(product((-1, 1), repeat=4))
survivors = []
for e135, e136, e146, e246 in all_patterns:
    # Lema 1: E246>0 implica E146>0.
    if e246 == 1 and e146 == -1:
        continue
    # Lema 2: E136>0 implica E135>0 e E146>0.
    if e136 == 1 and (e135 != 1 or e146 != 1):
        continue
    survivors.append((e135, e136, e146, e246))

assert len(all_patterns) == 16
assert len(survivors) == 8
assert sum(1 for x in survivors if x[1] == 1) == 2
assert sum(1 for x in survivors if x[1] == -1) == 6

print("Identidades simbólicas: OK")
print(f"Padrões dos quatro sinais: {len(all_patterns)}")
print(f"Padrões que sobrevivem às implicações necessárias: {len(survivors)}")
print(f"Limite para as 10 assinaturas externas: {len(survivors)} * 2^6 = {len(survivors)*64}")
print("Status: limite superior necessário; viabilidade das assinaturas não decidida.")
