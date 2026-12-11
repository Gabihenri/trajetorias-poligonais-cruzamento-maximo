#!/usr/bin/env python3
"""Enumera exatamente os padrões de sinais combinatórios das condições M=7.

A enumeração cobre as 7!/2 ordens com t_1<t_3. Não testa viabilidade
semialgébrica dos determinantes; agrupa apenas os fatores de sinal que
dependem da ordem das inclinações.
"""
from collections import Counter
from itertools import permutations
import csv
from pathlib import Path

INDICES = tuple(range(1, 8))
FIRST_J = (3, 4, 5, 6, 7)
LAST_J = (1, 2, 3, 4, 5)

def sign(a):
    return "+" if a > 0 else "-"

def pattern(order):
    pos = {idx: k for k, idx in enumerate(order)}
    def diff(i, j):
        return pos[i] - pos[j]
    internal = "".join(sign(diff(i, i-1) * diff(i, i+1)) for i in range(2, 7))
    first = "".join(sign(diff(1, j) * diff(1, 2)) for j in FIRST_J)
    last = "".join(sign(diff(7, j) * diff(7, 6)) for j in LAST_J)
    return internal, first, last

def main():
    orders = [p for p in permutations(INDICES) if p.index(1) < p.index(3)]
    assert len(orders) == 2520
    counts = Counter(pattern(p) for p in orders)
    assert len({x[0] for x in counts}) == 32
    assert len(counts) == 768
    assert sum(counts.values()) == 2520
    out = Path(__file__).resolve().parents[1] / "dados"
    out.mkdir(exist_ok=True)
    csv_path = out / "padroes_sinais_ordens_M7.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["sinais_internos_i2_i6", "sinais_extremo_L1_j3_j7",
                         "sinais_extremo_L7_j1_j5", "quantidade_ordens"])
        for (internal, first, last), count in sorted(counts.items()):
            writer.writerow([internal, first, last, count])
    print("Ordens com t1<t3:", len(orders))
    print("Vetores internos distintos:", len({x[0] for x in counts}))
    print("Padroes completos distintos:", len(counts))
    print("Soma das multiplicidades:", sum(counts.values()))
    print("CSV:", csv_path)

if __name__ == "__main__":
    main()
