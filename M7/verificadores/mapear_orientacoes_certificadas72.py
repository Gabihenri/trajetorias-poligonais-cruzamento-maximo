#!/usr/bin/env python3
"""Enumera as classes de orientação interna sobre as 18 órbitas certificadas M=7.

A ação combinada é (signature,bits) -> (T(signature), 1-reverse(bits)).
Há 16 órbitas de bits por órbita de assinatura. O CSV universal cobre
36 órbitas combinadas (duas por órbita de assinatura), restando 252.
Este mapa é contabilidade exata; não decide viabilidade dos casos restantes.
"""
import csv
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "certificados_gordan_universais_gaps_72.csv"
OUT = ROOT / "dados" / "mapa_orientacoes_18_orbitas.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)


def transform_signature(signature):
    source = dict(zip(KEYS, signature))
    target = {}
    for code, sign in source.items():
        i, j, k = map(int, str(code))
        target[100*(8-k) + 10*(8-j) + (8-i)] = sign
    return tuple(target[key] for key in KEYS)


def transform_bits(bits):
    return tuple(1-x for x in bits[::-1])


def fmt_signature(s):
    return "".join("+" if x == 1 else "-" for x in s)


def fmt_bits(b):
    return "".join(map(str, b))


def orbit_key(signature, bits):
    pair = (signature, bits)
    image = (transform_signature(signature), transform_bits(bits))
    return min(pair, image)


def main():
    with DATA.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    certified = set()
    signatures = set()
    for row in rows:
        sig = tuple(1 if c == "+" else -1 for c in row["signature"])
        bits = tuple(map(int, row["bits"]))
        signatures.add(sig)
        certified.add(orbit_key(sig, bits))

    signature_reps = sorted({
        min(s, transform_signature(s)) for s in signatures
    })
    assert len(rows) == 72 and len(signatures) == 36
    assert len(signature_reps) == 18
    assert len(certified) == 36

    all_classes = set()
    records = []
    for sig in signature_reps:
        for bits in product((0, 1), repeat=5):
            key = orbit_key(sig, bits)
            if key in all_classes:
                continue
            all_classes.add(key)
            is_certified = key in certified
            records.append({
                "signature_representative": fmt_signature(key[0]),
                "bits_representative": fmt_bits(key[1]),
                "status": "certificado_universal" if is_certified else "nao_coberto",
            })

    assert len(all_classes) == 18 * 16 == 288
    assert sum(r["status"] == "certificado_universal" for r in records) == 36
    assert sum(r["status"] == "nao_coberto" for r in records) == 252
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=[
            "signature_representative", "bits_representative", "status"
        ])
        writer.writeheader()
        writer.writerows(sorted(records, key=lambda r: (
            r["signature_representative"], r["bits_representative"]
        )))
    print("órbitas de assinatura:", len(signature_reps))
    print("classes combinadas assinatura-orientação:", len(all_classes))
    print("classes cobertas pelos 72 certificados:", 36)
    print("classes ainda não cobertas:", 252)
    print("CSV:", OUT)


if __name__ == "__main__":
    main()
