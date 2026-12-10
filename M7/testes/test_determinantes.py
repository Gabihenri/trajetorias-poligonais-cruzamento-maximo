#!/usr/bin/env python3
"""Testes de regressão independentes para os 35 determinantes de M=7.

Executar:
    python -m pytest -q M7/testes/test_determinantes.py

Dependência: sympy.
"""
from itertools import combinations
import sympy as sp

p, q, r, s, v, h, a, b, c = sp.symbols(
    "p q r s v h a b c", real=True
)
Q = {
    1: (0, 0), 2: (p, 1), 3: (1, 0), 4: (q, h),
    5: (r, a), 6: (s, b), 7: (v, c),
}

def determinant(i, j, k):
    ti, zi = Q[i]
    tj, zj = Q[j]
    tk, zk = Q[k]
    return sp.expand((tk-ti)*(zj-zi) - (tj-ti)*(zk-zi))

EXPECTED = {
(1,2,3): 1,
(1,2,4): q-p*h,
(1,2,5): r-p*a,
(1,2,6): s-p*b,
(1,2,7): v-p*c,
(1,3,4): -h,
(1,3,5): -a,
(1,3,6): -b,
(1,3,7): -c,
(1,4,5): h*r-q*a,
(1,4,6): h*s-q*b,
(1,4,7): h*v-q*c,
(1,5,6): a*s-b*r,
(1,5,7): a*v-c*r,
(1,6,7): b*v-c*s,
(2,3,4): h*p-h-q+1,
(2,3,5): a*p-a-r+1,
(2,3,6): b*p-b-s+1,
(2,3,7): c*p-c-v+1,
(2,4,5): a*p-a*q-h*p+h*r+q-r,
(2,4,6): b*p-b*q-h*p+h*s+q-s,
(2,4,7): c*p-c*q-h*p+h*v+q-v,
(2,5,6): -a*p+a*s+b*p-b*r+r-s,
(2,5,7): -a*p+a*v+c*p-c*r+r-v,
(2,6,7): -b*p+b*v+c*p-c*s+s-v,
(3,4,5): -a*q+a+h*r-h,
(3,4,6): -b*q+b+h*s-h,
(3,4,7): -c*q+c+h*v-h,
(3,5,6): a*s-a-b*r+b,
(3,5,7): a*v-a-c*r+c,
(3,6,7): b*v-b-c*s+c,
(4,5,6): -a*q+a*s+b*q-b*r+h*r-h*s,
(4,5,7): -a*q+a*v+c*q-c*r+h*r-h*v,
(4,6,7): -b*q+b*v+c*q-c*s+h*s-h*v,
(5,6,7): a*s-a*v-b*r+b*v+c*r-c*s,
}

def test_exactly_35_triples():
    assert list(combinations(range(1, 8), 3)) == list(EXPECTED)

def test_all_35_determinants_match_independent_expansions():
    for triple, expected in EXPECTED.items():
        assert sp.expand(determinant(*triple) - expected) == 0, triple

def test_ten_determinants_outside_the_five_chains():
    chain = {
        (1,2,3),(1,3,4),(1,4,5),(1,5,6),(1,6,7),
        (1,2,4),(2,3,4),(2,4,5),(2,5,6),(2,6,7),
        (1,2,5),(2,3,5),(3,4,5),(3,5,6),(3,6,7),
        (1,2,6),(2,3,6),(3,4,6),(4,5,6),(4,6,7),
        (1,2,7),(2,3,7),(3,4,7),(4,5,7),(5,6,7),
    }
    outside = sorted(set(EXPECTED) - chain)
    assert outside == [
        (1,3,5),(1,3,6),(1,3,7),(1,4,6),(1,4,7),
        (1,5,7),(2,4,6),(2,4,7),(2,5,7),(3,5,7),
    ]

def test_corrected_E234_formula():
    assert sp.expand(determinant(2,3,4) - (h*p-h-q+1)) == 0
