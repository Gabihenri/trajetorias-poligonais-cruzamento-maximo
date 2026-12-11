#!/usr/bin/env python3
"""Audita simbolicamente a identidade ponto-reta e a contagem 40 em M=7.

Este script não decide viabilidade semialgébrica. Ele verifica:
- x_ij - x_ik = E_ijk / ((t_i-t_j)(t_i-t_k));
- cada orientação dos cinco segmentos internos produz 40 diferenças;
- os sinais dos denominadores são constantes em cada ordem estrita.
"""
from itertools import permutations, product
import sympy as sp

T = sp.symbols("t1:8", real=True)
Z = sp.symbols("z1:8", real=True)


def E(i, j, k):
    ti, tj, tk = T[i-1], T[j-1], T[k-1]
    zi, zj, zk = Z[i-1], Z[j-1], Z[k-1]
    return sp.expand((tk-ti)*(zj-zi) - (tj-ti)*(zk-zi))


def x(i, j):
    return (Z[i-1]-Z[j-1])/(T[i-1]-T[j-1])


def verify_identity():
    for i in range(1, 8):
        for j in range(1, 8):
            for k in range(1, 8):
                if len({i,j,k}) < 3:
                    continue
                lhs = sp.factor(x(i,j)-x(i,k))
                rhs = E(i,j,k)/((T[i-1]-T[j-1])*(T[i-1]-T[k-1]))
                assert sp.cancel(lhs-rhs) == 0, (i,j,k)


def internal_constraints(order, bits):
    rank = {label: pos for pos, label in enumerate(order)}
    out = []
    for i, bit in zip(range(2,7), bits):
        low, high = ((i-1,i+1) if bit == 0 else (i+1,i-1))
        for j in range(1,8):
            if j in (i-1,i,i+1):
                continue
            # x_ij - x_i,low > 0 and x_i,high - x_ij > 0
            out.append((i,j,low, 1))
            out.append((i,j,high,-1))
    assert len(out) == 40
    # Each denominator product has a fixed nonzero sign in this order cell.
    for i,j,k,_ in out:
        assert rank[i] != rank[j] and rank[i] != rank[k]
    return out


def verify_all_order_orientations():
    n_orders = n_systems = n_ineq = 0
    for order in permutations(range(1,8)):
        if order.index(1) > order.index(3):
            continue
        n_orders += 1
        for bits in product((0,1), repeat=5):
            rows = internal_constraints(order,bits)
            n_systems += 1
            n_ineq += len(rows)
    assert n_orders == 2520
    assert n_systems == 80640
    assert n_ineq == 3225600
    return n_orders,n_systems,n_ineq


if __name__ == "__main__":
    verify_identity()
    result = verify_all_order_orientations()
    print("OK: identidade racional verificada para todas as triplas distintas.")
    print(f"OK: {result[0]} ordens, {result[1]} sistemas, {result[2]} desigualdades.")
    print("NOTA: teste estrutural; nenhuma viabilidade semialgébrica foi decidida.")
