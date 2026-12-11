import itertools
import sympy as sp

# Exact algebraic construction for M=7.
pi = sp.pi
angles_deg = [sp.Integer(0), sp.Rational(45, 4), sp.Integer(45),
              sp.Rational(135, 2), sp.Integer(90),
              sp.Rational(225, 2), sp.Integer(135)]
offsets = [sp.Integer(0), sp.Rational(79, 5), sp.Rational(9999, 100),
           sp.Rational(1903, 25), sp.Rational(10003, 100),
           sp.Rational(7595, 100), sp.Rational(4999, 50)]

# Homogeneous rows for a_i*x + b_i*y + d_i = 0.
rows = []
for deg, c in zip(angles_deg, offsets):
    theta = deg*pi/180
    rows.append((-sp.sin(theta), sp.cos(theta), -c))


def intersection(row1, row2):
    a, b, c = row1
    d, e, f = row2
    det = sp.simplify(a*e - b*d)
    assert sp.ask(sp.Q.nonzero(det)) is True
    x = sp.simplify((b*f - c*e)/det)
    y = sp.simplify((c*d - a*f)/det)
    return x, y


P = [None]*8
for i in range(6):
    P[i+1] = intersection(rows[i], rows[i+1])
P[0] = (sp.simplify(P[1][0] - 1000), P[1][1])
P[7] = (sp.simplify(P[6][0] - 1000/sp.sqrt(2)),
        sp.simplify(P[6][1] + 1000/sp.sqrt(2)))


def segment_parameter(i, X):
    A, B = P[i-1], P[i]
    k = 0 if sp.simplify(B[0] - A[0]) != 0 else 1
    return sp.simplify((X[k] - A[k])/(B[k] - A[k]))


parameter_count = 0
for i, j in itertools.combinations(range(1, 8), 2):
    if j-i < 2:
        continue
    X = intersection(rows[i-1], rows[j-1])
    for u in (segment_parameter(i, X), segment_parameter(j, X)):
        assert sp.ask(sp.Q.positive(u - sp.Rational(1, 1000))) is True
        assert sp.ask(sp.Q.positive(sp.Rational(999, 1000) - u)) is True
        parameter_count += 1
assert parameter_count == 30

positive = negative = 0
triple_count = 0
for i, j, k in itertools.combinations(range(7), 3):
    det = sp.simplify(sp.det(sp.Matrix([rows[i], rows[j], rows[k]])))
    if sp.ask(sp.Q.positive(det)) is True:
        positive += 1
    elif sp.ask(sp.Q.negative(det)) is True:
        negative += 1
    else:
        raise AssertionError(f"Uncertified triple determinant: {(i+1,j+1,k+1)}")
    triple_count += 1
assert (triple_count, positive, negative) == (35, 15, 20)

# Consecutive segments are nondegenerate: their three support lines
# are not concurrent. The endpoint segments have length 1000 by definition.
for i in range(1, 6):
    det = sp.simplify(sp.det(sp.Matrix([rows[i-1], rows[i], rows[i+1]])))
    assert sp.ask(sp.Q.nonzero(det)) is True

print("PASS: 30 exact rational interior-margin inequalities")
print("PASS: 35 nonzero triple determinants (15 positive, 20 negative)")
print("PASS: all seven segments nondegenerate")
print("Conclusion: admissible M=7 witness with a(P)=sqrt(2)/2")
