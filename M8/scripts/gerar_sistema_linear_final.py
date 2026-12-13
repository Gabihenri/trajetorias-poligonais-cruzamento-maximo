#!/usr/bin/env python3
"""Exact rational linear system for the M8 final-crossing subsystem.

Fixed data: positive pairwise-distinct rational r4,...,r8 and rational H3<0.
Variables: q4,...,q8 and terminal height H8.
A row (a4,a5,a6,a7,a8,aH8,b) represents
a4*q4+...+a8*q8+aH8*H8+b > 0.

Includes:
- q_j>0 and q_j in the open vertical interval of S_j;
- required alternating signs H4>0,H5<0,H6>0,H7<0,H8>0;
- all 24 interval comparisons for crossings (4,6),(4,7),(4,8),
  (5,7),(5,8),(6,8).

It does not include S3 crossings, U/V constraints, distinctness of all
crossing points, or triple-concurrency exclusions. It does not solve LPs.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import permutations
from typing import Dict, List, Tuple

Form = Tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]
ZERO: Form = (Fraction(0),) * 7

def F(x) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(str(x))

def sub(x: Form, y: Form) -> Form:
    return tuple(a-b for a,b in zip(x,y))  # type: ignore

def scale(c: Fraction, x: Form) -> Form:
    return tuple(c*a for a in x)  # type: ignore

def qvar(j: int) -> Form:
    z = list(ZERO); z[j-4] = Fraction(1)
    return tuple(z)  # type: ignore

def h8var() -> Form:
    z = list(ZERO); z[5] = Fraction(1)
    return tuple(z)  # type: ignore

def const(c: Fraction) -> Form:
    z = list(ZERO); z[6] = c
    return tuple(z)  # type: ignore

def angular_orders():
    """All decreasing total orders with 4>5, 6>7, and 6>8."""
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
    if h3 >= 0:
        raise ValueError("This branch requires H3<0.")
    if any(r[j] <= 0 for j in range(4,9)):
        raise ValueError("All r_j must be positive.")
    if len(set(r.values())) != 5:
        raise ValueError("Pairwise-distinct r_j required; equality walls are separate cases.")
    actual = tuple(sorted(r, key=lambda j:-r[j]))
    if tuple(order) != actual:
        raise ValueError("The supplied order does not match the r values.")
    if not (r[4]>r[5] and r[6]>r[7] and r[6]>r[8]):
        raise ValueError("Required partial angular order is not satisfied.")

    s = {j:scale(r[j],qvar(j)) for j in range(4,9)}
    H = {3:const(h3)}
    for j in range(4,8):
        den = r[j]-r[j+1]
        if den == 0:
            raise ValueError("Adjacent equal directions require a separate case.")
        H[j] = scale(F(1)/den,sub(s[j],s[j+1]))
    H[8] = h8var()

    intervals = {
        4:(H[3],H[4]), 5:(H[5],H[4]), 6:(H[5],H[6]),
        7:(H[7],H[6]), 8:(H[7],H[8])
    }
    rows: List[Tuple[str,Form]] = []
    def put(label,form): rows.append((label,form))

    for j,sgn in ((4,1),(5,-1),(6,1),(7,-1),(8,1)):
        put(f"sign H{j}",scale(F(sgn),H[j]))

    for j,(lo,hi) in intervals.items():
        put(f"q{j}>0",qvar(j))
        put(f"q{j}>L{j}",sub(qvar(j),lo))
        put(f"q{j}<U{j}",sub(hi,qvar(j)))

    for j,k in PAIRS:
        delta = r[j]-r[k]
        if delta == 0:
            raise ValueError("A required pair has parallel directions; separate case.")
        C = sub(s[j],s[k])
        lj,uj = intervals[j]; lk,uk = intervals[k]
        for label,T,want_greater in (
            (f"S{j} lower",lj,True),(f"S{k} lower",lk,True),
            (f"S{j} upper",uj,False),(f"S{k} upper",uk,False)):
            phi = sub(C,scale(delta,T))
            sign = (1 if want_greater else -1)*(1 if delta>0 else -1)
            put(f"H{j}{k} in {label}",scale(F(sign),phi))
    return rows

def evaluate(form: Form, values: Dict[str,Fraction]) -> Fraction:
    total = form[6]
    for j in range(4,9):
        total += form[j-4]*F(values[f"q{j}"])
    return total + form[5]*F(values["H8"])

def self_test() -> None:
    """Structural regression checks; not a feasibility or geometry proof."""
    orders = angular_orders()
    assert len(orders) == 20, f"expected 20 angular cells, got {len(orders)}"
    r = {4:Fraction(9), 5:Fraction(7), 6:Fraction(6),
         7:Fraction(3), 8:Fraction(2)}
    order = (4,5,6,7,8)
    rows = build_system(r, Fraction(-1), order)
    assert len(rows) == 44, f"expected 44 strict inequalities, got {len(rows)}"
    assert len({name for name,_ in rows}) == 44, "duplicate inequality labels"
    assert all(len(form)==7 and all(isinstance(c,Fraction) for c in form)
               for _,form in rows), "non-rational or malformed row"
    assert sum(name.startswith("H") and " in " in name for name,_ in rows)==24
    assert sum(name.startswith("sign H") for name,_ in rows)==5
    assert sum(name.startswith("q") for name,_ in rows)==15
    print("SELF-TEST OK: 20 angular cells; 44 exact-rational inequalities.")
    print("Scope remains the final-crossing subsystem only.")

if __name__ == "__main__":
    self_test()
