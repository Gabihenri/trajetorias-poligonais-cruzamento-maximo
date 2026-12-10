#!/usr/bin/env python3
"""Verifica a identidade determinantal da interioridade em M=7 com SymPy."""
import sympy as sp
from itertools import combinations

t = sp.symbols("t1:8", real=True)
z = sp.symbols("z1:8", real=True)

def E(i, j, k):
    # Índices humanos 1..7.
    ti, tj, tk = t[i-1], t[j-1], t[k-1]
    zi, zj, zk = z[i-1], z[j-1], z[k-1]
    return (tk-ti)*(zj-zi) - (tj-ti)*(zk-zi)

def x(i, j):
    return (z[i-1]-z[j-1])/(t[i-1]-t[j-1])

def main():
    checked = 0
    for i in range(2, 7):
        for j in range(1, 8):
            if j in (i-1, i, i+1):
                continue
            # x_ij - x_i,k = E_i,k,j / ((t_i-t_k)(t_i-t_j))
            for k in (i-1, i+1):
                lhs = x(i,j)-x(i,k)
                rhs = E(i,k,j)/((t[i-1]-t[k-1])*(t[i-1]-t[j-1]))
                assert sp.cancel(lhs-rhs) == 0
                checked += 1

            # Produto das diferenças: denominador inclui (t_i-t_j)^2.
            lhs_product = (x(i,j)-x(i,i-1))*(x(i,j)-x(i,i+1))
            rhs_product = (
                E(i,i-1,j)*E(i,i+1,j)
                / ((t[i-1]-t[j-1])**2
                   *(t[i-1]-t[i-2])*(t[i-1]-t[i]))
            )
            assert sp.cancel(lhs_product-rhs_product) == 0

    assert checked == 40
    print("OK: 40 identidades de diferença verificadas (20 cruzamentos x 2 extremos).")
    print("OK: 20 identidades de produto/interioridade verificadas.")
    print("Critério exato: interioridade iff produto das diferenças < 0.")
    print("Sem hipótese de ordem; requer apenas inclinações distintas.")

if __name__ == "__main__":
    main()
