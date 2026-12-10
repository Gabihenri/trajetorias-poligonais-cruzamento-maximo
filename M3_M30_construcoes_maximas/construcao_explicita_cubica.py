#!/usr/bin/env python3
"""Construcao explicita inteira para o maximo combinatorio.

Para k=0,...,M:
    C_k = (k, k^2 + k^3/(10 M^3)).
A trajetoria visita os C_k na ordem dos indices pares, seguida dos impares.
Multiplicando por 10 M^3, todas as coordenadas tornam-se inteiras:
    X_k = 10 M^3 k
    Y_k = 10 M^3 k^2 + k^3.

O verificador usa Fraction e confirma cruzamentos proprios distintos.
O resultado computacional foi auditado para M=3,...,150; a prova geral
de nao concorrencia tripla para todo M ainda esta em aberto.
"""
from __future__ import annotations
from fractions import Fraction
import argparse
import json


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def intersection(a, b, c, d):
    r = (b[0] - a[0], b[1] - a[1])
    s = (d[0] - c[0], d[1] - c[1])
    q = (c[0] - a[0], c[1] - a[1])
    den = cross(r, s)
    if den == 0:
        return None
    t = Fraction(cross(q, s), den)
    u = Fraction(cross(q, r), den)
    if not (0 < t < 1 and 0 < u < 1):
        return None
    return (Fraction(a[0]) + t * r[0], Fraction(a[1]) + t * r[1])


def ranks(M):
    E = M // 2 + 1
    return [i // 2 if i % 2 == 0 else E + i // 2
            for i in range(M + 1)]


def construct(M):
    if M < 3:
        raise ValueError("M deve ser >= 3")
    scale = 10 * M**3
    C = [(scale * k, scale * k*k + k**3) for k in range(M + 1)]
    P = [C[j] for j in ranks(M)]
    return P


def verify(M):
    P = construct(M)
    points = []
    for i in range(M):
        for j in range(i + 2, M):
            q = intersection(P[i], P[i+1], P[j], P[j+1])
            if q is None:
                return False, "par sem cruzamento proprio"
            points.append(q)
    expected = (M - 1) * (M - 2) // 2
    if len(points) != expected:
        return False, "contagem incorreta"
    if len(set(points)) != expected:
        return False, "pontos de cruzamento repetidos"
    return True, {"M": M, "crossings": expected,
                  "distinct_crossings": len(set(points)),
                  "scale": 10 * M**3}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("M", type=int)
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    if args.verify:
        ok, result = verify(args.M)
        if not ok:
            raise SystemExit(result)
        print(json.dumps(result, indent=2))
    else:
        print(json.dumps({"M": args.M, "vertices": construct(args.M)},
                         indent=2))


if __name__ == "__main__":
    main()
