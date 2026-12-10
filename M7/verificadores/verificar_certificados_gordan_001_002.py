#!/usr/bin/env python3
"""Verifica dois certificados racionais exatos de Gordan para M=7."""
from fractions import Fraction as F
from itertools import product


def x_coefficients(i, j, t):
    row = [F(0) for _ in range(7)]
    row[i - 1] = 1 / (t[i] - t[j])
    row[j - 1] = -1 / (t[i] - t[j])
    return row


def subtract(a, b):
    return [x - y for x, y in zip(a, b)]


def matrix_for(bits):
    t = [None] + [F(i - 1) for i in range(1, 8)]
    rows = []
    for i, bit in zip(range(2, 7), bits):
        low, high = ((i - 1, i + 1) if bit == 0 else (i + 1, i - 1))
        for j in range(1, 8):
            if j in (i - 1, i, i + 1):
                continue
            rows.append(subtract(x_coefficients(i, j, t),
                                 x_coefficients(i, low, t)))
            rows.append(subtract(x_coefficients(i, high, t),
                                 x_coefficients(i, j, t)))
    assert len(rows) == 40
    return rows


def verify(bits, support, weights):
    A = matrix_for(bits)
    assert len(support) == len(weights)
    assert all(w > 0 for w in weights)
    assert sum(weights, F(0)) == 1
    result = [
        sum((weights[k] * A[row][col]
             for k, row in enumerate(support)), F(0))
        for col in range(7)
    ]
    assert result == [F(0)] * 7
    print(f"Orientação {bits}: certificado OK; suporte={support}; pesos={weights}")


def main():
    verify((0, 0, 0, 0, 0),
           (7, 8, 15, 17, 25, 39),
           (F(20,87), F(16,87), F(16,87), F(5,29), F(4,29), F(8,87)))
    verify((0, 0, 0, 0, 1),
           (0, 10, 22, 23, 24),
           (F(1,11), F(3,22), F(9,44), F(9,44), F(4,11)))
    print("Dois sistemas estritos Az>0 foram excluídos por certificados exatos.")


if __name__ == "__main__":
    main()
