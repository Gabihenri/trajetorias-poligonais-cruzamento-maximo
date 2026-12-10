#!/usr/bin/env python3
"""Verificação exata de construções com todos os pares não consecutivos cruzando.
Os dados foram recuperados de relatorio_otimizacao_M7_M8.json.
Este teste NÃO verifica o funcional angular a(P).
"""
from fractions import Fraction

DATA = {
    7: [(308,-685),(-253,814),(58,-598),(158,698),(-921,843),(244,213),(-469,880),(540,-146)],
    8: [(420,-1000),(578,247),(-286,-946),(863,386),(-432,-969),(939,309),(-288,-655),(992,-75),(44,428)],
}

def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]

def proper_intersection(a, b, c, d):
    r=(b[0]-a[0], b[1]-a[1])
    s=(d[0]-c[0], d[1]-c[1])
    q=(c[0]-a[0], c[1]-a[1])
    den=cross(r,s)
    if den == 0:
        return None
    t=Fraction(cross(q,s),den)
    u=Fraction(cross(q,r),den)
    if not (0 < t < 1 and 0 < u < 1):
        return None
    point=(Fraction(a[0])+t*r[0], Fraction(a[1])+t*r[1])
    return point

def verify(m, P):
    expected=(m-1)*(m-2)//2
    found=[]
    missing=[]
    for i in range(m):
        for j in range(i+2,m):
            point=proper_intersection(P[i],P[i+1],P[j],P[j+1])
            if point is None:
                missing.append((i+1,j+1))
            else:
                found.append(((i+1,j+1),point))
    points=[point for _,point in found]
    assert not missing, f"M={m}: pares sem cruzamento próprio: {missing}"
    assert len(found)==expected, (m,len(found),expected)
    assert len(set(points))==len(points), f"M={m}: cruzamentos coincidentes"
    return expected

if __name__ == "__main__":
    for m,P in DATA.items():
        n=verify(m,P)
        print(f"M={m}: {n} pares não consecutivos cruzam propriamente; "
              f"{n} pontos distintos; verificação racional exata APROVADA.")
