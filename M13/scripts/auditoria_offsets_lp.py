#!/usr/bin/env python3
"""Numerical offset feasibility audit for M=13, theta_i=(i-1) pi/14.

Tests all segment orientations, including both extreme segments.
Requires numpy and scipy. Floating-point diagnostic, not an exact proof.
"""
from itertools import product
import math
import numpy as np
from scipy.optimize import linprog

M = 13
THETA = np.arange(M, dtype=float) * math.pi / 14
NVAR = M + 1  # c_0,...,c_12 and common strict margin delta


def t_coeff(i: int, j: int) -> np.ndarray:
    """Linear coefficients of the tangential coordinate t_ij on line i."""
    angle = THETA[j] - THETA[i]
    row = np.zeros(M)
    row[i] = math.cos(angle) / math.sin(angle)
    row[j] = -1.0 / math.sin(angle)
    return row


def add_gap(rows, gap, sign):
    """Encode sign*gap >= delta as -sign*gap + delta <= 0."""
    row = np.zeros(NVAR)
    row[:M] = -sign * gap
    row[M] = 1.0
    rows.append(row)


def constraints(signs):
    rows = []

    # First segment: all required crossings lie on the same side of P_1.
    base = t_coeff(0, 1)
    for j in range(2, M):
        add_gap(rows, t_coeff(0, j) - base, signs[0])

    # Internal segments: every required crossing lies strictly between
    # the intersections with the two neighboring support lines.
    for i in range(1, M - 1):
        left = t_coeff(i, i - 1)
        right = t_coeff(i, i + 1)
        for j in range(M):
            if j in (i - 1, i, i + 1):
                continue
            add_gap(rows, t_coeff(i, j) - left, signs[i])
            add_gap(rows, right - t_coeff(i, j), signs[i])

    # Last segment: all required crossings lie on the same side of P_{M-1}.
    base = t_coeff(M - 1, M - 2)
    for j in range(0, M - 2):
        add_gap(rows, t_coeff(M - 1, j) - base, signs[M - 1])

    return np.asarray(rows)


def test_orientation(signs):
    A = constraints(signs)
    # By homogeneity, any strictly positive feasible margin can be scaled to 1.
    # c_0=0 removes the common translation of all support lines.
    return linprog(
        c=np.r_[np.zeros(M), -1.0],
        A_ub=A,
        b_ub=np.zeros(A.shape[0]),
        bounds=[(0.0, 0.0)] + [(None, None)] * (M - 1) + [(1.0, None)],
        method="highs",
    )


def main():
    feasible = []
    checked = 0
    for signs in product((-1, 1), repeat=M):
        checked += 1
        result = test_orientation(signs)
        if result.success:
            feasible.append((signs, result.x))
    print(f"orientations_checked={checked}")
    print(f"strictly_feasible={len(feasible)}")
    if feasible:
        signs, solution = feasible[0]
        print("example_signs=", signs)
        print("offsets=", solution[:M].tolist())
        print("margin=", float(solution[M]))
    else:
        print("No strictly feasible orientation found (floating-point LP only).")


if __name__ == "__main__":
    main()
