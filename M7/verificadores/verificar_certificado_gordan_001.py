#!/usr/bin/env python3
"""Verificação racional exata de um certificado de Gordan para M=7.

Caso: ordem crescente (1,2,3,4,5,6,7), orientação (0,0,0,0,0).
As 40 linhas de A são construídas diretamente a partir de
x_ij=(z_i-z_j)/(t_i-t_j), na mesma ordem do verificador das testemunhas.
"""
from fractions import Fraction as F


def x_coefficients(i, j, t):
    row = [F(0) for _ in range(7)]
    row[i - 1] = 1 / (t[i] - t[j])
    row[j - 1] = -1 / (t[i] - t[j])
    return row


def subtract_rows(a, b):
    return [x - y for x, y in zip(a, b)]


def build_matrix():
    t = [None] + [F(i - 1) for i in range(1, 8)]
    rows = []
    for i in range(2, 7):
        low, high = i - 1, i + 1
        for j in range(1, 8):
            if j in (i - 1, i, i + 1):
                continue
            xij = x_coefficients(i, j, t)
            xlow = x_coefficients(i, low, t)
            xhigh = x_coefficients(i, high, t)
            rows.append(subtract_rows(xij, xlow))
            rows.append(subtract_rows(xhigh, xij))
    assert len(rows) == 40
    return rows


def main():
    A = build_matrix()
    # Índices das linhas começam em zero.
    support = (7, 8, 15, 17, 25, 39)
    weights = (F(20, 87), F(16, 87), F(16, 87),
               F(5, 29), F(4, 29), F(8, 87))

    assert all(w > 0 for w in weights)
    assert sum(weights, F(0)) == 1

    dual_sum = [
        sum((weights[k] * A[row][column]
             for k, row in enumerate(support)), F(0))
        for column in range(7)
    ]
    assert dual_sum == [F(0)] * 7

    print("CERTIFICADO DE GORDAN: VALIDADO")
    print("Matriz: 40 x 7")
    print(f"Suporte (índices 0-based): {support}")
    print(f"Pesos: {weights}")
    print(f"Soma dos pesos: {sum(weights, F(0))}")
    print(f"A^T lambda: {dual_sum}")
    print("Conclusão: esta orientação não admite Az > 0.")


if __name__ == "__main__":
    main()
