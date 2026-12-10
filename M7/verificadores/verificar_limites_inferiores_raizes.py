"""Verifica as 12 diferenças entre limites inferiores L1,L2 e raízes externas em c.

Dependência: sympy. Execução:
python M7/verificadores/verificar_limites_inferiores_raizes.py
"""
import sympy as sp

p, q, r, s, v, h, a = sp.symbols("p q r s v h a", real=True)
L1 = -(v - 1) / (1 - p)
L2 = (a * (v - q) + h * (r - v)) / (r - q)
T = [
    sp.Integer(0),
    h * v / q,
    a * v / r,
    1 + (v - p) * (h - 1) / (q - p),
    1 + (v - p) * (a - 1) / (r - p),
    (v - 1) * a / (r - 1),
]

# Formas fatoradas obtidas por factor(L_i - T_j), sem hipóteses adicionais.
expected = [
    (v - 1) / (p - 1),
    -(h*p*v - h*v - q*v + q) / (q*(p - 1)),
    -(a*p*v - a*v - r*v + r) / (r*(p - 1)),
    -(p - v)*(h*p - h - q + 1) / ((p - 1)*(p - q)),
    -(p - v)*(a*p - a - r + 1) / ((p - 1)*(p - r)),
    -(v - 1)*(a*p - a - r + 1) / ((p - 1)*(r - 1)),
    (a*q - a*v - h*r + h*v) / (q - r),
    (q - v)*(a*q - h*r) / (q*(q - r)),
    (r - v)*(a*q - h*r) / (r*(q - r)),
    (q - v)*(a*p - a*q - h*p + h*r + q - r) / ((p - q)*(q - r)),
    (r - v)*(a*p - a*q - h*p + h*r + q - r) / ((p - r)*(q - r)),
    (r - v)*(a*q - a - h*r + h) / ((q - r)*(r - 1)),
]

actual = [sp.factor(L - root) for L in (L1, L2) for root in T]
for index, (lhs, rhs) in enumerate(zip(actual, expected), start=1):
    if sp.cancel(lhs - rhs) != 0:
        raise AssertionError(f"Falha na identidade {index}: {lhs} != {rhs}")

print("OK: 12/12 diferenças verificadas simbolicamente.")
print("Nota: a verificação algébrica não prova sinais sob o sistema admissível.")
