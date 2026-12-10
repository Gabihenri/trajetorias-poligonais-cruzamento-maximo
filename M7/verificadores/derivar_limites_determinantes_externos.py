#!/usr/bin/env python3
"""Deriva e verifica os dez determinantes fora das cinco cadeias de M=7."""
import sympy as sp

p,q,r,s,v,h,a,b,c = sp.symbols("p q r s v h a b c", real=True)
Q = {
    1: (0, 0), 2: (p, 1), 3: (1, 0), 4: (q, h),
    5: (r, a), 6: (s, b), 7: (v, c),
}

def E(i, j, k):
    ti, zi = Q[i]
    tj, zj = Q[j]
    tk, zk = Q[k]
    return sp.factor((tk-ti)*(zj-zi) - (tj-ti)*(zk-zi))

expected = {
    (1,3,5): -a,
    (1,3,6): -b,
    (1,3,7): -c,
    (1,4,6): s*h-q*b,
    (1,4,7): v*h-q*c,
    (1,5,7): a*v-c*r,
    (2,4,6): (s-p)*(h-1)-(q-p)*(b-1),
    (2,4,7): (v-p)*(h-1)-(q-p)*(c-1),
    (2,5,7): (v-p)*(a-1)-(r-p)*(c-1),
    (3,5,7): (v-1)*a-(r-1)*c,
}
assert len(expected) == 10

print("Determinantes externos e condições de sinal")
for triple, formula in expected.items():
    actual = E(*triple)
    assert sp.factor(actual-formula) == 0, (triple, actual, formula)
    coeff = sp.factor(sp.diff(actual, c))
    if coeff == 0:
        print(f"E{triple}: {sp.factor(actual)}  [independente de c]")
    else:
        root = sp.factor(-(actual-coeff*c)/coeff)
        assert sp.factor(actual-coeff*(c-root)) == 0
        print(f"E{triple}: {sp.factor(actual)}")
        print(f"  coef(c)={coeff}; raiz={root}")
        print("  sinal positivo => c < raiz; sinal negativo => c > raiz")

print("OK: as dez fórmulas coincidem com a definição determinantal.")
print("OK: quatro são independentes de c e seis dependem de c.")
print("Nota: a interpretação positiva/negativa usa coeficiente de c estritamente negativo,")
print("      consequência de 0<p<1<q<r<s<v.")
