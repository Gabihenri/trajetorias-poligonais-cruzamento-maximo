#!/usr/bin/env python3
"""Compara filtros necessários de assinaturas externas M=7 e suas simetrias.

Enumera os 1024 vetores de sinais, reproduz as implicações dos verificadores
verificar_limite_222/166/138_assinaturas.py e calcula inclusões e fechos
pela involução T(E_ijk)=E_(8-k,8-j,8-i).

Não decide realizabilidade geométrica.
"""
from itertools import product

KEYS = (135, 136, 137, 146, 147, 157, 246, 247, 257, 357)
TRIPLES = {k: tuple(map(int, str(k))) for k in KEYS}


def transform(sig):
    out = {}
    for key, sign in sig.items():
        i, j, k = TRIPLES[key]
        target = 100 * (8-k) + 10 * (8-j) + (8-i)
        out[target] = sign
    return tuple(out[k] for k in KEYS)


def enumerate_filter(kind):
    result = set()
    for values in product((-1, 1), repeat=len(KEYS)):
        d = dict(zip(KEYS, values))
        ok = (
            not (d[136] == 1 and (d[135] != 1 or d[146] != 1))
            and not (d[246] == 1 and d[146] != 1)
            and not (d[247] == 1 and d[147] != 1)
            and not (d[257] == 1 and d[157] != 1)
            and not (d[135] == -1 and d[157] == 1 and d[357] != 1)
            and not (d[135] == 1 and d[357] == 1 and d[157] != 1)
        )
        if kind in ("166", "138"):
            ok = ok and not (d[146] == 1 and d[147] != 1)
        if kind == "138":
            ok = ok and not (d[246] == 1 and d[247] != 1)
        if ok:
            result.add(values)
    return result


def orbit_data(values):
    closure = values | {transform(dict(zip(KEYS, x))) for x in values}
    fixed = sum(transform(dict(zip(KEYS, x))) == x for x in closure)
    assert (len(closure) + fixed) % 2 == 0
    return len(closure), fixed, (len(closure) + fixed) // 2


def main():
    filters = {k: enumerate_filter(k) for k in ("222", "166", "138")}
    assert {k: len(v) for k, v in filters.items()} == {
        "222": 222, "166": 166, "138": 138
    }
    assert filters["138"] <= filters["166"] <= filters["222"]

    for name in ("222", "166", "138"):
        values = filters[name]
        closure_n, fixed, orbits = orbit_data(values)
        image_missing = sum(
            transform(dict(zip(KEYS, x))) not in values for x in values
        )
        print(
            f"{name}: filtro={len(values)}, imagens fora={image_missing}, "
            f"fecho={closure_n}, fixos_no_fecho={fixed}, orbitas_no_fecho={orbits}"
        )

    print("Inclusões: 138 <= 166 <= 222 (confirmadas)")
    print("Status: filtros necessários; nenhuma decisão de realizabilidade.")


if __name__ == "__main__":
    main()
