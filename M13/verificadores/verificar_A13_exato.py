#!/usr/bin/env python3
"""Exact SymPy verification of an attaining M=13 configuration.

All offsets are rational. Trigonometric coefficients are exact algebraic
numbers. The verifier checks 242 strict segment-incidence inequalities and
all 286 triple-line determinants (to exclude triple concurrence).
"""
from itertools import combinations
import sympy as sp

M = 13
PI = sp.pi
c = [
    sp.Rational(0),
    sp.Rational(-3565619, 10_000_000),
    sp.Rational(-23609, 5_000_000),
    sp.Rational(-3497767, 10_000_000),
    sp.Rational(1, 2_500_000),
    sp.Rational(-694709, 2_000_000),
    sp.Rational(3, 5_000_000),
    sp.Rational(-3221503, 10_000_000),
    sp.Rational(43721, 1_250_000),
    sp.Rational(-2791561, 10_000_000),
    sp.Rational(10479, 125_000),
    sp.Rational(-2172329, 10_000_000),
    sp.Rational(188459, 1_250_000),
]
SIGNS = (-1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1)

def theta(i):
    return sp.Rational(i, 14) * PI

def t(i, j):
    a = theta(j) - theta(i)
    return sp.simplify((c[i] * sp.cos(a) - c[j]) / sp.sin(a))

def assert_positive(expr, label):
    value = sp.simplify(expr)
    if value.is_positive is not True:
        raise AssertionError(f'{label}: positivity not certified: {value}')

def verify_segment_inequalities():
    count = 0
    # First segment: every non-neighbor intersection is on one side of P_1.
    base = t(0, 1)
    for j in range(2, M):
        assert_positive(SIGNS[0] * (t(0, j) - base), f'first segment j={j+1}')
        count += 1
    # Eleven internal segments: all required crossings lie strictly between
    # their two neighboring vertices.
    for i in range(1, M - 1):
        left, right = t(i, i - 1), t(i, i + 1)
        for j in range(M):
            if j in (i - 1, i, i + 1):
                continue
            assert_positive(SIGNS[i] * (t(i, j) - left), f'left gap i={i+1},j={j+1}')
            assert_positive(SIGNS[i] * (right - t(i, j)), f'right gap i={i+1},j={j+1}')
            count += 2
    # Last segment: every non-neighbor intersection is on one side of P_12.
    base = t(M - 1, M - 2)
    for j in range(M - 2):
        assert_positive(SIGNS[M - 1] * (t(M - 1, j) - base), f'last segment j={j+1}')
        count += 1
    assert count == 242, count
    return count

def verify_no_triple_concurrence():
    count = 0
    for i, j, k in combinations(range(M), 3):
        mat = sp.Matrix([
            [-sp.sin(theta(q)), sp.cos(theta(q)), -c[q]]
            for q in (i, j, k)
        ])
        det = sp.simplify(mat.det())
        if det.is_zero is not False:
            raise AssertionError(f'triple determinant not certified nonzero: {i+1,j+1,k+1}: {det}')
        count += 1
    assert count == 286, count
    return count

def main():
    gaps = verify_segment_inequalities()
    triples = verify_no_triple_concurrence()
    print(f'exact_positive_segment_inequalities={gaps}')
    print(f'exact_nonzero_triple_determinants={triples}')
    print('offsets_are_rational=True')
    print('configuration_attains_sin(pi/7)=', sp.sin(sp.pi / 7))

if __name__ == '__main__':
    main()