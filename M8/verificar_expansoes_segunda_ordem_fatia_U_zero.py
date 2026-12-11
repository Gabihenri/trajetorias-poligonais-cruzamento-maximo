import sympy as sp

"""
Reproduces the leading determinant coefficients for the slice
U_0=...=U_8=0 of the fully degenerate M=8 limiting skeleton.

This is an exact symbolic audit of a restricted perturbation slice, not
a proof for the whole degenerate branch. Points are
P_i(e)=P_i^*+e^2 V_i. For each nonconsecutive segment pair, the script
prints the first nonzero coefficient of each of the four orientation
determinants. Proper crossing requires products (1,2)<0 and (3,4)<0.
"""

e = sp.symbols("e")
P0 = [(-1, 0), (1, 0), (0, 0), (2, 2), (0, 0),
      (0, 0), (0, 0), (1, -1), (-1, 1)]
v = sp.symbols(" ".join(f"v{i}{c}" for i in range(9) for c in "xy"))
V = [sp.Matrix(v[2*i:2*i+2]) for i in range(9)]
P = [sp.Matrix(P0[i]) + e**2 * V[i] for i in range(9)]

def orient(A, B, C):
    return sp.det(sp.Matrix.hstack(B-A, C-A))

def first_nonzero(poly):
    poly = sp.Poly(sp.expand(poly), e)
    for k in range(5):
        c = sp.factor(poly.coeff_monomial(e**k))
        if c != 0:
            return k, c
    return None, sp.Integer(0)

for i in range(1, 9):
    for j in range(i+2, 9):
        ds = [
            orient(P[i-1], P[i], P[j-1]),
            orient(P[i-1], P[i], P[j]),
            orient(P[j-1], P[j], P[i-1]),
            orient(P[j-1], P[j], P[i]),
        ]
        lead = [first_nonzero(d) for d in ds]
        print(f"({i},{j})")
        for n, (order, coeff) in enumerate(lead, start=1):
            print(f"  Delta{n}: order={order}, coeff={coeff}")
