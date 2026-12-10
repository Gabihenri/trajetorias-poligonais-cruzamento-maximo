#!/usr/bin/env python3
"""Testes de regressão para o gerador estrutural M=7."""
from collections import Counter
from pathlib import Path
import sys
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificadores"))
from classificar_sistemas_assinaturas import all_signatures, build_system
from intersecao_intervalos_c import (EXTERNAL, determinant, c, p, q, r, s, h, a, b, signed_chain_terms)

def test_generator_enumerates_all_signatures_and_expected_distribution():
    distribution = Counter()
    total = total_pairs = 0
    for signs in all_signatures():
        lower, upper, constant, comparisons = build_system(signs)
        assert len(constant) == 20
        assert len(lower) + len(upper) == 15
        assert len(comparisons) == len(lower) * len(upper)
        distribution[(len(lower), len(upper))] += 1
        total += 1
        total_pairs += len(comparisons)

    assert total == 1024
    assert total_pairs == 49664
    assert distribution == {
        (2,13):16, (3,12):96, (4,11):240, (5,10):320,
        (6,9):240, (7,8):96, (8,7):16,
    }

def test_six_external_coefficients_are_negative_before_sign_choice():
    external = {t: determinant(*t) for t in EXTERNAL}
    nonzero = [sp.factor(sp.diff(e,c)) for e in external.values()
               if sp.diff(e,c) != 0]
    assert len(nonzero) == 6
    assert set(nonzero) == {-1, -sp.Symbol("q"), -sp.Symbol("r"),
                            sp.Symbol("p")-sp.Symbol("q"),
                            sp.Symbol("p")-sp.Symbol("r"),
                            1-sp.Symbol("r")}


def test_all_20_constant_expressions_match_direct_determinants():
    expected_chain = {
        "C1:123": 1, "C1:134": h, "C1:145": h*r-a*q,
        "C1:156": b*r-a*s,
        "C2:124": q-h*p, "C2:234": q-1+h*(1-p),
        "C2:245": h*(r-p)-a*(q-p)-(r-q),
        "C2:256": b*(r-p)-a*(s-p)+(s-r),
        "C3:125": r-a*p, "C3:235": a*(1-p)+r-1,
        "C3:345": h*(r-1)-a*(q-1),
        "C3:356": b*(r-1)-a*(s-1),
        "C4:126": s-b*p, "C4:236": b*(1-p)+s-1,
        "C4:346": h*(s-1)-b*(q-1),
        "C4:456": a*(q-s)+b*(r-q)+h*(s-r),
    }
    actual_chain = {
        label: sp.factor(expr.subs(c, 0))
        for label, expr in signed_chain_terms().items()
        if sp.diff(expr, c) == 0
    }
    assert set(actual_chain) == set(expected_chain)
    for label, expected in expected_chain.items():
        assert sp.factor(actual_chain[label]-expected) == 0

    expected_external = {
        (1,3,5): -a, (1,3,6): -b,
        (1,4,6): s*h-q*b,
        (2,4,6): h*(s-p)-b*(q-p)-(s-q),
    }
    actual_external = {
        triple: sp.factor(determinant(*triple).subs(c, 0))
        for triple in EXTERNAL if sp.diff(determinant(*triple), c) == 0
    }
    assert set(actual_external) == set(expected_external)
    for triple, expected in expected_external.items():
        assert sp.factor(actual_external[triple]-expected) == 0
