#!/usr/bin/env python3
"""Verifica exatamente as 14 testemunhas racionais da triagem M=7.

Não prova que as outras ordens de inclinação sejam impossíveis.
Usa Fraction para conferir:
- t_1 < t_3 e a ordem de cada permutação;
- 40 desigualdades estritas (20 posições de cruzamento x 2 lados);
- 35 determinantes E_ijk não nulos.
"""
from fractions import Fraction as F
from itertools import combinations

PERMUTATIONS = [
    (1,2,3,4,5,6,7), (1,6,5,4,3,2,7),
    (1,7,2,3,4,5,6), (1,7,6,5,4,3,2),
    (2,1,7,6,5,4,3), (2,7,1,6,5,4,3),
    (4,5,6,1,7,2,3), (4,5,6,7,1,2,3),
    (5,6,1,7,2,3,4), (5,6,7,1,2,3,4),
    (6,1,7,2,3,4,5), (6,7,1,2,3,4,5),
    (7,1,2,3,4,5,6), (7,1,6,5,4,3,2),
]

Z_VALUES = [
    ("1/10000","1/2500","25009/10000","1251/625","1801/400","10009/2500","60049/10000"),
    ("1/10000","1/2500","-189991/10000","-1249/625","-3999/400","-9991/2500","60049/10000"),
    ("1/10000","1/2500","80009/10000","1251/625","7603/1200","10009/2500","-59951/10000"),
    ("1/10000","1/2500","-114991/10000","-1249/625","-2999/400","-9991/2500","-59951/10000"),
    ("1/10000","1/2500","300009/10000","3126/625","6401/400","7509/2500","30049/10000"),
    ("1/10000","1/2500","480009/10000","3126/625","11201/400","7509/2500","30049/10000"),
    ("1/10000","1/2500","130009/10000","-3124/625","-18799/400","-7491/2500","-29951/10000"),
    ("1/10000","1/2500","130009/10000","-3124/625","-18799/400","-7491/2500","-29951/10000"),
    ("1/10000","1/2500","52509/10000","1251/625","-6399/400","-7491/2500","-29951/10000"),
    ("1/10000","1/2500","52509/10000","1251/625","-6399/400","-7491/2500","-29951/10000"),
    ("1/10000","1/2500","250009/10000","1251/625","18001/400","-7491/2500","-29951/10000"),
    ("1/10000","1/2500","130009/10000","1251/625","10801/400","-7491/2500","-29951/10000"),
    ("1/10000","1/2500","62509/10000","1251/625","2301/400","10009/2500","-79951/10000"),
    ("1/10000","1/2500","-189991/10000","-1249/625","-3999/400","-9991/2500","-79951/10000"),
]

# Para i=2,...,6: 0 => low=i-1, high=i+1; 1 => invertidos.
ORIENTATIONS = [
    (0,1,0,1,0), (0,1,0,1,0), (0,1,0,1,0), (0,1,0,1,0),
    (0,0,1,0,1), (0,0,1,0,1),
    (0,1,1,0,1), (0,1,1,0,1),
    (0,1,0,0,1), (0,1,0,0,1),
    (0,1,0,1,1), (0,1,0,1,1),
    (0,1,0,1,0), (0,1,0,1,0),
]


def x_intersection(i, j, t, z):
    """Abscissa de L_i inter L_j para L_i: y=t_i*x-z_i."""
    return (z[i] - z[j]) / (t[i] - t[j])


def determinant(i, j, k, t, z):
    return ((t[k] - t[i]) * (z[j] - z[i])
            - (t[j] - t[i]) * (z[k] - z[i]))


def verify_one(index, permutation, z_strings, orientation):
    rank = {label: position for position, label in enumerate(permutation)}
    t = [None] + [F(rank[i]) for i in range(1, 8)]
    z = [None] + [F(value) for value in z_strings]

    assert sorted(permutation) == list(range(1, 8))
    assert t[1] < t[3], f"caso {index}: normalização t1<t3 falhou"

    inequalities = 0
    for i, bit in zip(range(2, 7), orientation):
        low, high = ((i-1, i+1) if bit == 0 else (i+1, i-1))
        for j in range(1, 8):
            if j in (i-1, i, i+1):
                continue
            xij = x_intersection(i, j, t, z)
            xlow = x_intersection(i, low, t, z)
            xhigh = x_intersection(i, high, t, z)
            assert xij - xlow > 0, (
                f"caso {index}: cruzamento abaixo do limite inferior, i={i}, j={j}")
            assert xhigh - xij > 0, (
                f"caso {index}: cruzamento acima do limite superior, i={i}, j={j}")
            inequalities += 2

    determinants = [
        determinant(i, j, k, t, z)
        for i, j, k in combinations(range(1, 8), 3)
    ]
    assert len(determinants) == 35
    assert all(value != 0 for value in determinants), (
        f"caso {index}: determinante nulo encontrado")
    return inequalities, len(determinants)


def main():
    assert len(PERMUTATIONS) == len(Z_VALUES) == len(ORIENTATIONS) == 14
    total_inequalities = total_determinants = 0
    for index, (perm, zvals, orient) in enumerate(
            zip(PERMUTATIONS, Z_VALUES, ORIENTATIONS), start=1):
        ni, nd = verify_one(index, perm, zvals, orient)
        total_inequalities += ni
        total_determinants += nd
        print(f"Testemunha {index:02d}: {ni} desigualdades e {nd} determinantes OK")
    print(f"TOTAL: {total_inequalities} desigualdades estritas verificadas; "
          f"{total_determinants} determinantes não nulos.")
    print("Escopo: valida as 14 testemunhas; não certifica impossibilidade das demais ordens.")


if __name__ == "__main__":
    main()
