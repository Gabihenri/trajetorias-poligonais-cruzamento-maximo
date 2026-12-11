import itertools
import sympy as sp

e = sp.symbols("e", positive=True)
N = 12
theta = [
    sp.Integer(k // 2) * sp.pi / 6 + (e if k % 2 else 0)
    for k in range(N)
]
c = [
    sp.Integer(0), -sp.Rational(1249949,125000),
    sp.Rational(5000399,500000), -sp.Rational(9999313,1000000),
    sp.Rational(500001,50000), -sp.Rational(9999207,1000000),
    sp.Rational(5000429,500000), -sp.Rational(9999153,1000000),
    sp.Rational(1999849,200000), -sp.Rational(2500021,250000),
    sp.Rational(10000193,1000000), sp.Rational(17089,1000000),
]

def parameter(i, j):
    return sp.trigsimp(
        (c[j] - c[i] * sp.cos(theta[j] - theta[i]))
        / sp.sin(theta[i] - theta[j])
    )

def leading_coefficient(expr):
    term = sp.simplify(expr.as_leading_term(e))
    power = term.as_powers_dict().get(e, sp.Integer(0))
    coefficient = sp.simplify(term / e**power)
    return power, coefficient

def positive_lead(expr):
    _, coeff = leading_coefficient(expr)
    return sp.ask(sp.Q.positive(coeff)) is True

def nonzero_lead(expr):
    _, coeff = leading_coefficient(expr)
    return sp.ask(sp.Q.nonzero(coeff)) is True

orientation = (-1, 1) * 5
internal = []
for i, sign in zip(range(1, 11), orientation):
    left, right = parameter(i, i-1), parameter(i, i+1)
    for j in range(N):
        if abs(i-j) >= 2:
            x = parameter(i,j)
            internal.extend([
                sp.simplify(sign*(x-left)),
                sp.simplify(sign*(right-x)),
            ])
assert len(internal) == 180
assert all(positive_lead(x) for x in internal)

first_vertex, last_vertex = parameter(0,1), parameter(11,10)
end_distances = (
    [sp.simplify(first_vertex-parameter(0,j)) for j in range(2,N)]
    + [sp.simplify(last_vertex-parameter(11,j)) for j in range(0,10)]
)
assert len(end_distances) == 20
for distance in end_distances:
    assert positive_lead(distance)
    power, coeff = leading_coefficient(distance)
    assert power == -1
    assert sp.ask(sp.Q.positive(11-coeff)) is True

determinants = []
for i,j,k in itertools.combinations(range(N),3):
    M = sp.Matrix([
        [-sp.sin(theta[r]), sp.cos(theta[r]), -c[r]]
        for r in (i,j,k)
    ])
    determinants.append(sp.trigsimp(M.det()))
assert len(determinants) == 220
assert all(nonzero_lead(x) for x in determinants)

print("PASS: 180 internal margins have positive leading coefficients")
print("PASS: 20 endpoint crossing distances have positive leading coefficients")
print("PASS: endpoint distance leading coefficients are below 11")
print("PASS: 220 triple determinants have nonzero leading coefficients")
print("A common positive epsilon threshold exists by finiteness and continuity")
