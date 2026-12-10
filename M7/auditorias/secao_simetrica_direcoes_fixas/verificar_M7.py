import json, itertools, sympy as sp
from pathlib import Path

DATA = json.loads(Path("certificados_M7.json").read_text(encoding="utf-8"))
x = sp.symbols('c2 c4 c5 c6 c7')
t = list(range(7))
z = [0,x[0],0,x[1],x[2],x[3],x[4]]
def E(i,j,k):
    i-=1; j-=1; k-=1
    return sp.expand((t[k]-t[i])*(z[j]-z[i])-(t[j]-t[i])*(z[k]-z[i]))
triples=list(itertools.combinations(range(1,8),3))
forms={q:E(*q) for q in triples}
chains=[
[(1,2,3,1),(1,3,4,-1),(1,4,5,1),(1,5,6,-1),(1,6,7,1)],
[(1,2,4,1),(2,3,4,-1),(2,4,5,1),(2,5,6,-1),(2,6,7,1)],
[(1,2,5,1),(2,3,5,-1),(3,4,5,1),(3,5,6,-1),(3,6,7,1)],
[(1,2,6,1),(2,3,6,-1),(3,4,6,1),(4,5,6,-1),(4,6,7,1)],
[(1,2,7,1),(2,3,7,-1),(3,4,7,1),(4,5,7,-1),(5,6,7,1)]]
cq=[(i,j,k) for ch in chains for i,j,k,s in ch]
cs=[s for ch in chains for i,j,k,s in ch]
outside=[q for q in triples if q not in cq]
def row(e): return [sp.expand(e).coeff(v) for v in x]
C=sp.Matrix([row(s*forms[q]) for q,s in zip(cq,cs)])
O=sp.Matrix([row(forms[q]) for q in outside])
assert [list(q) for q in outside] == DATA["outside_chain_triples"]
seen=set()
for w in DATA["witnesses"]:
    sig=w["signature"]; assert sig not in seen; seen.add(sig)
    bits=[1 if c=="+" else -1 for c in sig]
    A=sp.Matrix.vstack(C,sp.Matrix([bits[i]*O.row(i) for i in range(10)]))
    xv=sp.Matrix([sp.Rational(v) for v in w["x"]])
    vals=A*xv
    assert all(v>0 for v in vals), (sig, min(vals))
assert len(DATA["witnesses"])==63
for cert in DATA["gordan_certificates"]:
    sig=cert["signature"]; assert sig not in seen; seen.add(sig)
    bits=[1 if c=="+" else -1 for c in sig]
    A=sp.Matrix.vstack(C,sp.Matrix([bits[i]*O.row(i) for i in range(10)]))
    y=sp.zeros(35,1)
    for i,v in zip(cert["support_rows"],cert["positive_integer_weights"]):
        assert v>0
        y[i]=v
    assert any(v>0 for v in y)
    assert A.T*y==sp.zeros(5,1), sig
assert len(DATA["gordan_certificates"])==961
assert len(seen)==1024
print("AUDITORIA EXATA APROVADA")
print("63 testemunhas racionais verificadas")
print("961 certificados de Gordan verificados")
print("1024 assinaturas classificadas sem lacunas")
