#!/usr/bin/env python3
"""Gera os 1024 sistemas semialgébricos associados às assinaturas externas M=7.

Não resolve a viabilidade em (p,q,r,s,v,h,a,b): enumera a forma exata
das condições, incluindo constantes e comparações cruzadas de limites de c.
"""
from itertools import product
import sympy as sp
from intersecao_intervalos_c import EXTERNAL, collect_bounds

def all_signatures():
    for values in product((-1, 1), repeat=len(EXTERNAL)):
        yield dict(zip(EXTERNAL, values))

def build_system(signs):
    lower, upper, constant = collect_bounds(signs)
    # A interseção de intervalos abertos é não vazia sse cada
    # limite inferior é estritamente menor que cada limite superior.
    comparisons = [
        (llabel, ulabel, sp.factor(uvalue-lvalue))
        for llabel, lvalue in lower
        for ulabel, uvalue in upper
    ]
    return {
        "signs": signs,
        "lower": lower,
        "upper": upper,
        "constant": constant,
        "comparisons": comparisons,
    }

def main():
    systems = [build_system(s) for s in all_signatures()]
    assert len(systems) == 2**10
    assert all(len(x["constant"]) == 20 for x in systems)
    # 16 termos constantes das cadeias + 4 determinantes externos
    # independentes de c. As desigualdades constantes precisam ser > 0.
    print(f"Sistemas de assinatura gerados: {len(systems)}")
    print("Cada sistema contém 20 condições independentes de c.")
    print("Cada sistema contém 6 limites externos de c e 9 limites das cadeias.")
    print("As comparações inferiores-superiores foram geradas simbolicamente.")
    print("Nenhuma assinatura foi declarada viável ou inviável.")
    for k, system in enumerate(systems, start=1):
        print(f"assinatura {k:04d}: sinais={len(system['signs'])}, "
              f"limites={len(system['lower'])+len(system['upper'])}, "
              f"comparações={len(system['comparisons'])}, "
              f"condições_constantes={len(system['constant'])}")

if __name__ == "__main__":
    main()
