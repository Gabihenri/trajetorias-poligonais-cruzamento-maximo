#!/usr/bin/env python3
"""Certificado racional das cotas de parâmetros para a construção M27."""
from fractions import Fraction as F

PI_LO = F(157, 50)
PI_HI = F(22, 7)

# Adjacent supports: tan(pi/56) < 1/10.
x_hi = PI_HI / 56
tan_upper = x_hi / (1 - x_hi*x_hi/2)
assert tan_upper < F(1, 10)

# Nonadjacent supports: tan(13*pi/28) = cot(pi/28) < 10.
x_lo = PI_LO / 28
sin_lower = x_lo - x_lo**3 / 6
assert sin_lower > F(1, 10)

# Signed residues of 29*m modulo 56, for nonconsecutive differences.
residues = []
for m in range(2, 27):
    r = (29*m) % 56
    if r > 28:
        r -= 56
    residues.append(r)

assert len(residues) == 25
assert max(abs(r) for r in residues) == 26
assert all(abs(r) <= 26 for r in residues)

print("M27 tangent-circle rational certificate: PASS")
print("157/50 < pi < 22/7")
print(f"tan(pi/56) upper bound = {float(tan_upper):.12f} < 0.1")
print(f"sin(pi/28) lower bound = {float(sin_lower):.12f} > 0.1")
print("therefore 3*cot(pi/56) > 30 and 3*cot(pi/28) < 30")
print(f"nonconsecutive residues checked: {len(residues)}/25")
print(f"maximum absolute residue: {max(abs(r) for r in residues)}")
print("all nonconsecutive crossing parameters have absolute value < 30")
