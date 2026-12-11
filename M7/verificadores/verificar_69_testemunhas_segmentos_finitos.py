#!/usr/bin/env python3
"""Auditoria exata das 69 testemunhas M7, incluindo as duas retas extremas.

Verifica:
- 40 desigualdades de interioridade nos segmentos internos;
- 10 condições de semieixo nas retas extremas L1 e L7;
- 35 determinantes nao nulos e os 10 sinais externos declarados;
- unicidade dos 69 pares assinatura-orientacao.

Usa Fraction; nenhuma decisao depende de ponto flutuante.
"""
import csv
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "69_testemunhas_pares_t_crescente.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
T = tuple(F(i) for i in range(7))


def x_intersection(z, i, j):
    return (z[i] - z[j]) / (T[i] - T[j])


def det(points, i, j, k):
    ti, zi = points[i]
    tj, zj = points[j]
    tk, zk = points[k]
    return (tk-ti)*(zj-zi) - (tj-ti)*(zk-zi)


def interior_rows(bits):
    rows = []
    for i, bit in zip(range(1, 6), bits):
        low, high = ((i-1, i+1) if bit == "0" else (i+1, i-1))
        for j in range(7):
            if j in (i-1, i, i+1):
                continue
            # x_ij lies strictly between x_i,low and x_i,high.
            rows.append((i, j, low, high))
    assert len(rows) == 20
    return rows


def validate(row):
    sig, bits = row["signature"], row["bits"]
    assert len(sig) == 10 and len(bits) == 5
    z = tuple(F(row[f"z{i}"]) for i in range(1, 8))

    # The bit order specifies which adjacent intersections bound x_ij.
    for i, j, low, high in interior_rows(bits):
        a = x_intersection(z, i, j) - x_intersection(z, i, low)
        b = x_intersection(z, i, high) - x_intersection(z, i, j)
        assert a > 0 and b > 0, (sig, bits, i+1, j+1, a, b)

    # On L1, all required crossings L1 x Lj (j=3,...,7)
    # must lie on one open ray from the prescribed vertex L1 x L2.
    left = [x_intersection(z, 0, j) - x_intersection(z, 0, 1)
            for j in range(2, 7)]
    assert all(v != 0 for v in left) and all(
        (v > 0) == (left[0] > 0) for v in left), (sig, bits, "L1", left)

    # On L7, all required crossings L7 x Lj (j=1,...,5)
    # must lie on one open ray from the prescribed vertex L7 x L6.
    right = [x_intersection(z, 6, j) - x_intersection(z, 6, 5)
             for j in range(5)]
    assert all(v != 0 for v in right) and all(
        (v > 0) == (right[0] > 0) for v in right), (sig, bits, "L7", right)

    points = tuple(zip(T, z))
    values = [det(points, i, j, k)
              for i, j, k in combinations(range(7), 3)]
    assert len(values) == 35 and all(v != 0 for v in values), sig
    actual = "".join(
        "+" if det(points, *(int(c)-1 for c in str(key))) > 0 else "-"
        for key in KEYS
    )
    assert actual == sig, (actual, sig)


def main():
    with CSV.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 69, len(rows)
    keys = [(r["signature"], r["bits"]) for r in rows]
    assert len(set(keys)) == 69, "pares assinatura-orientacao repetidos"
    for row in rows:
        validate(row)
    print("69/69 pares assinatura-orientacao verificados exatamente.")
    print("Por par: 40 desigualdades internas, 10 condicoes extremas,")
    print("35 determinantes nao nulos e 10 sinais externos conferidos.")
    print("Total: 3.450 desigualdades estritas verificadas exatamente.")


if __name__ == "__main__":
    main()
