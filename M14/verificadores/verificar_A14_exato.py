#!/usr/bin/env python3
"""Certificação exata da construção angular candidata para M=14.

Requer sympy. Não usa tolerâncias de ponto flutuante para os certificados.
"""
from itertools import combinations
import sympy as sp

M = 14
theta = [sp.Rational(i, 14) * sp.pi for i in range(M)]
c = [
    sp.Rational(0),
    sp.Rational(51756521, 100000000),
    sp.Rational(2034529, 20000000),
    sp.Rational(5824283, 12500000),
    sp.Rational(2108967, 25000000),
    sp.Rational(19440697, 50000000),
    sp.Rational(0),
    sp.Rational(14680837, 50000000),
    sp.Rational(-9724201, 100000000),
    sp.Rational(19920603, 100000000),
    sp.Rational(-2301091, 12500000),
    sp.Rational(124281, 1000000),
    sp.Rational(-5414339, 20000000),
    sp.Rational(8368147, 100000000),
]

# Para cada reta interna i=1,...,12:
# bit 0: t(i,i-1) < t(i,j) < t(i,i+1)
# bit 1: t(i,i-1) > t(i,j) > t(i,i+1)
pattern = (0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1)
left_side = 1
right_side = 1


def t(i, j):
    return sp.simplify(
        (c[i] * sp.cos(theta[j] - theta[i]) - c[j])
        / sp.sin(theta[j] - theta[i])
    )


def positive_exact(expr):
    expr = sp.trigsimp(sp.simplify(expr))
    verdict = expr.is_positive
    if verdict is not True:
        verdict = sp.ask(sp.Q.positive(expr))
    if verdict is not True:
        raise AssertionError(f"Sinal estrito não certificado: {expr}")
    return expr


incidence_checks = []
for i in range(1, M - 1):
    left, right = t(i, i - 1), t(i, i + 1)
    for j in range(M):
        if j in (i - 1, i, i + 1):
            continue
        x = t(i, j)
        if pattern[i - 1] == 0:
            incidence_checks.extend((x - left, right - x))
        else:
            incidence_checks.extend((left - x, x - right))

# Nas retas extremas, todos os cruzamentos requeridos ficam no mesmo
# semieixo a partir do vértice interno; o endpoint livre é prolongado.
for j in range(2, M):
    incidence_checks.append(
        t(0, j) - t(0, 1) if left_side == 1 else t(0, 1) - t(0, j)
    )
for j in range(0, M - 2):
    incidence_checks.append(
        t(M - 1, j) - t(M - 1, M - 2)
        if right_side == 1
        else t(M - 1, M - 2) - t(M - 1, j)
    )

for expr in incidence_checks:
    positive_exact(expr)

triple_determinants = []
for i, j, k in combinations(range(M), 3):
    mat = sp.Matrix([
        [-sp.sin(theta[q]), sp.cos(theta[q]), -c[q]]
        for q in (i, j, k)
    ])
    det = sp.trigsimp(sp.simplify(mat.det()))
    if det == 0:
        raise AssertionError(f"Concorrência tripla: {(i, j, k)}")
    if det.is_zero is not False:
        if sp.ask(sp.Q.zero(det)) is True:
            raise AssertionError(f"Concorrência tripla: {(i, j, k)}")
        # Redução trigonométrica algébrica exata deve decidir o caso.
        det = sp.simplify(sp.expand_trig(det))
        if det == 0 or det.is_zero is True:
            raise AssertionError(f"Concorrência tripla: {(i, j, k)}")
    triple_determinants.append(det)

assert len(incidence_checks) == 288
assert len(triple_determinants) == 364
print("OK: 288 desigualdades estritas positivas.")
print("OK: 364 determinantes de triplas não nulos.")
print("Offsets racionais; direções theta_i=(i-1)pi/14.")
