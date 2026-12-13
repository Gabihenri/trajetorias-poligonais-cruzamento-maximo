#!/usr/bin/env python3
"""Build exact rational strict-linear systems for the six M8 final crossings.

Scope:
- fixed positive rational r4,...,r8, pairwise distinct;
- fixed rational H3;
- one of the 20 compatible strict angular orders;
- variables q=(q4,q5,q6,q7,q8).

The script builds inequalities g(q)>0 as rational coefficient vectors
(a4,a5,a6,a7,a8,b), meaning sum(ai*qi)+b > 0.
It does not solve the LP and does not claim global M8 infeasibility.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import permutations
from typing import Dict, List, Tuple

Q = Tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]
ZERO = (Fraction(0),) * 6

def F(x) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(str(x))

def add(x: Q, y: Q) -> Q:
    return tuple(a+b for a,b in zip(x,y))  # type: ignore

def sub(x: Q, y: Q) -> Q:
    return tuple(a-b for a,b in zip(x,y))  # type: ignore

def scale(c: Fraction, x: Q) -> Q:
    return tuple(c*a for a in x)  # type: ignore

def var(j: int) -> Q:
    z = list(ZERO)
    z[j-4] = Fraction(1)
    return tuple(z)  # type: ignore

def constant(c: Fraction) -> Q:
    z = list(ZERO)
    z[5] = c
    return tuple(z)  # type: ignore

def dot_const(c: Fraction, x: Q) -> Q:
    return scale(c, x)

def angular_orders():
    """All total orders, decreasing, with 4>5, 6>7, 6>8."""
    out = []
    for p in permutations((4,5,6,7,8)):
        pos = {v:i for i,v in enumerate(p)}
        if pos[4] < pos[5] and pos[6] < pos[7] and pos[6] < pos[8]:
            out.append(p)
    return out

PAIRS = ((4,6),(4,7),(4,8),(5,7),(5,8),(6,8))

def build_system(r_in: Dict[int, Fraction], h3_in: Fraction, order):
    r = {j:F(r_in[j]) for j in range(4,9)}
    h3 = F(h3_in)
    if any(r[j] <= 0 for j in range(4,9)):
        raise ValueError("All r_j must be positive.")
    if len(set(r.values())) != 5:
        raise ValueError("This routine handles pairwise distinct r_j only.")
    if tuple(sorted(order, key=lambda j: -r[j])) != tuple(order):
        raise ValueError("The supplied order does not match the r values.")
    if not (r[4] > r[5] and r[6] > r[7] and r[6] > r[8]):
        raise ValueError("The required angular partial order is not satisfied.")

    # s_j=q_j*r_j, represented as a linear form.
    s = {j:scale(r[j], var(j)) for j in range(4,9)}

    # H4,...,H7 as linear forms in q.
    H = {3:constant(h3)}
    for j in range(4,8):
        den = r[j]-r[j+1]
        H[j] = scale(F(1)/den, sub(s[j],s[j+1]))
    H[8] = None  # terminal endpoint height is not a shared vertex.

    inequalities: List[Tuple[str,Q]] = []
    def put(label, form):
        inequalities.append((label, form))

    # q_j > 0 and q_j lies strictly inside segment S_j.
    for j in range(4,9):
        put(f"q{j}>0", var(j))
    intervals = {
        4:(H[3],H[4]),
        5:(H[5],H[4]),
        6:(H[5],H[6]),
        7:(H[7],H[6]),
        # H8 is the terminal endpoint height and is not determined here.
        # This routine therefore omits the upper endpoint test for S8.
    }
    for j,(lo,hi) in intervals.items():
        put(f"q{j}>L{j}", sub(var(j),lo))
        put(f"q{j}<U{j}", sub(hi,var(j)))

    # Pairwise crossing heights must lie in both segment intervals.
    # For S8, its upper endpoint H8 is a separate free terminal parameter;
    # consequently only comparisons against the known lower endpoint H7
    # are included here. Supply H8 in an extended model for full M8.
    for j,k in PAIRS:
        delta = r[j]-r[k]
        C = sub(s[j],s[k])
        # Each pair's known lower and upper bounds from I_j intersect I_k.
        lower = [H[3] if j==4 else H[5] if j in (5,6) else H[7],
                 H[3] if k==4 else H[5] if k in (5,6) else H[7]]
        # Known upper endpoints; H8 is intentionally excluded.
        upper_map = {4:H[4],5:H[4],6:H[6],7:H[6]}
        upper = [upper_map[x] for x in (j,k) if x in upper_map]
        for idx,T in enumerate(lower):
            phi = sub(C, scale(delta,T))
            # H_jk > T if delta>0, otherwise reverse.
            put(f"H{j}{k}>lower{idx}", phi if delta>0 else scale(F(-1),phi))
        for idx,T in enumerate(upper):
            phi = sub(C, scale(delta,T))
            # H_jk < T if delta>0, otherwise reverse.
            put(f"H{j}{k}<upper{idx}", scale(F(-1),phi) if delta>0 else phi)

    return inequalities

if __name__ == "__main__":
    orders = angular_orders()
    print("compatible angular orders:", len(orders))
    for i,p in enumerate(orders,1):
        print(i, ">".join(map(str,p)))
    print("\nPass rational r-values and H3 to build_system() from an importing script.")
