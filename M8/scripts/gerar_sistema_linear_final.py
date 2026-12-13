#!/usr/bin/env python3
"""Exact rational linear system for the six M8 final crossings.

Fixed data: positive pairwise-distinct rational r4,...,r8 and rational H3.
Variables: q4,...,q8 and the terminal height H8.
Each returned row is (a4,a5,a6,a7,a8,aH8,b), representing
a4*q4+...+a8*q8+aH8*H8+b > 0.

This builds the complete 24 interval comparisons for pairs
(4,6),(4,7),(4,8),(5,7),(5,8),(6,8), plus q_j interiority.
It does not solve the LP and does not certify global M8 infeasibility.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import permutations
from typing import Dict, List, Tuple

Form = Tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]
ZERO: Form = (Fraction(0),) * 7

def F(x) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(str(x))

def add(x: Form, y: Form) -> Form:
    return tuple(a+b for a,b in zip(x,y))  # type: ignore

def sub(x: Form, y: Form) -> Form:
    return tuple(a-b for a,b in zip(x,y))  # type: ignore

def scale(c: Fraction, x: Form) -> Form:
    return tuple(c*a for a in x)  # type: ignore

def qvar(j: int) -> Form:
    z = list(ZERO)
    z[j-4] = Fraction(1)
    return tuple(z)  # type: ignore

def h8var() -> Form:
    z = list(ZERO)
    z[5] = Fraction(1)
    return tuple(z)  # type: ignore

def const(c: Fraction) -> Form:
    z = list(ZERO)
    z[6] = c
    return tuple(z)  # type: ignore

def angular_orders():
    """All decreasing total orders with 4>5, 6>7, and 6>8."""
    out = []
    for p in permutations((4, 5, 6, 7, 8)):
        pos = {v: i for i, v in enumerate(p)}
        if pos[4] < pos[5] and pos[6] < pos[7] and pos[6] < pos[8]:
            out.append(p)
    return out

PAIRS = ((4, 6), (4, 7), (4, 8), (5, 7), (5, 8), (6, 8))

def build_system(r_in: Dict[int, Fraction], h3_in: Fraction, order):
    r = {j: F(r_in[j]) for j in range(4, 9)}
    h3 = F(h3_in)
    if any(r[j] <= 0 for j in range(4, 9)):
        raise ValueError("All r_j must be positive.")
    if len(set(r.values())) != 5:
        raise ValueError("Pairwise-distinct r_j required; equality walls are separate cases.")
    actual_order = tuple(sorted(r, key=lambda j: -r[j]))
    if tuple(order) != actual_order:
        raise ValueError("The supplied order does not match the r values.")
    if not (r[4] > r[5] and r[6] > r[7] and r[6] > r[8]):
        raise ValueError("Required partial angular order is not satisfied.")

    s = {j: scale(r[j], qvar(j)) for j in range(4, 9)}
    H = {3: const(h3)}
    for j in range(4, 8):
        den = r[j] - r[j+1]
        if den == 0:
            raise ValueError("Adjacent equal directions require a separate degeneracy analysis.")
        H[j] = scale(F(1) / den, sub(s[j], s[j+1]))
    H[8] = h8var()

    intervals = {
        4: (H[3], H[4]),
        5: (H[5], H[4]),
        6: (H[5], H[6]),
        7: (H[7], H[6]),
        8: (H[7], H[8]),
    }
    rows: List[Tuple[str, Form]] = []

    def put(label: str, form: Form):
        rows.append((label, form))

    # q_j is the height of the interior point Y_j on S_j.
    for j in range(4, 9):
        lo, hi = intervals[j]
        put(f"q{j}>0", qvar(j))
        put(f"q{j}>L{j}", sub(qvar(j), lo))
        put(f"q{j}<U{j}", sub(hi, qvar(j)))

    # All four interval comparisons for each of the six required crossings.
    for j, k in PAIRS:
        delta = r[j] - r[k]
        if delta == 0:
            raise ValueError("A required pair has parallel directions; separate case.")
        C = sub(s[j], s[k])
        lower_j, upper_j = intervals[j]
        lower_k, upper_k = intervals[k]
        for label, T, want_greater in (
            (f"S{j} lower", lower_j, True),
            (f"S{k} lower", lower_k, True),
            (f"S{j} upper", upper_j, False),
            (f"S{k} upper", upper_k, False),
        ):
            # H_jk > T iff (C-T*delta)/delta > 0.
            # H_jk < T iff (C-T*delta)/delta < 0.
            phi = sub(C, scale(delta, T))
            sign = (1 if want_greater else -1) * (1 if delta > 0 else -1)
            put(f"H{j}{k} in {label}", scale(F(sign), phi))

    return rows

def evaluate(form: Form, values: Dict[str, Fraction]) -> Fraction:
    total = form[6]
    for j in range(4, 9):
        total += form[j-4] * F(values[f"q{j}"])
    total += form[5] * F(values["H8"])
    return total

if __name__ == "__main__":
    orders = angular_orders()
    print("compatible angular orders:", len(orders))
    for i, p in enumerate(orders, 1):
        print(i, ">".join(map(str, p)))
    print("The builder returns exact rational rows for a supplied rational cell.")
