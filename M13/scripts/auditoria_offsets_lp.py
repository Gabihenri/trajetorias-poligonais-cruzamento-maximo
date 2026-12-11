#!/usr/bin/env python3
"""Numerical feasibility audit for M=13 at theta_i=(i-1) pi/14.

Requires numpy and scipy. This is a floating-point diagnostic, not an exact proof.
"""
from itertools import product
import math
import numpy as np
from scipy.optimize import linprog

M = 13
THETA = np.arange(M, dtype=float) * math.pi / 14
NVAR = M + 1  # c_0,...,c_12, common strict margin delta


def t_coeff(i: int, j: int) -> np.ndarray:
    """Coefficient row for t_ij on line i, in the c variables."""
    angle = THETA[j] - THETA[i]
    row = np.zeros(M)
    row[i] = math.cos(angle) / math.sin(angle)
    row[j] = -1.0 / math.sin(angle)
    return row


def constraints(signs):
    rows = []
    for i in range(1, M - 1):
        s = signs[i - 1]
        left = t_coeff(i, i - 1)
        right = t_coeff(i, i + 1)
        for j in range(M):
            if j in (i - 1, i, i + 1):
                continue
            middle = t_coeff(i, j)
            # s*(middle-left) >= delta and s*(right-middle) >= delta
            for gap in (middle - left, right - middle):
                row = np.zeros(NVAR)
                row[:M] = -s * gap
                row[M] = 1.0
                rows.append(row)
    return np.asarray(rows)


def test_orientation(signs):
    A = constraints(signs)
    # Homogeneity permits delta >= 1 whenever a strictly feasible solution exists.
    # Fix c_0=0 to remove the common translation of all lines.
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
    for signs in product((-1, 1), repeat=M - 2):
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
