#!/usr/bin/env python3
"""Regressão exata da identidade de resíduos usada no caso ímpar do teorema geral.

A prova universal está em TEOREMA_GERAL_VALOR_EXATO_A_M.md.
Este programa verifica a identidade inteira para n=2,...,10000;
não substitui a demonstração algébrica.
"""
for n in range(2, 10_001):
    D = 2*n
    for m in range(1, D-1):
        r = ((D+1)*m) % (2*D)
        if r > D:
            r -= 2*D
        if m == 1:
            expected = 1-D
        elif m % 2 == 0:
            expected = m
        else:
            expected = m-D
        assert r == expected, (n, m, r, expected)
        if m >= 2:
            assert abs(r) <= D-2, (n, m, r)

print("General odd-case residue identity: PASS")
print("n checked: 2..10000")
print("all adjacent residues are ±(2n-1)")
print("all nonconsecutive residues have absolute value <= 2n-2")


# Numerical regression of the even-family order inequalities at three
# interior perturbation ratios. This is a diagnostic only; the proof for
# every epsilon in (0,h) is the angular-order argument in Section 4.1.
import math

def check_even_sample(n: int, ratio: float) -> None:
    M = 2*n
    h = math.pi/n
    eps = ratio*h
    phi = []
    for i in range(M):
        k = i//2
        if i % 2 == 0:
            phi.append(math.pi/2 + k*h)
        else:
            phi.append(3*math.pi/2 + k*h + eps)

    R = 4/math.tan(h/2)

    def crossing_parameter(i: int, j: int) -> float:
        delta = (phi[j] - phi[i] + math.pi) % (2*math.pi) - math.pi
        return 3*math.tan(delta/2)

    for i in range(M):
        if i == 0:
            ends = [R, crossing_parameter(i, i+1)]
        elif i == M-1:
            ends = [crossing_parameter(i, i-1), -R]
        else:
            ends = [crossing_parameter(i, i-1), crossing_parameter(i, i+1)]
        lo, hi = sorted(ends)
        for j in range(M):
            if abs(i-j) >= 2:
                t = crossing_parameter(i, j)
                assert lo < t < hi, (n, ratio, i, j, t, lo, hi)

for n in range(2, 61):
    for ratio in (0.1, 0.5, 0.9):
        check_even_sample(n, ratio)

print("Even-family numerical order regression: PASS")
print("n checked: 2..60; epsilon/h checked: 0.1, 0.5, 0.9")
