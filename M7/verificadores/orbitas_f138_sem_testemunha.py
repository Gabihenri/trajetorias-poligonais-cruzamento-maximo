#!/usr/bin/env python3
"""Enumera as órbitas de F138 ainda sem testemunha no CSV racional M=7.

O filtro F138 é apenas necessário. O script não decide realizabilidade.
A involução é E_ijk -> E_(8-k,8-j,8-i), sem troca de sinal.
"""
from csv import DictReader
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "67_testemunhas_t_crescente.csv"
KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
TRIPLES = {k: tuple(map(int, str(k))) for k in KEYS}


def transform(signature):
    source = dict(zip(KEYS, signature))
    target = {}
    for key, sign in source.items():
        i, j, k = TRIPLES[key]
        image = 100 * (8-k) + 10 * (8-j) + (8-i)
        target[image] = sign
    return tuple(target[key] for key in KEYS)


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


def load_witnesses():
    with CSV.open(newline="", encoding="utf-8") as stream:
        rows = list(DictReader(stream))
    signatures = [tuple(1 if c == "+" else -1 for c in row[
        "signature"
    ]) for row in rows]
    assert len(rows) == 67 and len(set(signatures)) == 67
    # A tabela contém representantes de F138 e também imagens pela involução.
    assert all(allowed_f138(s) or allowed_f138(transform(s)) for s in signatures)
    assert all(transform(s) in set(signatures) for s in signatures)
    return set(signatures)


def main():
    f138 = {
        s for s in product((-1, 1), repeat=10) if allowed_f138(s)
    }
    assert len(f138) == 138
    closure = f138 | {transform(s) for s in f138}
    assert len(closure) == 196
    assert all(transform(transform(s)) == s for s in closure)

    representatives = {min(s, transform(s)) for s in closure}
    assert len(representatives) == 103
    witnessed = load_witnesses()
    covered = witnessed | {transform(s) for s in witnessed}
    assert len(covered) == 67
    assert len({min(s, transform(s)) for s in covered}) == 38

    missing = sorted(representatives - {
        min(s, transform(s)) for s in covered
    })
    assert len(missing) == 65
    print("F138:", len(f138))
    print("Fecho simétrico:", len(closure))
    print("Órbitas no fecho:", len(representatives))
    print("Assinaturas racionais distintas:", len(witnessed))
    print("Órbitas com testemunha:", 38)
    print("Órbitas sem testemunha na tabela de 67:", len(missing))
    print("Representantes (ordem lexicográfica; '+' > '-' na codificação):")
    for s in missing:
        print("".join("+" if x == 1 else "-" for x in s))


if __name__ == "__main__":
    main()
