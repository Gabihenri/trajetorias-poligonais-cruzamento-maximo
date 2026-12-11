#!/usr/bin/env python3
"""Gera os 32 sistemas para um representante artificial igualmente espaçado da ordem.\n\nATENÇÃO: não classifica a célula inteira de ordem; magnitudes de t_i-t_j importam.

Uso:
  python gerar_sistemas_interioridade_ordem.py 1,2,3,4,5,6,7

Saída: 32 sistemas, cada um com 40 desigualdades racionais a_l.z > 0.
Não decide viabilidade; não usa ponto flutuante.
"""
from fractions import Fraction as F
from itertools import product
import argparse
import json


def parse_order(raw):
    order = tuple(int(x.strip()) for x in raw.split(","))
    if sorted(order) != list(range(1, 8)):
        raise ValueError("A ordem deve ser uma permutação de 1,...,7.")
    if order.index(1) > order.index(3):
        raise ValueError("Use a orientação normalizada t_1 < t_3.")
    return order


def x_row(i, j, rank):
    """Coeficientes racionais de x_ij=(z_i-z_j)/(t_i-t_j), z_1,...,z_7."""
    den = rank[i] - rank[j]
    row = [F(0) for _ in range(7)]
    row[i-1] += F(1, den)
    row[j-1] -= F(1, den)
    return row


def subtract(u, v):
    return [a-b for a, b in zip(u, v)]


def build_system(order, bits):
    # Escolha artificial t_i = posição de i na ordem. Não é uniforme na célula.\n    rank = {label: pos for pos, label in enumerate(order)}
    rows = []
    labels = []
    for i, bit in zip(range(2, 7), bits):
        low, high = ((i-1, i+1) if bit == 0 else (i+1, i-1))
        for j in range(1, 8):
            if j in (i-1, i, i+1):
                continue
            rij = x_row(i, j, rank)
            rlow = x_row(i, low, rank)
            rhigh = x_row(i, high, rank)
            # x_ij > x_i,low and x_i,high > x_ij.
            rows.append(subtract(rij, rlow))
            labels.append(f"i={i},j={j}: cruzamento após extremo {low}")
            rows.append(subtract(rhigh, rij))
            labels.append(f"i={i},j={j}: cruzamento antes extremo {high}")
    assert len(rows) == 40
    assert all(sum(row, F(0)) == 0 for row in rows)  # invariância z -> z + constante
    # Fixar z_1=0 remove a direção vertical redundante.
    reduced = [row[1:] for row in rows]
    return reduced, labels


def encode_fraction(x):
    return f"{x.numerator}/{x.denominator}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("order", help="permutação, por exemplo 1,2,3,4,5,6,7")
    parser.add_argument("--output", default="-", help="JSON de saída; padrão stdout")
    args = parser.parse_args()
    order = parse_order(args.order)
    systems = []
    for bits in product((0, 1), repeat=5):
        matrix, labels = build_system(order, bits)
        systems.append({
            "orientation_bits_i2_to_i6": list(bits),
            "variables": ["z2", "z3", "z4", "z5", "z6", "z7"],
            "strict_inequalities": [
                {"label": label, "coefficients": [encode_fraction(x) for x in row]}
                for label, row in zip(labels, matrix)
            ],
        })
    assert len(systems) == 32
    assert all(len(s["strict_inequalities"]) == 40 for s in systems)
    payload = {
        "order_increasing": list(order),
        "rank_t": {str(k): order.index(k) for k in range(1, 8)},
        "number_of_orientations": 32,
        "inequalities_per_orientation": 40,
        "systems": systems,
        "scope": "Exact rational matrices only; no feasibility decision is made."
    }
    rendered = json.dumps(payload, indent=2)
    if args.output == "-":
        print(rendered)
    else:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(rendered + "\n")
    print(f"OK: {len(systems)} sistemas; {sum(len(s['strict_inequalities']) for s in systems)} linhas exatas.", file=__import__("sys").stderr)


if __name__ == "__main__":
    main()
