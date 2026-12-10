#!/usr/bin/env python3
"""Enumera estruturalmente os 1024 sistemas de sinais externos M=7.

Pré-computa expressões, coeficientes em c e partes constantes uma única vez.
Não decide a viabilidade nos oito parâmetros restantes.
"""
from itertools import product
from collections import Counter
import sympy as sp
from intersecao_intervalos_c import EXTERNAL, signed_chain_terms, determinant, c

CHAIN_TERMS = signed_chain_terms()
EXTERNAL_TERMS = {t: determinant(*t) for t in EXTERNAL}
CHAIN_COEFFS = {label: sp.diff(expr, c) for label, expr in CHAIN_TERMS.items()}
CHAIN_CONSTANTS = {label: expr.subs(c, 0) for label, expr in CHAIN_TERMS.items()}
EXTERNAL_COEFFS = {t: sp.diff(expr, c) for t, expr in EXTERNAL_TERMS.items()}
EXTERNAL_CONSTANTS = {t: expr.subs(c, 0) for t, expr in EXTERNAL_TERMS.items()}

CHAIN_COEFFICIENT_SIGNS = {
    "C1:167": -1, "C2:267": -1, "C3:367": -1,
    "C4:467": -1, "C5:127": -1, "C5:237": 1,
    "C5:347": -1, "C5:457": 1, "C5:567": -1,
}

def all_signatures():
    for values in product((-1, 1), repeat=len(EXTERNAL)):
        yield dict(zip(EXTERNAL, values))

def build_system(signs):
    lower, upper, constant = [], [], []
    for label in CHAIN_TERMS:
        coeff = CHAIN_COEFFS[label]
        base = CHAIN_CONSTANTS[label]
        if coeff == 0:
            constant.append((label, base))
        else:
            root = -base / coeff
            item = (label, root)
            (lower if CHAIN_COEFFICIENT_SIGNS[label] > 0 else upper).append(item)

    for triple in EXTERNAL:
        label = "E" + "".join(map(str, triple))
        sigma = signs[triple]
        coeff = sigma * EXTERNAL_COEFFS[triple]
        base = sigma * EXTERNAL_CONSTANTS[triple]
        if coeff == 0:
            constant.append((label, base))
        else:
            root = -base / coeff
            item = (label, root)
            # Todos os seis coeficientes originais são negativos
            # sob 0<p<1<q<r<s<v.
            (lower if -sigma > 0 else upper).append(item)

    comparisons = [
        (llabel, ulabel, uvalue-lvalue)
        for llabel, lvalue in lower
        for ulabel, uvalue in upper
    ]
    return lower, upper, constant, comparisons

def main():
    distribution = Counter()
    total = 0
    total_pairs = 0
    for signs in all_signatures():
        lower, upper, constant, comparisons = build_system(signs)
        assert len(constant) == 20, (len(constant), signs)
        assert len(lower) + len(upper) == 15
        assert len(comparisons) == len(lower) * len(upper)
        distribution[(len(lower), len(upper), len(comparisons))] += 1
        total += 1
        total_pairs += len(comparisons)

    expected = {
        (2,13,26):16, (3,12,36):96, (4,11,44):240,
        (5,10,50):320, (6,9,54):240, (7,8,56):96,
        (8,7,56):16,
    }
    assert total == 1024
    assert dict(distribution) == expected
    assert total_pairs == 49664
    print(f"Assinaturas enumeradas: {total}")
    print("Condições independentes de c por assinatura: 20")
    print("Limites dependentes de c por assinatura: 15")
    print(f"Comparações cruzadas geradas no total: {total_pairs}")
    print("Distribuição (inferiores, superiores, comparações) -> quantidade:")
    for key, count in sorted(distribution.items()):
        print(f"  {key}: {count}")
    print("Status: enumeração estrutural concluída; viabilidade NÃO decidida.")

if __name__ == "__main__":
    main()
