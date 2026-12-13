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
