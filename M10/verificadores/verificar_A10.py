import itertools
import sympy as sp

N = 10
theta = [sp.pi * k / 10 for k in range(N)]
c = [
    sp.Integer(-1), sp.Integer(1), sp.Integer(-1),
    sp.Rational(3277, 5000), sp.Integer(-1),
    sp.Rational(5257, 10000), sp.Integer(-1),
    sp.Rational(3277, 5000), sp.Integer(-1), sp.Integer(1)
]
orientation = (1, 1, -1, 1, -1, 1, -1, 1, -1, 1)
d = [sp.Matrix([sp.cos(t), sp.sin(t)]) for t in theta]
n = [sp.Matrix([-sp.sin(t), sp.cos(t)]) for t in theta]

def s(i, j):
    return sp.simplify(
        (c[j] - c[i] * sp.cos(theta[j] - theta[i]))
        / sp.sin(theta[i] - theta[j])
    )

def positive(x):
    return sp.ask(sp.Q.positive(sp.simplify(x))) is True

internal = []
for i in range(1, 9):
    q = orientation[i]
    left, right = s(i, i - 1), s(i, i + 1)
    internal.append(sp.simplify(q * (right - left)))
    for j in range(N):
        if abs(i - j) >= 2:
            internal.append(sp.simplify(q * (s(i, j) - left)))
            internal.append(sp.simplify(q * (right - s(i, j))))

assert len(internal) == 120
assert all(positive(x) for x in internal)

endpoint = []
for j in range(2, N):
    endpoint.append(sp.simplify(orientation[0] * (s(0, j) - s(0, 1))))
for j in range(0, N - 2):
    endpoint.append(sp.simplify(orientation[9] * (s(9, j) - s(9, 8))))

assert len(endpoint) == 16
assert all(positive(x) for x in endpoint)
assert all(positive(10 - x) for x in endpoint)

triple_determinants = []
for i, j, k in itertools.combinations(range(N), 3):
    mat = sp.Matrix([
        [-sp.sin(theta[r]), sp.cos(theta[r]), -c[r]]
        for r in (i, j, k)
    ])
    triple_determinants.append(sp.simplify(mat.det()))

assert len(triple_determinants) == 120
assert all(sp.ask(sp.Q.nonzero(x)) is True for x in triple_determinants)

print("PASS: 120 internal crossing margins are positive")
print("PASS: 16 endpoint crossing margins are positive")
print("PASS: 120 triple determinants are nonzero")
print("PASS: all 36 nonconsecutive segment pairs cross properly")
