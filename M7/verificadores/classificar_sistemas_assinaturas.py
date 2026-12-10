#!/usr/bin/env python3
"""Enumera estruturalmente os 1024 sistemas de sinais externos M=7.

Não decide a viabilidade nos oito parâmetros restantes. As expressões
lineares e raízes são construídas uma única vez para evitar fatorações
repetidas durante a enumeração.
"""
from itertools import product
from collections import Counter
import sympy as sp
from intersecao_intervalos_c import EXTERNAL, signed_chain_terms, determinant, c

# Pré-computa os 25 termos orientados e os dez determinantes externos.
CHAIN_TERMS = signed_chain_terms()
EXTERNAL_TERMS = {t: determinant(*t) for t in EXTERNAL}
EXTERNAL_COEFFS = {t: sp.diff(expr, c) for t, expr in EXTERNAL_TERMS.items()}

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
    expressions = list(CHAIN_TERMS.items())
    coefficient_signs = dict(CHAIN_COEFFICIENT_SIGNS)

    for triple in EXTERNAL:
        label = "E" + "".join(map(str, triple))
        expressions.append((label, signs[triple] * EXTERNAL_TERMS[triple]))
        coeff = EXTERNAL_COEFFS[triple]
        if coeff != 0:
            # Os seis coeficientes originais são negativos sob a ordem.
            coefficient_signs[label] = -signs[triple]

    for label, expr in expressions:
        coeff = sp.diff(expr, c)
        base = sp.factor(expr.subs(c, 0))
        if coeff == 0:
            constant.append((label, base))
            continue
        sign = coefficient_signs[label]
        root = sp.cancel(-base / coeff)
        item = (label, root)
        (lower if sign > 0 else upper).append(item)

    # Comparações não fatoradas: preservam as identidades exatas e evitam
    # uma fatoração multivariada cara repetida para cada assinatura.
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

    assert total == 1024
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
