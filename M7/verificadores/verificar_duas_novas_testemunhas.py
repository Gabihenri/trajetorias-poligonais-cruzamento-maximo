#!/usr/bin/env python3
"""Verificação exata de duas novas testemunhas racionais M=7.

As duas construções usam t=(0,1,2,3,4,5,6) e a orientação
interna bits=(0,1,0,1,0). Todas as verificações usam Fraction.
"""
from fractions import Fraction as F
from itertools import combinations

T = tuple(F(i) for i in range(7))
BITS = (0, 1, 0, 1, 0)
CASES = {
    "-----+--++": (
        F(0), -F(17, 6), -F(5, 6), -F(11, 4),
        F(1, 6), -F(19, 12), F(0),
    ),
    "-+++++++++": (
        F(0), -F(39, 16), -F(5, 8), -F(199, 48),
        F(0), -F(131, 16), -F(69, 8),
    ),
}
EXTERNAL = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)


def x_coeff(i, j):
    row = [F(0)] * 7
    row[i] = F(1) / (T[i] - T[j])
    row[j] = -F(1) / (T[i] - T[j])
    return row


def subtract(a, b):
    return [x-y for x, y in zip(a, b)]


def interior_rows():
    rows = []
    for i, bit in zip(range(1, 6), BITS):
        low, high = ((i-1, i+1) if bit == 0 else (i+1, i-1))
        for j in range(7):
            if j in (i-1, i, i+1):
                continue
            rows.append(subtract(x_coeff(i, j), x_coeff(i, low)))
            rows.append(subtract(x_coeff(i, high), x_coeff(i, j)))
    assert len(rows) == 40
    return rows


def determinant(points, i, j, k):
    ti, zi = points[i]
    tj, zj = points[j]
    tk, zk = points[k]
    return (tk-ti)*(zj-zi) - (tj-ti)*(zk-zi)


def signature_of(points):
    result = []
    for code in EXTERNAL:
        i, j, k = (int(c)-1 for c in str(code))
        value = determinant(points, i, j, k)
        assert value != 0, (code, "determinante externo nulo")
        result.append("+" if value > 0 else "-")
    return "".join(result)


def check(signature, z):
    assert len(z) == 7
    assert T == tuple(sorted(T)) and len(set(T)) == 7
    rows = interior_rows()
    margins = [sum(a*b for a, b in zip(row, z)) for row in rows]
    assert len(margins) == 40 and min(margins) > 0

    points = tuple(zip(T, z))
    determinants = {
        (i+1, j+1, k+1): determinant(points, i, j, k)
        for i, j, k in combinations(range(7), 3)
    }
    assert len(determinants) == 35
    assert all(value != 0 for value in determinants.values())
    assert signature_of(points) == signature

    external_margins = []
    for code, sign in zip(EXTERNAL, signature):
        value = determinants[tuple(int(c) for c in str(code))]
        external_margins.append(value if sign == "+" else -value)
    assert min(external_margins) > 0

    print(f"OK {signature}")
    print(f"  margem mínima interioridade (40): {min(margins)}")
    print(f"  determinantes não nulos: {len(determinants)}/35")
    print(f"  assinatura externa: {signature}")


def main():
    for signature, z in CASES.items():
        check(signature, z)
    print("Duas testemunhas racionais verificadas exatamente.")


if __name__ == "__main__":
    main()
