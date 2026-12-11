import itertools
import sympy as sp

N = 12
angles_degrees = [
    sp.Integer(0), sp.Rational(1, 10),
    sp.Integer(30), sp.Rational(301, 10),
    sp.Integer(60), sp.Rational(601, 10),
    sp.Integer(90), sp.Rational(901, 10),
    sp.Integer(120), sp.Rational(1201, 10),
    sp.Integer(150), sp.Rational(1501, 10),
]
theta = [sp.pi * a / 180 for a in angles_degrees]
c = [
    sp.Integer(0), -sp.Rational(1249949,125000),
    sp.Rational(5000399,500000), -sp.Rational(9999313,1000000),
    sp.Rational(500001,50000), -sp.Rational(9999207,1000000),
    sp.Rational(5000429,500000), -sp.Rational(9999153,1000000),
    sp.Rational(1999849,200000), -sp.Rational(2500021,250000),
    sp.Rational(10000193,1000000), sp.Rational(17089,1000000),
]
EXTENSION = sp.Integer(10000)

def parameter(i, j):
    return sp.trigsimp(
        (c[j] - c[i] * sp.cos(theta[j] - theta[i]))
        / sp.sin(theta[i] - theta[j])
    )

def positive(x):
    return sp.ask(sp.Q.positive(sp.simplify(x))) is True

# Internal segments S_2,...,S_11.
orientation = (-1, 1) * 5
margins = []
for i, sign in zip(range(1, 11), orientation):
    left, right = parameter(i, i-1), parameter(i, i+1)
    for j in range(N):
        if abs(i-j) >= 2:
            x = parameter(i,j)
            margins += [sp.simplify(sign*(x-left)),
                        sp.simplify(sign*(right-x))]
assert len(margins) == 180
assert all(positive(x) for x in margins)

# End segments extend toward decreasing line parameter.
first_vertex = parameter(0,1)
last_vertex = parameter(11,10)
end_distances = (
    [sp.simplify(first_vertex-parameter(0,j)) for j in range(2,N)]
    + [sp.simplify(last_vertex-parameter(11,j)) for j in range(0,10)]
)
assert len(end_distances) == 20
assert all(positive(x) for x in end_distances)
assert all(positive(EXTENSION-x) for x in end_distances)

# Exclude all triple concurrence.
determinants = []
for i,j,k in itertools.combinations(range(N),3):
    M = sp.Matrix([[-sp.sin(theta[r]), sp.cos(theta[r]), -c[r]]
                   for r in (i,j,k)])
    determinants.append(sp.trigsimp(M.det()))
assert len(determinants) == 220
assert all(sp.ask(sp.Q.nonzero(x)) is True for x in determinants)

print("PASS: 180 internal margins")
print("PASS: 20 endpoint crossing distances")
print("PASS: 20 endpoint extension slacks")
print("PASS: 220 nonzero triple determinants")
print("PASS: 55 proper nonconsecutive crossings")
print("Functional: sin(29.9 degrees)")
