#!/usr/bin/env python3
"""Verificação exata das 67 linhas da família M=7 com t_i=i-1."""
import csv
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "67_testemunhas_t_crescente.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
T = tuple(F(i) for i in range(7))


def xrow(i, j):
    row = [F(0)] * 7
    row[i] = F(1) / (T[i] - T[j])
    row[j] = -F(1) / (T[i] - T[j])
    return row


def interior_rows(bits):
    rows = []
    for i, bit in zip(range(1, 6), bits):
        low, high = ((i-1, i+1) if bit == 0 else (i+1, i-1))
        for j in range(7):
            if j in (i-1, i, i+1):
                continue
            rows.append([a-b for a, b in zip(xrow(i, j), xrow(i, low))])
            rows.append([a-b for a, b in zip(xrow(i, high), xrow(i, j))])
    assert len(rows) == 40
    return rows


def det(points, i, j, k):
    ti, zi = points[i]
    tj, zj = points[j]
    tk, zk = points[k]
    return (tk-ti)*(zj-zi) - (tj-ti)*(zk-zi)


def signature(points):
    out = []
    for code in KEYS:
        i, j, k = (int(c)-1 for c in str(code))
        value = det(points, i, j, k)
        assert value != 0
        out.append("+" if value > 0 else "-")
    return "".join(out)


def main():
    with CSV.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 67
    seen = set()
    for row in rows:
        sig = row["signature"]
        assert sig not in seen and len(sig) == 10
        seen.add(sig)
        bits = tuple(map(int, row["bits"]))
        assert len(bits) == 5 and set(bits) <= {0, 1}
        z = tuple(F(row[f"z{i}"]) for i in range(1, 8))
        vals = [sum(a*b for a, b in zip(line, z))
                for line in interior_rows(bits)]
        assert len(vals) == 40 and min(vals) > 0, sig
        points = tuple(zip(T, z))
        all_dets = [det(points, i, j, k)
                    for i, j, k in combinations(range(7), 3)]
        assert len(all_dets) == 35 and all(d != 0 for d in all_dets), sig
        assert signature(points) == sig, sig
    print(f"{len(rows)} assinaturas verificadas exatamente.")
    print("Cada linha: 40 desigualdades estritas, 35 determinantes não nulos e 10 sinais conferidos.")


if __name__ == "__main__":
    main()
