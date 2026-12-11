#!/usr/bin/env python3
"""Verifica a interioridade dos cruzamentos na dualidade ponto-reta para M=7.

A cada ponto dual Q_i=(t_i,z_i) associa-se a reta primal
L_i: y=t_i*x-z_i. Para i interno (2,...,6), o segmento S_i é
delimitado por L_i∩L_{i-1} e L_i∩L_{i+1}. Todo cruzamento com
L_j, |i-j|>=2, deve estar estritamente entre esses extremos.

A verificação usa Fraction, sem arredondamento.
"""
from csv import DictReader
from fractions import Fraction
from pathlib import Path

CSV = Path(__file__).resolve().parents[1] / "63_assinaturas_racionais.csv"

def read_rows():
    with CSV.open(newline="", encoding="utf-8") as stream:
        rows = list(DictReader(stream))
    if len(rows) != 63:
        raise AssertionError(f"Esperadas 63 testemunhas; obtidas {len(rows)}.")
    return rows

def check_row(row):
    # Coordenadas duais conforme a normalização documentada.
    p, q, r, s, v = (Fraction(row[k]) for k in ("p", "q", "r", "s", "v"))
    h, a, b, c = (Fraction(row[k]) for k in ("h", "a", "b", "c"))
    t = [None, Fraction(0), p, Fraction(1), q, r, s, v]
    z = [None, Fraction(0), Fraction(1), Fraction(0), h, a, b, c]

    def intersection_x(i, j):
        denominator = t[i] - t[j]
        if denominator == 0:
            raise AssertionError((row["id"], i, j, "retas paralelas"))
        return (z[i] - z[j]) / denominator

    def same_strict_side(values):
        signs = [1 if value > 0 else -1 if value < 0 else 0 for value in values]
        return signs[0] != 0 and all(value == signs[0] for value in signs)

    # As cinco interseções obrigatórias em L1 devem ficar no mesmo
    # semieixo a partir do vértice L1∩L2; analogamente em L7.
    left_extreme = [
        intersection_x(1, j) - intersection_x(1, 2)
        for j in range(3, 8)
    ]
    right_extreme = [
        intersection_x(7, j) - intersection_x(7, 6)
        for j in range(1, 6)
    ]
    if not same_strict_side(left_extreme):
        raise AssertionError((row["id"], "cruzamentos em L1 não estão no mesmo semieixo"))
    if not same_strict_side(right_extreme):
        raise AssertionError((row["id"], "cruzamentos em L7 não estão no mesmo semieixo"))

    checks = 0
    for i in range(2, 7):
        left = intersection_x(i, i-1)
        right = intersection_x(i, i+1)
        for j in range(1, 8):
            if j in (i-1, i, i+1):
                continue
            crossing = intersection_x(i, j)
            if not (min(left, right) < crossing < max(left, right)):
                raise AssertionError({
                    "id": row["id"], "segment": i, "crossing_line": j,
                    "left_endpoint": str(left), "right_endpoint": str(right),
                    "crossing": str(crossing),
                })
            checks += 1
    assert checks == 20
    return checks

def main():
    rows = read_rows()
    total = sum(check_row(row) for row in rows)
    assert total == 63 * 20
    print(f"OK: {len(rows)} testemunhas verificadas.")
    print(f"OK: {total} condições estritas de interioridade nos cinco segmentos internos.")
    print(f"OK: {len(rows) * 10} condições estritas de semieixo nas duas retas extremas.")
    print("OK: os extremos livres podem ser escolhidos simultaneamente em L1 e L7.")
    print("Aritmética exata com fractions.Fraction; nenhuma tolerância numérica.")

if __name__ == "__main__":
    main()
