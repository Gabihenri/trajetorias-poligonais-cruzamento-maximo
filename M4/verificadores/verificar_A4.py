#!/usr/bin/env python3
"""Verificação simbólica exata da construção de M=4. Requer SymPy."""
import sympy as sp

d = sp.symbols("d", positive=True)
u, v = sp.symbols("u v")

P = [
    sp.Matrix([2, -2*d]),
    sp.Matrix([0, 0]),
    sp.Matrix([1, d]),
    sp.Matrix([1, -3*d]),
    sp.Matrix([1-d**2, 3*d]),
]
w = [P[i+1] - P[i] for i in range(4)]

pairs = [(0, 2), (0, 3), (1, 3)]
expected_parameters = [
    (sp.Rational(1, 2), sp.Rational(1, 2)),
    ((6+d**2)/(2*(6-d**2)), 2/(6-d**2)),
    (3*(2-d**2)/(6+d**2), 4/(6+d**2)),
]
expected_points = [
    sp.Matrix([1, -d]),
    sp.Matrix([3*(2-d**2)/(6-d**2), -3*d*(2-d**2)/(6-d**2)]),
    sp.Matrix([3*(2-d**2)/(6+d**2), 3*d*(2-d**2)/(6+d**2)]),
]

for (i, j), (ue, ve), point_expected in zip(
    pairs, expected_parameters, expected_points
):
    solution = sp.solve(P[i] + u*w[i] - P[j] - v*w[j], (u, v), dict=True)
    assert len(solution) == 1
    solution = solution[0]
    assert sp.simplify(solution[u] - ue) == 0
    assert sp.simplify(solution[v] - ve) == 0
    point = sp.simplify(P[i] + solution[u]*w[i])
    assert all(sp.simplify(point[k] - point_expected[k]) == 0 for k in range(2))

# Abscissas: x(I24) < x(I14) < x(I13)=1 for d>0, d<1/3.
x13 = sp.Integer(1)
x14 = 3*(2-d**2)/(6-d**2)
x24 = 3*(2-d**2)/(6+d**2)
assert sp.simplify(x14 - x24 - 6*d**2*(2-d**2)/((6-d**2)*(6+d**2))) == 0
assert sp.simplify(1 - x14 - 2*d**2/(6-d**2)) == 0
assert sp.factor(x24) == x24

# Exact sine expressions for the three nonconsecutive pairs.
def sine_abs(a, b):
    det = sp.det(sp.Matrix.hstack(a, b))
    return sp.factor(sp.Abs(det) / (sp.sqrt(a.dot(a))*sp.sqrt(b.dot(b))))

s13 = sine_abs(w[0], w[2])
s14 = sine_abs(w[0], w[3])
s24 = sine_abs(w[1], w[3])

target = [
    1/sp.sqrt(1+d**2),
    (6-d**2)/(sp.sqrt(1+d**2)*sp.sqrt(36+d**2)),
    (6+d**2)/(sp.sqrt(1+d**2)*sp.sqrt(36+d**2)),
]
for got, want in zip((s13, s14, s24), target):
    assert sp.simplify(got**2 - want**2) == 0

# The first pair has sine strictly below 1 for d>0; all three tend to 1.
assert sp.limit(s13, d, 0, dir="+") == 1
assert sp.limit(s14, d, 0, dir="+") == 1
assert sp.limit(s24, d, 0, dir="+") == 1

print("OK: 3 sistemas de interseção resolvidos exatamente.")
print("OK: parâmetros e pontos de cruzamento coincidem com as fórmulas.")
print("OK: abscissas distintas: x(I24) < x(I14) < x(I13).")
print("OK: 3 expressões de seno verificadas simbolicamente.")
print("OK: os três senos tendem a 1 quando d -> 0+.")
print("Nota: a prova de não atingimento é geométrica e está no arquivo demonstracao_A4_familia_e_supremo.md.")
