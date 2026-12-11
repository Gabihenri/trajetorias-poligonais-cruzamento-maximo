#!/usr/bin/env python3
"""Gera figuras reprodutíveis das construções M4, M5 e da testemunha M6.

Dependências: Python 3.10+, matplotlib.
Execute na raiz do repositório:
    python publicacoes/figuras/gerar_figuras.py

As coordenadas M4 e M5 são avaliadas diretamente das expressões exatas
registradas nos documentos-fonte. M6 mostra a testemunha racional certificada
(aproximação inferior), não a família transformada usada no argumento de limite.
"""
from pathlib import Path
import math
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def intersections(points):
    segs = [(points[i], points[i + 1]) for i in range(len(points) - 1)]
    found = []
    for i in range(len(segs)):
        p, p2 = segs[i]
        r = sub(p2, p)
        for j in range(i + 2, len(segs)):
            q, q2 = segs[j]
            s = sub(q2, q)
            den = cross(r, s)
            if abs(den) < 1e-14:
                continue
            qp = sub(q, p)
            t = cross(qp, s) / den
            u = cross(qp, r) / den
            if 0 < t < 1 and 0 < u < 1:
                found.append((p[0] + t * r[0], p[1] + t * r[1]))
    return found


def draw(name, points, title, note, label_offsets=None):
    fig, ax = plt.subplots(figsize=(8.4, 6.2), constrained_layout=True)
    xs, ys = zip(*points)
    ax.plot(xs, ys, marker="o", linewidth=1.8, markersize=5)
    ax.scatter(xs, ys, zorder=4)
    label_offsets = label_offsets or {}
    for k, (x, y) in enumerate(points):
        offset = label_offsets.get(k, (5, 6))
        ax.annotate(f"$P_{k}$", (x, y), xytext=offset,
                    textcoords="offset points", fontsize=9,
                    bbox={"boxstyle": "round,pad=0.12", "fc": "white", "ec": "none", "alpha": 0.78})
    hits = intersections(points)
    if hits:
        hx, hy = zip(*hits)
        ax.scatter(hx, hy, marker="x", s=42, linewidths=1.4, zorder=5)
    ax.set_title(title, fontsize=13)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.grid(True, linewidth=0.45, alpha=0.45)
    ax.set_aspect("equal", adjustable="datalim")
    ax.text(0.01, -0.13, note, transform=ax.transAxes, fontsize=8.5,
            va="top", wrap=True)
    fig.savefig(OUT / f"{name}.svg", format="svg")
    fig.savefig(OUT / f"{name}.png", dpi=220, format="png")
    plt.close(fig)
    print(f"OK: publicacoes/figuras/{name}.svg ({len(hits)} cruzamentos)")


def main():
    # M4: membro da família com d=1/5, estritamente no intervalo (0,1/3).
    d = 1 / 5
    m4 = [(2, -2*d), (0, 0), (1, d), (1, -3*d), (1-d*d, 3*d)]
    draw("M4_familia_d_1_5", m4, "M=4 — membro da família admissível",
         "d=1/5. Os marcadores × indicam cruzamentos próprios dos pares não consecutivos.")

    # M5: coordenadas exatas do documento, avaliadas numericamente apenas para plotagem.
    r3 = math.sqrt(3)
    m5 = [(2, -1), (-2-r3, -1), (1+r3, 1+r3),
          (-1, -2-r3), (-1, 2+r3), (1+r3/2, 1/2-r3)]
    draw("M5_construcao_exata", m5, "M=5 — construção que atinge √3/2",
         "Coordenadas provenientes de Q(√3); a avaliação decimal serve somente à figura.")

    # M6: decimais finitos tratados como racionais exatos na certificação de origem.
    m6 = [(0, 0), (-3.573300780639, -6.833823248873),
          (-1.524245486478, -2.915069000709),
          (1.777631895484, -8.118873954378),
          (-1.524246387803, -2.915069572611),
          (4.627182022399, -2.657719482800),
          (-7.841832470785, -3.179373169416)]
    draw("M6_testemunha_racional", m6, "M=6 — testemunha racional admissível",
         "Testemunha inferior certificada, com a(P)≈0,8660253749; não é a família-limite transformada.",
         label_offsets={0: (-12, -15), 1: (-28, 10), 2: (-30, 15),
                        3: (8, -17), 4: (12, -18), 5: (9, 8), 6: (-28, 8)})


if __name__ == "__main__":
    main()
