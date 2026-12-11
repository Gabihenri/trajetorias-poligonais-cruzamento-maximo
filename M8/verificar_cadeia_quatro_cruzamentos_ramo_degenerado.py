import sympy as sp

e = sp.symbols("e")
Pstar = [(-1,0),(1,0),(0,0),(2,2),(0,0),(0,0),(0,0),(1,-1),(-1,1)]
x1,b,x3,a,x7,x8 = sp.symbols("x1 b x3 a x7 x8")
U = [
    sp.Matrix([0,0]), sp.Matrix([x1,0]), sp.Matrix([b,0]),
    sp.Matrix([x3,x3-a]), sp.Matrix([a,0]), sp.Matrix([a,0]),
    sp.Matrix([a,0]), sp.Matrix([x7,a-x7]), sp.Matrix([x8,a-x8])
]
v = sp.symbols(" ".join(f"v{i}{c}" for i in range(9) for c in "xy"))
V = [sp.Matrix(v[2*i:2*i+2]) for i in range(9)]
P = [sp.Matrix(Pstar[i]) + e*U[i] + e**2*V[i] for i in range(9)]

def orient(A,B,C):
    return sp.det(sp.Matrix.hstack(B-A,C-A))

def leading(poly):
    p = sp.Poly(sp.expand(poly),e)
    for k in range(5):
        c = sp.factor(p.coeff_monomial(e**k))
        if c != 0:
            return k,c
    return None,sp.Integer(0)

m = (v[1] + v[3])/2
expected = {
    4: [(0,4),(2,2*(v[9]-m))],
    5: [(2,2*(v[9]-m)),(2,2*(v[11]-m))],
    6: [(2,2*(v[11]-m)),(2,2*(v[13]-m))],
    7: [(2,2*(v[13]-m)),(0,-2)]
}
for j in (4,5,6,7):
    ds = [orient(P[0],P[1],P[j-1]), orient(P[0],P[1],P[j])]
    got = [leading(d) for d in ds]
    want = expected[j]
    assert all(got[k][0] == want[k][0] and
               sp.simplify(got[k][1]-want[k][1]) == 0
               for k in range(2)), (j,got,want)
    print(f"pair (1,{j}):", got)
print("PASS: all eight leading determinant coefficients match.")
