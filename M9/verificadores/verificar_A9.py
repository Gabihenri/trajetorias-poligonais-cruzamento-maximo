import itertools
import sympy as sp

# Exact M=9 witness. Angles are multiples of pi/10.
angles = [sp.pi * k / 10 for k in range(9)]
normals = [sp.Matrix([-sp.sin(t), sp.cos(t)]) for t in angles]
directions = [sp.Matrix([sp.cos(t), sp.sin(t)]) for t in angles]

# Endpoint vectors must lie on the first and ninth support lines.
first_extension = sp.Matrix([-1, 0])
last_extension = sp.Matrix([-sp.cos(sp.pi / 5), sp.sin(sp.pi / 5)])
assert sp.simplify(sp.det(sp.Matrix.hstack(directions[0], first_extension))) == 0
assert sp.simplify(directions[0].dot(first_extension)) < 0
assert sp.simplify(sp.det(sp.Matrix.hstack(directions[8], last_extension))) == 0
assert sp.simplify(directions[8].dot(last_extension)) > 0
offsets = [
    sp.Rational(819, 1000), -1, 1, -1, 1, -1, 1, -1,
    sp.Rational(819, 1000),
]

def parameter(i, j):
    """Parameter s of L_i intersect L_j in X_i(s)=c_i*n_i+s*d_i."""
    numerator = offsets[j] - offsets[i] * normals[j].dot(normals[i])
    denominator = normals[j].dot(directions[i])
    return sp.simplify(numerator / denominator)

def positive_exact(value):
    return sp.ask(sp.Q.positive(sp.simplify(value))) is True

# Every nonconsecutive crossing lies strictly inside each internal segment.
internal_margins = []
for i in range(1, 8):  # S_2,...,S_8 (zero-based line index)
    sign = (-1) ** i
    left = parameter(i, i - 1)
    right = parameter(i, i + 1)
    internal_margins.append(sp.simplify(sign * (right - left)))
    for j in range(9):
        if abs(i - j) >= 2:
            crossing = parameter(i, j)
            internal_margins.extend([
                sp.simplify(sign * (crossing - left)),
                sp.simplify(sign * (right - crossing)),
            ])

assert len(internal_margins) == 91
assert all(positive_exact(x) for x in internal_margins)

# S_1 and S_9 are extended by length 10 beyond their adjacent vertices.
extension = sp.Integer(10)
first_vertex_parameter = parameter(0, 1)
last_vertex_parameter = parameter(8, 7)
endpoint_margins = []
for j in range(2, 9):
    crossing = parameter(0, j)
    endpoint_margins.extend([
        sp.simplify(crossing - (first_vertex_parameter - extension)),
        sp.simplify(first_vertex_parameter - crossing),
    ])
for j in range(0, 7):
    crossing = parameter(8, j)
    endpoint_margins.extend([
        sp.simplify(crossing - last_vertex_parameter),
        sp.simplify(last_vertex_parameter + extension - crossing),
    ])

assert len(endpoint_margins) == 28
assert all(positive_exact(x) for x in endpoint_margins)

# No three support lines are concurrent.
triple_determinants = []
for i, j, k in itertools.combinations(range(9), 3):
    matrix = sp.Matrix([
        [-sp.sin(angles[r]), sp.cos(angles[r]), -offsets[r]]
        for r in (i, j, k)
    ])
    triple_determinants.append(sp.simplify(matrix.det()))

assert len(triple_determinants) == 84
assert all(sp.ask(sp.Q.nonzero(x)) is True for x in triple_determinants)

print("PASS: 91 internal margins > 0")
print("PASS: 28 endpoint margins > 0")
print("PASS: 84 triple determinants != 0")
print("PASS: all 28 nonconsecutive segment pairs cross properly")
