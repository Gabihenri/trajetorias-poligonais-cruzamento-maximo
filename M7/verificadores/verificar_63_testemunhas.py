#!/usr/bin/env python3
"""Auditoria exata das 63 testemunhas racionais da normalização M=7.

Verifica:
- ordem 0<p<1<q<r<s<v;
- os 35 determinantes reconstruídos diretamente da definição;
- positividade estrita dos 25 termos orientados das cinco cadeias;
- coincidência dos dez sinais externos com a assinatura declarada no CSV.

Este verificador não afirma, por si só, exaustividade global nem classifica
componentes geométricas. Também não substitui a demonstração de que as
condições orientadas correspondem exatamente à interioridade dos segmentos.
"""
from csv import DictReader
from fractions import Fraction
from itertools import combinations
from pathlib import Path

CSV = Path(__file__).resolve().parents[1] / "63_assinaturas_racionais.csv"
EXTERNAL = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
CHAINS = (
    ((123, 1), (134, -1), (145, 1), (156, -1), (167, 1)),
    ((124, 1), (234, -1), (245, 1), (256, -1), (267, 1)),
    ((125, 1), (235, -1), (345, 1), (356, -1), (367, 1)),
    ((126, 1), (236, -1), (346, 1), (456, -1), (467, 1)),
    ((127, 1), (237, -1), (347, 1), (457, -1), (567, 1)),
)

def determinant(points, i, j, k):
    ti, zi = points[i]
    tj, zj = points[j]
    tk, zk = points[k]
    return (tk-ti)*(zj-zi) - (tj-ti)*(zk-zi)

def load_rows():
    with CSV.open(newline="", encoding="utf-8") as stream:
        rows = list(DictReader(stream))
    if len(rows) != 63:
        raise AssertionError(f"Esperadas 63 linhas; encontradas {len(rows)}.")
    return rows

def check_row(row):
    vals = {name: Fraction(row[name]) for name in
            ("p", "q", "r", "s", "v", "h", "a", "b", "c")}
    p, q, r, s, v = (vals[k] for k in ("p", "q", "r", "s", "v"))
    assert 0 < p < 1 < q < r < s < v, (row["id"], "ordem")

    points = {
        1: (Fraction(0), Fraction(0)),
        2: (p, Fraction(1)),
        3: (Fraction(1), Fraction(0)),
        4: (q, vals["h"]),
        5: (r, vals["a"]),
        6: (s, vals["b"]),
        7: (v, vals["c"]),
    }
    det = {ijk: determinant(points, *ijk) for ijk in combinations(range(1, 8), 3)}
    for chain_no, chain in enumerate(CHAINS, 1):
        for triple, orientation in chain:
            key = tuple(map(int, str(triple)))
            value = orientation * det[key]
            assert value > 0, (row["id"], f"C{chain_no}", triple, value)

    signature = row["signature_E135_E136_E137_E146_E147_E157_E246_E247_E257_E357"]
    if len(signature) != 10:
        raise AssertionError((row["id"], "assinatura malformada"))
    for triple, expected in zip(EXTERNAL, signature):
        key = tuple(map(int, str(triple)))
        actual = det[key]
        assert actual != 0, (row["id"], triple, "determinante nulo")
        assert (actual > 0) == (expected == "+"), (
            row["id"], triple, actual, expected
        )
    return signature

def main():
    rows = load_rows()
    signatures = [check_row(row) for row in rows]
    if len(set(signatures)) != len(signatures):
        raise AssertionError("Assinaturas externas duplicadas.")
    print(f"OK: {len(rows)} testemunhas racionais distintas.")
    print("OK: ordem 0<p<1<q<r<s<v em todas.")
    print("OK: 25 desigualdades orientadas das cadeias em todas.")
    print("OK: 10 sinais externos conferidos por determinantes exatos.")
    print("Escopo: validação algébrica da tabela; não prova exaustividade global.")

if __name__ == "__main__":
    main()
