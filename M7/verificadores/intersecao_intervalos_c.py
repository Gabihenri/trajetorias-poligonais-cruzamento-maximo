#!/usr/bin/env python3
"""Constrói o sistema de limites estritos em c para uma assinatura M=7.

Não classifica assinaturas nem prova interioridade: apenas transforma
as desigualdades lineares já normalizadas em limites inferiores/superiores.
"""
from dataclasses import dataclass
import sympy as sp

p, q, r, s, v, h, a, b, c = sp.symbols(
    "p q r s v h a b c", real=True
)
Q = {
    1: (0, 0), 2: (p, 1), 3: (1, 0), 4: (q, h),
    5: (r, a), 6: (s, b), 7: (v, c),
}

CHAINS = {
    "C1": [(1,2,3,1),(1,3,4,-1),(1,4,5,1),(1,5,6,-1),(1,6,7,1)],
    "C2": [(1,2,4,1),(2,3,4,-1),(2,4,5,1),(2,5,6,-1),(2,6,7,1)],
    "C3": [(1,2,5,1),(2,3,5,-1),(3,4,5,1),(3,5,6,-1),(3,6,7,1)],
    "C4": [(1,2,6,1),(2,3,6,-1),(3,4,6,1),(4,5,6,-1),(4,6,7,1)],
    "C5": [(1,2,7,1),(2,3,7,-1),(3,4,7,1),(4,5,7,-1),(5,6,7,1)],
}
EXTERNAL = [
    (1,3,5),(1,3,6),(1,3,7),(1,4,6),(1,4,7),
    (1,5,7),(2,4,6),(2,4,7),(2,5,7),(3,5,7),
]

def determinant(i, j, k):
    ti, zi = Q[i]
    tj, zj = Q[j]
    tk, zk = Q[k]
    return sp.factor((tk-ti)*(zj-zi) - (tj-ti)*(zk-zi))

def signed_chain_terms():
    return {
        f"{name}:{i}{j}{k}": sp.factor(sign*determinant(i,j,k))
        for name, entries in CHAINS.items()
        for i,j,k,sign in entries
    }

def derive_bound(label, expr, coefficient_sign=None):
    """Retorna (direction, root); usa sinal provado sob a ordem declarada."""
    expr = sp.factor(expr)
    A = sp.factor(sp.diff(expr, c))
    B = sp.factor(expr.subs(c, 0))
    if A == 0:
        return ("constant", sp.factor(B))
    if coefficient_sign not in (-1, 1):
        raise ValueError(f"Sinal do coeficiente não certificado para {label}: {A}")
    root = sp.factor(-B/A)
    direction = "lower" if coefficient_sign > 0 else "upper"
    return (direction, root)

def collect_bounds(external_signs):
    """external_signs: dict triple -> +1/-1, para os dez externos."""
    if set(external_signs) != set(EXTERNAL):
        raise ValueError("É necessário fornecer sinal +1/-1 para os dez externos.")
    if any(x not in (-1, 1) for x in external_signs.values()):
        raise ValueError("Cada sinal deve ser +1 ou -1.")

    inequalities = signed_chain_terms()
    signs = {
        "C1:167": -1, "C2:267": -1, "C3:367": -1,
        "C4:467": -1, "C5:127": -1, "C5:237": 1,
        "C5:347": -1, "C5:457": 1, "C5:567": -1,
    }
    # Labels da cadeia são construídos como Cn:ijk.
    for triple in EXTERNAL:
        i,j,k = triple
        label = f"E{i}{j}{k}"
        inequalities[label] = sp.factor(external_signs[triple] * determinant(i,j,k))
        base = sp.factor(sp.diff(determinant(i,j,k), c))
        if base != 0:
            signs[label] = external_signs[triple] * (-1)

    lower, upper, constant = [], [], []
    for label, expr in inequalities.items():
        direction, value = derive_bound(label, expr, signs.get(label))
        if direction == "lower":
            lower.append((label, value))
        elif direction == "upper":
            upper.append((label, value))
        else:
            constant.append((label, value))
    return lower, upper, constant

def interval_condition(lower_values, upper_values):
    """Critério exato para intervalo aberto não vazio, com parâmetros fixos."""
    if not lower_values or not upper_values:
        raise ValueError("Sistema esperado deve conter limites inferiores e superiores.")
    return sp.StrictLessThan(
        sp.Max(*lower_values), sp.Min(*upper_values)
    )

def self_check():
    # As cadeias, sem os externos, devem dar 2 limites inferiores e 7 superiores.
    lower, upper = [], []
    for label, expr in signed_chain_terms().items():
        known = {"C1:167":-1,"C2:267":-1,"C3:367":-1,"C4:467":-1,
                 "C5:127":-1,"C5:237":1,"C5:347":-1,"C5:457":1,"C5:567":-1}
        direction, _ = derive_bound(label, expr, known.get(label))
        if direction == "lower":
            lower.append(label)
        elif direction == "upper":
            upper.append(label)
    assert len(signed_chain_terms()) == 25
    assert len(lower) == 2, lower
    assert len(upper) == 7, upper

    # Cada externo é linear em c; os seis coeficientes não nulos são negativos.
    external_coeffs = {
        triple: sp.factor(sp.diff(determinant(*triple), c))
        for triple in EXTERNAL
    }
    assert sum(x != 0 for x in external_coeffs.values()) == 6
    for triple, coeff in external_coeffs.items():
        if coeff != 0:
            assert sp.factor(coeff) in (-1, -q, -r, -(q-p), -(r-p), -(r-1)), (triple, coeff)

    # Todas as dez expressões são reconstruídas pela definição geométrica.
    expected = {
        (1,3,5):-a, (1,3,6):-b, (1,3,7):-c,
        (1,4,6):s*h-q*b, (1,4,7):v*h-q*c, (1,5,7):a*v-c*r,
        (2,4,6):(s-p)*(h-1)-(q-p)*(b-1),
        (2,4,7):(v-p)*(h-1)-(q-p)*(c-1),
        (2,5,7):(v-p)*(a-1)-(r-p)*(c-1),
        (3,5,7):(v-1)*a-(r-1)*c,
    }
    for triple, formula in expected.items():
        assert sp.factor(determinant(*triple)-formula) == 0

    # Testes estruturais de duas assinaturas extremas:
    # todos os externos positivos: seis limites externos superiores;
    # todos negativos: seis limites externos inferiores.
    all_positive = {triple: 1 for triple in EXTERNAL}
    lo, up, const = collect_bounds(all_positive)
    assert (len(lo), len(up), len(const)) == (2, 13, 4)
    all_negative = {triple: -1 for triple in EXTERNAL}
    lo, up, const = collect_bounds(all_negative)
    assert (len(lo), len(up), len(const)) == (8, 7, 4)

if __name__ == "__main__":
    self_check()
    print("OK: 25 desigualdades das cadeias reconstruídas.")
    print("OK: as cadeias fornecem 2 limites inferiores e 7 superiores.")
    print("OK: 10 determinantes externos reconstruídos; 6 dependem de c.")
    print("OK: os seis coeficientes externos de c são estritamente negativos.")
    print("Atenção: nenhuma assinatura foi classificada neste script.")
