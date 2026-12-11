# Reprodutor simbólico da família interpolante M6
# Requer Python 3 e SymPy. Todas as entradas são racionais exatas.
import itertools
import sympy as sp

e = sp.symbols("e")
raw = [
    ("0","0"),
    ("-3.573300780639","-6.833823248873"),
    ("-1.524245486478","-2.915069000709"),
    ("1.777631895484","-8.118873954378"),
    ("-1.524246387803","-2.915069572611"),
    ("4.627182022399","-2.657719482800"),
    ("-7.841832470785","-3.179373169416"),
]
P = [sp.Matrix([sp.Rational(x), sp.Rational(y)]) for x,y in raw]
S = [P[i+1]-P[i] for i in range(6)]
Lvec = [S[0], -sp.Rational(1,2)*S[0], S[2], -S[2], S[4], -2*S[4]]
Q = [P[0]]
for v in Lvec:
    Q.append(Q[-1]+v)
X = [sp.cancel(Q[i] + e*(P[i]-Q[i])) for i in range(7)]

def orient(A,B,C):
    return sp.factor(sp.det(sp.Matrix.hstack(B-A,C-A)))

def remove_e_power(poly):
    p = sp.Poly(poly,e)
    k = min(m[0] for m,c in p.terms())
    return k, sp.factor(poly/e**k)

def roots_in_open_unit_interval(poly):
    k, reduced = remove_e_power(poly)
    if sp.degree(reduced,e) <= 0:
        return 0
    # SymPy counts roots with multiplicity in the closed interval.
    # The reduced polynomial is nonzero at e=0; remove any e=1 factor
    # separately before counting roots strictly inside (0,1).
    r = sp.Poly(reduced,e)
    at_one = 0
    while r.eval(1) == 0:
        r = sp.div(r, sp.Poly(e-1,e))[0]
        at_one += 1
    return sp.polys.polytools.count_roots(r, 0, 1)

# Verificações adicionais da admissibilidade completa:
# segmentos não degenerados e pares consecutivos não colineares.
V = [sp.simplify(X[i+1]-X[i]) for i in range(6)]
for i, v in enumerate(V):
    norm2 = sp.factor(v.dot(v))
    assert norm2.subs(e,0) > 0 and norm2.subs(e,1) > 0
    assert roots_in_open_unit_interval(norm2) == 0
    assert norm2.subs(e,sp.Rational(1,2)) > 0
print("6 segmentos não degenerados em todo 0<=e<=1")

for i in range(5):
    consecutive_det = sp.factor(sp.det(sp.Matrix.hstack(V[i],V[i+1])))
    assert consecutive_det != 0
    assert consecutive_det.subs(e,1) != 0
    assert roots_in_open_unit_interval(consecutive_det) == 0
    assert consecutive_det.subs(e,sp.Rational(1,2)) != 0
print("5 pares consecutivos não colineares em 0<e<=1")

pairs = [(i,j) for i in range(6) for j in range(i+1,6) if j>=i+2]
for i,j in pairs:
    A,B,C,D = X[i],X[i+1],X[j],X[j+1]
    ds = [orient(A,B,C),orient(A,B,D),orient(C,D,A),orient(C,D,B)]
    signs = [sp.sign(d.subs(e,sp.Rational(1,2))) for d in ds]
    assert signs[0]*signs[1] < 0 and signs[2]*signs[3] < 0
    assert all(roots_in_open_unit_interval(d)==0 for d in ds)
    assert all(d.subs(e,1) != 0 for d in ds)
    print("cross",i+1,j+1,signs)

def line(i):
    A,B=X[i],X[i+1]
    return [sp.factor(A[1]-B[1]),
            sp.factor(B[0]-A[0]),
            sp.factor(A[0]*B[1]-B[0]*A[1])]

for tri in itertools.combinations(range(6),3):
    T = sp.factor(sp.Matrix([line(i) for i in tri]).det())
    assert T != 0
    assert roots_in_open_unit_interval(T)==0
    assert T.subs(e,1) != 0
print("20 triple-concurrency determinants: no roots in (0,1]")
