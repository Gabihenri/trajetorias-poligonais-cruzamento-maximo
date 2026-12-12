#!/usr/bin/env python3
"""Certificacao exata da construcao de 17 segmentos.

Requer SymPy. Os offsets decimais abaixo sao racionais exatos, nao floats.
Verifica:
  * as 210 condicoes de ordem nos suportes interiores;
  * os 680 determinantes de triplas de suportes (nao concorrencia tripla);
  * os limites dos cruzamentos nos dois suportes extremos.

A certificacao usa sinais de expressoes algebricas em Q(sin(pi/18),cos(pi/18)).
"""
from itertools import combinations
import sympy as sp

M = 17
pi = sp.pi
theta = [k*pi/18 for k in range(M)]
c = [sp.Rational(x) for x in (
    "0", "-2", "-0.499840", "-1.214752", "2",
    "0.772553", "2", "0.499840", "2", "-2",
    "-0.499840", "-2", "-1.051188", "-2",
    "-0.499840", "-2", "2",
)]

def t(i, j):
    """Parametro da interseccao L_i cap L_j em X_i(t)=c_i*n_i+t*d_i."""
    return (c[i]*sp.cos(theta[j]-theta[i])-c[j]) / sp.sin(theta[j]-theta[i])

def exact_sign(expr):
    # SymPy trabalha com numeros algebricos exatos; nsimplify/float nao sao usados.
    return sp.sign(sp.trigsimp(sp.expand_trig(expr)))

def line_row(i):
    return [-sp.sin(theta[i]), sp.cos(theta[i]), -c[i]]

# 1. Cada cruzamento nao consecutivo em um suporte interior fica entre
#    as duas interseccoes consecutivas que definem o segmento.
ordering_checks = 0
for i in range(1, M-1):
    left, right = t(i, i-1), t(i, i+1)
    if sp.N(left, 40) < sp.N(right, 40):
        lo, hi = left, right
    else:
        lo, hi = right, left
    for j in range(M):
        if abs(i-j) >= 2:
            assert exact_sign(t(i,j)-lo) == 1, (i+1, j+1, "lower")
            assert exact_sign(hi-t(i,j)) == 1, (i+1, j+1, "upper")
            ordering_checks += 1
assert ordering_checks == 210

# 2. Nenhuma tripla de suportes e concorrente.
triple_checks = 0
for tri in combinations(range(M), 3):
    mat = sp.Matrix([line_row(i) for i in tri])
    det = sp.trigsimp(sp.expand_trig(mat.det()))
    assert exact_sign(det) != 0, tuple(i+1 for i in tri)
    triple_checks += 1
assert triple_checks == 680

# 3. Segmentos extremos: P0 em L1 com parametro -10 e P17 em L17
#    com parametro +10. Todos os cruzamentos requeridos ficam entre
#    esses extremos e os vertices P1=L1 cap L2, P16=L16 cap L17.
left_vertex = t(0, 1)
right_vertex = t(16, 15)
left_crossings = [t(0,j) for j in range(2, M)]
right_crossings = [t(16,j) for j in range(0, 15)]
assert exact_sign(left_vertex - sp.Integer(-10)) == 1
assert exact_sign(sp.Integer(10) - right_vertex) == 1
for x in left_crossings:
    assert exact_sign(x - sp.Integer(-10)) == 1
    assert exact_sign(left_vertex - x) == 1
for x in right_crossings:
    assert exact_sign(x - right_vertex) == 1
    assert exact_sign(sp.Integer(10) - x) == 1

print("OK: 210/210 ordenacoes interiores")
print("OK: 680/680 determinantes de triplas nao nulos")
print("OK: 30/30 cruzamentos nos suportes extremos dentro dos segmentos")
print("Offsets racionais exatos:", c)
