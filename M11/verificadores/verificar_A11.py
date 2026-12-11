import itertools
import sympy as sp

N = 11
theta = [sp.pi * k / 12 for k in range(N)]
c = [
    sp.Integer(0), -sp.Rational(3654, 9605), -sp.Rational(5, 491),
    -sp.Rational(576, 1447), sp.Integer(0), -sp.Rational(421, 1167),
    sp.Rational(32, 517), -sp.Rational(2622, 9415),
    sp.Rational(1111, 6991), -sp.Rational(1220, 7039),
    sp.Rational(389, 1684)
]
orientation = (-1, 1, -1, 1, -1, 1, -1, 1, -1)

def parameter(i, j):
    return sp.trigsimp(
        (c[j] - c[i] * sp.cos(theta[j] - theta[i]))
        / sp.sin(theta[i] - theta[j])
    )

def positive(value):
    return sp.ask(sp.Q.positive(sp.simplify(value))) is True

internal_margins = []
for i, sign in zip(range(1, 10), orientation):
    left, right = parameter(i, i - 1), parameter(i, i + 1)
    for j in range(N):
        if abs(i - j) >= 2:
            internal_margins.append(sp.simplify(sign * (parameter(i, j) - left)))
            internal_margins.append(sp.simplify(sign * (right - parameter(i, j))))

assert len(internal_margins) == 144
assert all(positive(x) for x in internal_margins)

endpoint_margins = []
entry_first = parameter(0, 1)
for j in range(2, N):
    delta = sp.simplify(entry_first - parameter(0, j))
    endpoint_margins.extend([delta, sp.simplify(10 - delta)])

entry_last = parameter(10, 9)
for j in range(0, 9):
    delta = sp.simplify(parameter(10, j) - entry_last)
    endpoint_margins.extend([delta, sp.simplify(10 - delta)])

assert len(endpoint_margins) == 36
assert all(positive(x) for x in endpoint_margins)

triple_determinants = []
for i, j, k in itertools.combinations(range(N), 3):
    matrix = sp.Matrix([
        [-sp.sin(theta[r]), sp.cos(theta[r]), -c[r]]
        for r in (i, j, k)
    ])
    triple_determinants.append(sp.trigsimp(matrix.det()))

assert len(triple_determinants) == 165
assert all(sp.ask(sp.Q.nonzero(x)) is True for x in triple_determinants)

print("PASS: 144 internal crossing margins are positive")
print("PASS: 36 endpoint margins are positive")
print("PASS: 165 triple determinants are nonzero")
print("PASS: all 45 nonconsecutive segment pairs cross properly")
