#!/usr/bin/env python3
"""Verificação racional do limite que fecha os extremos da família M26."""
from fractions import Fraction as F

# Archimedean bound pi > 157/50.
pi_lower = F(157, 50)
x_lower = pi_lower / 26

# sin(x) > x - x^3/6 > 1/10, hence tan(x)>1/10 and 3*cot(x)<30.
sin_lower = x_lower - x_lower**3 / 6
assert sin_lower > F(1, 10)

print("M26 tangent-family rational bound: PASS")
print("pi > 157/50")
print(f"lower bound for sin(pi/26): {float(sin_lower):.12f} > 0.1")
print("therefore 3*cot(pi/26) < 30")
print("endpoint truncations at tangent parameters +30 and -30 are strict")
