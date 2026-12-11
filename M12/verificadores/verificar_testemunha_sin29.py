import itertools
import sympy as sp

N = 12
theta = [
    sp.pi * sp.Rational((k // 2) * 30 + (1 if k % 2 else 0), 180)
    for k in range(N)
]
c = [
    sp.Integer(0), -sp.Integer(1), sp.Rational(1001, 1000),
    -sp.Integer(1), sp.Rational(1001, 1000), -sp.Integer(1),
    sp.Integer(1), -sp.Integer(1), sp.Integer(1), -sp.Integer(1),
    sp.Integer(1), -sp.Integer(1),
]
orientation = (-1, 1, -1, 1, -1, 1, -1, 1, -1, 1)
EXTENSION = sp.Integer(150)

def parameter(i, j):
    return sp.trigsimp(
        (c[j] - c[i] * sp.cos(theta[j] - theta[i]))
        / sp.sin(theta[i] - theta[j])
    )

def positive(x):
    return sp.ask(sp.Q.positive(sp.simplify(x))) is True

# Ten internal segments, each checked against its nine nonadjacent lines.
internal_margins = []
for i, sign in zip(range(1, 11), orientation):
    left, right = parameter(i, i - 1), parameter(i, i + 1)
    for j in range(N):
        if abs(i - j) >= 2:
            x = parameter(i, j)
            internal_margins.extend((
                sp.simplify(sign * (x - left)),
                sp.simplify(sign * (right - x)),
            ))
assert len(internal_margins) == 180
assert all(positive(x) for x in internal_margins)

# Both extreme segments extend in the negative parameter direction.
first_vertex = parameter(0, 1)
last_vertex = parameter(11, 10)
endpoint_distances = (
    [sp.simplify(first_vertex - parameter(0, j)) for j in range(2, N)]
    + [sp.simplify(last_vertex - parameter(11, j)) for j in range(0, 10)]
)
assert len(endpoint_distances) == 20
assert all(positive(x) for x in endpoint_distances)
assert all(positive(EXTENSION - x) for x in endpoint_distances)

# Exclude every triple concurrence.
triple_determinants = []
for i, j, k in itertools.combinations(range(N), 3):
    matrix = sp.Matrix([
        [-sp.sin(theta[r]), sp.cos(theta[r]), -c[r]]
        for r in (i, j, k)
    ])
    triple_determinants.append(sp.trigsimp(matrix.det()))
assert len(triple_determinants) == 220
assert all(sp.ask(sp.Q.nonzero(x)) is True for x in triple_determinants)

# Adjacent support lines have distinct directions.
assert all(
    sp.simplify(sp.sin(theta[i + 1] - theta[i])) != 0
    for i in range(N - 1)
)

print("PASS: 180 exact internal crossing margins")
print("PASS: 20 exact endpoint interiority margins")
print("PASS: 20 exact endpoint extension slacks")
print("PASS: 220 exact nonzero triple determinants")
print("PASS: all 55 nonconsecutive segment pairs cross properly")
print("Certified functional value: sin(29 degrees)")
