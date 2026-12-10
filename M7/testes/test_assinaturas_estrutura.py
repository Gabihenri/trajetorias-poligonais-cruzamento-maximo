#!/usr/bin/env python3
"""Regressão estrutural dos sistemas de assinaturas externas de M=7."""
from collections import Counter
from itertools import product
import sympy as sp
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificadores"))
from intersecao_intervalos_c import EXTERNAL, signed_chain_terms, determinant, c

CHAIN_SIGNS = {
    "C1:167": -1, "C2:267": -1, "C3:367": -1,
    "C4:467": -1, "C5:127": -1, "C5:237": 1,
    "C5:347": -1, "C5:457": 1, "C5:567": -1,
}

def test_all_1024_signatures_have_20_constants_and_15_bounds():
    chain = signed_chain_terms()
    external = {t: determinant(*t) for t in EXTERNAL}
    coefficients = {t: sp.diff(e, c) for t, e in external.items()}
    distribution = Counter()
    total_pairs = 0
    for signs in product((-1, 1), repeat=10):
        sigma = dict(zip(EXTERNAL, signs))
        expressions = list(chain.items())
        coefficient_signs = dict(CHAIN_SIGNS)
        for triple in EXTERNAL:
            label = "E" + "".join(map(str, triple))
            expressions.append((label, sigma[triple] * external[triple]))
            if coefficients[triple] != 0:
                coefficient_signs[label] = -sigma[triple]
        lower = upper = constant = 0
        for label, expr in expressions:
            A = sp.diff(expr, c)
            if A == 0:
                constant += 1
            elif coefficient_signs[label] > 0:
                lower += 1
            else:
                upper += 1
        assert constant == 20
        assert lower + upper == 15
        distribution[(lower, upper)] += 1
        total_pairs += lower * upper
    assert sum(distribution.values()) == 1024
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
