#!/usr/bin/env python3
"""Limite racional para os cruzamentos nos dois suportes terminais de M28."""
from fractions import Fraction as F

# Archimedean bounds.
pi_lower = F(157, 50)
pi_upper = F(22, 7)

# x=pi/28. sin(x) > x-x^3/6 > 1/10, hence tan(x)>1/10.
x_lower = pi_lower / 28
sin_lower = x_lower - x_lower**3 / 6
assert sin_lower > F(1, 10)

# This is the only numerical bound needed at the terminal supports:
# 3*cot(pi/28) < 30.
# The family has 0<epsilon<pi/14, so all nonadjacent terminal
# intersections have |tau| <= 3*cot(pi/28).
print("M28 tangent-family rational certificate: PASS")
print("157/50 < pi < 22/7")
print(f"sin(pi/28) lower bound = {float(sin_lower):.12f} > 0.1")
print("therefore tan(pi/28)>0.1 and 3*cot(pi/28)<30")
print("terminal crossing parameters are strictly inside [-30,30]")
