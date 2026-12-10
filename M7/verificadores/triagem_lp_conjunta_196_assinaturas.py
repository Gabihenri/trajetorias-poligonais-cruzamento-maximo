#!/usr/bin/env python3
"""Triagem LP das 196 assinaturas do fecho de F138 para t_i=i-1.

A viabilidade é numérica (SciPy/HiGHS), não um certificado de impossibilidade.
Cada problema impõe margem >= 1 às 40 condições de interioridade e aos
10 determinantes com os sinais da assinatura.
"""
import csv
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "67_testemunhas_t_crescente.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
T = np.arange(7, dtype=float)
BITS = ((0, 1, 0, 1, 0), (1, 0, 1, 0, 1))


def allowed(sig):
    d = dict(zip(KEYS, sig))
    if d[136] == 1 and (d[135] != 1 or d[146] != 1):
        return False
    if d[246] == 1 and d[146] != 1:
        return False
    if d[247] == 1 and d[147] != 1:
        return False
    if d[257] == 1 and d[157] != 1:
        return False
    if d[135] == -1 and d[157] == 1 and d[357] != 1:
        return False
    if d[135] == 1 and d[357] == 1 and d[157] != 1:
        return False
    if d[146] == 1 and d[147] != 1:
        return False
    if d[246] == 1 and d[247] != 1:
        return False
    return True


def symmetry(sig):
    d = dict(zip(KEYS, sig))
    image = {135: 357, 357: 135, 136: 257, 257: 136,
             137: 157, 157: 137, 146: 247, 247: 146,
             147: 147, 246: 246}
    return tuple(d[image[k]] for k in KEYS)


def xrow(i, j):
    row = np.zeros(7)
    row[i] = 1 / (T[i] - T[j])
    row[j] = -1 / (T[i] - T[j])
    return row


def interior_rows(bits):
    rows = []
    for i, bit in zip(range(1, 6), bits):
        low, high = ((i-1, i+1) if bit == 0 else (i+1, i-1))
        for j in range(7):
            if j in (i-1, i, i+1):
                continue
            rows.append(xrow(i, j) - xrow(i, low))
            rows.append(xrow(i, high) - xrow(i, j))
    assert len(rows) == 40
    return np.asarray(rows)


def determinant_rows():
    rows = []
    for code in KEYS:
        i, j, k = (int(c)-1 for c in str(code))
        row = np.zeros(7)
        row[i] = T[j] - T[k]
        row[j] = T[k] - T[i]
        row[k] = T[i] - T[j]
        rows.append(row)
    return np.asarray(rows)


D = determinant_rows()


def feasible(sig, bits):
    # A z >= 1 is the normalized form of 50 strict homogeneous inequalities.
    A = np.vstack((interior_rows(bits), np.asarray(sig)[:, None] * D))
    result = linprog(np.zeros(7), A_ub=-A, b_ub=-np.ones(50),
                     bounds=[(None, None)] * 7, method="highs")
    return result.success


def main():
    base = [s for s in product((-1, 1), repeat=10) if allowed(s)]
    closure = set(base) | {symmetry(s) for s in base}
    assert len(base) == 138 and len(closure) == 196

    feasible_pairs = []
    for sig in sorted(closure):
        for bits in BITS:
            if feasible(sig, bits):
                feasible_pairs.append((sig, bits))

    feasible_signatures = {sig for sig, _ in feasible_pairs}
    with CSV.open(newline="", encoding="utf-8") as stream:
        published = {
            tuple(1 if c == "+" else -1 for c in row["signature"])
            for row in csv.DictReader(stream)
        }

    duplicates = {
        sig for sig in feasible_signatures
        if sum(1 for s, _ in feasible_pairs if s == sig) == 2
    }
    print(f"Padroes em F138: {len(base)}")
    print(f"Padroes no fecho simetrico: {len(closure)}")
    print(f"Problemas LP resolvidos: {len(closure) * len(BITS)}")
    print(f"Pares padrao-orientacao numericamente viaveis: {len(feasible_pairs)}")
    print(f"Assinaturas distintas numericamente viaveis: {len(feasible_signatures)}")
    print(f"Assinaturas viaveis nas duas orientacoes: {len(duplicates)}")
    print(f"Coincidencia com as assinaturas da tabela racional: {feasible_signatures == published}")
    assert len(feasible_pairs) == 69
    assert len(feasible_signatures) == 67
    assert len(duplicates) == 2
    assert feasible_signatures == published


if __name__ == "__main__":
    main()
