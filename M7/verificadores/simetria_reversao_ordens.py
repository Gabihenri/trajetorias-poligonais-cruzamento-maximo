#!/usr/bin/env python3
"""Enumera órbitas das 2.520 ordens de inclinação sob reversão da trajetória.

A reversão troca o rótulo do segmento i por 8-i. Como a orientação horizontal
pode ser invertida simultaneamente (t -> -t), escolhe-se o representante que
satisfaz pos(1)<pos(3). O mapa resultante é uma involução.
"""
from itertools import permutations


def canonical(order):
    if order.index(1) < order.index(3):
        return order
    return tuple(reversed(order))


def reverse_path_order(order):
    relabeled = tuple(8-i for i in order)
    return canonical(relabeled)


def main():
    orders = [
        p for p in permutations(range(1,8))
        if p.index(1) < p.index(3)
    ]
    assert len(orders) == 2520

    image = {p: reverse_path_order(p) for p in orders}
    assert all(q in image for q in image.values())
    assert all(image[image[p]] == p for p in orders)

    fixed = [p for p in orders if image[p] == p]
    paired = (len(orders)-len(fixed))//2
    orbit_count = len(fixed)+paired

    assert len(fixed) == 24
    assert paired == 1248
    assert orbit_count == 1272

    print(f"Ordens normalizadas: {len(orders)}")
    print(f"Ordens fixas pela involução: {len(fixed)}")
    print(f"Órbitas de tamanho 2: {paired}")
    print(f"Órbitas totais: {orbit_count}")
    print("OK: aplicação é involutiva; redução exata por reversão.")

if __name__ == "__main__":
    main()
