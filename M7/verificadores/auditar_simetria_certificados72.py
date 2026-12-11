#!/usr/bin/env python3
"""Audita a involução de reversão nos 72 certificados universais M=7.

A involução envia E_ijk -> E_(8-k,8-j,8-i) sem trocar sinal e
bits (b2,...,b6) -> (1-b6,...,1-b2).
O script verifica fechamento do conjunto certificado e sua posição
no fecho simétrico F138. Não infere inviabilidade das outras orientações.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "certificados_gordan_universais_gaps_72.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)


def transform_signature(signature):
    source = dict(zip(KEYS, signature))
    target = {}
    for code, sign in source.items():
        i, j, k = map(int, str(code))
        image = 100 * (8-k) + 10 * (8-j) + (8-i)
        target[image] = sign
    return tuple(target[key] for key in KEYS)


def transform_bits(bits):
    return tuple(1-int(bit) for bit in bits[::-1])


def allowed_f138(signature):
    d = dict(zip(KEYS, signature))
    return not (
        (d[136] == 1 and (d[135] != 1 or d[146] != 1))
        or (d[246] == 1 and d[146] != 1)
        or (d[247] == 1 and d[147] != 1)
        or (d[257] == 1 and d[157] != 1)
        or (d[135] == -1 and d[157] == 1 and d[357] != 1)
        or (d[135] == 1 and d[357] == 1 and d[157] != 1)
        or (d[146] == 1 and d[147] != 1)
        or (d[246] == 1 and d[247] != 1)
    )


def main():
    with CSV.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    pairs = set()
    signatures = set()
    for row in rows:
        sig = tuple(1 if c == "+" else -1 for c in row["signature"])
        bits = tuple(map(int, row["bits"]))
        assert len(sig) == 10 and len(bits) == 5
        pairs.add((sig, bits))
        signatures.add(sig)
        assert allowed_f138(sig) or allowed_f138(transform_signature(sig))

    assert len(rows) == 72 and len(pairs) == 72
    assert len(signatures) == 36
    for sig, bits in pairs:
        assert (transform_signature(sig), transform_bits(bits)) in pairs
    orbit_reps = {min(sig, transform_signature(sig)) for sig in signatures}
    assert len(orbit_reps) == 18
    assert all(transform_signature(transform_signature(s)) == s
               for s in signatures)
    print("pares assinatura-orientação certificados:", len(pairs))
    print("assinaturas distintas:", len(signatures))
    print("órbitas de assinatura pela involução:", len(orbit_reps))
    print("fechamento dos 72 pares sob (T(signature), 1-reverse(bits)): OK")
    print("todas as assinaturas pertencem ao fecho simétrico de F138: OK")
    print("escopo: exclui apenas os pares assinatura-orientação listados")


if __name__ == "__main__":
    main()
