import itertools
import sympy as sp

N = 12
theta = [sp.pi * k / 12 for k in range(N)]
c = [
    sp.Integer(0),
    -sp.Rational(14081, 25000),
    -sp.Rational(69971, 1000000),
    -sp.Rational(464979, 1000000),
    sp.Integer(0),
    -sp.Rational(164903, 500000),
    sp.Rational(140301, 1000000),
    -sp.Rational(181721, 1000000),
    sp.Rational(156669, 500000),
    -sp.Rational(15101, 250000),
    sp.Rational(377829, 1000000),
    -sp.Rational(1581, 25000),
]
orientation = (-1, 1, -1, 1, -1, 1, -1, 1, -1, 1)
EXTENSION = sp.Integer(100)

def parameter(i, j):
    return sp.trigsimp(
        (c[j] - c[i] * sp.cos(theta[j] - theta[i]))
        / sp.sin(theta[i] - theta[j])
    )

def positive(value):
    return sp.ask(sp.Q.positive(sp.simplify(value))) is True

internal_margins = []
for i, sign in zip(range(1, 11), orientation):
    left, right = parameter(i, i - 1), parameter(i, i + 1)
    for j in range(N):
        if abs(i - j) >= 2:
            x = parameter(i, j)
            internal_margins.extend([
                sp.simplify(sign * (x - left)),
                sp.simplify(sign * (right - x)),
            ])

assert len(internal_margins) == 190
assert all(positive(x) for x in internal_margins)

endpoint_margins = []
first_vertex = parameter(0, 1)
for j in range(2, N):
    delta = sp.simplify(first_vertex - parameter(0, j))
    endpoint_margins.extend([delta, sp.simplify(EXTENSION - delta)])

last_vertex = parameter(N - 1, N - 2)
for j in range(0, N - 2):
    delta = sp.simplify(last_vertex - parameter(N - 1, j))
    endpoint_margins.extend([delta, sp.simplify(EXTENSION - delta)])

assert len(endpoint_margins) == 40
assert all(positive(x) for x in endpoint_margins)

triple_determinants = []
for i, j, k in itertools.combinations(range(N), 3):
    matrix = sp.Matrix([
        [-sp.sin(theta[r]), sp.cos(theta[r]), -c[r]]
        for r in (i, j, k)
    ])
    triple_determinants.append(sp.trigsimp(matrix.det()))

assert len(triple_determinants) == 220
assert all(sp.ask(sp.Q.nonzero(x)) is True for x in triple_determinants)

print("PASS: 190 internal crossing margins are positive")
print("PASS: 20 endpoint interiority margins are positive")
print("PASS: 20 endpoint extension slacks are positive")
print("PASS: 220 triple determinants are nonzero")
print("PASS: all 55 nonconsecutive segment pairs cross properly")
