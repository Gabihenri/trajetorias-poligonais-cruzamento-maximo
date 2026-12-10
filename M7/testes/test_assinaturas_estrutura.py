#!/usr/bin/env python3
"""Testes de regressão para o gerador estrutural M=7."""
from collections import Counter
from pathlib import Path
import sys
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verificadores"))
from classificar_sistemas_assinaturas import all_signatures, build_system
from intersecao_intervalos_c import EXTERNAL, determinant, c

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
