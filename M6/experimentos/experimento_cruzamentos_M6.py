#!/usr/bin/env python3
"""Maximização de cruzamentos em trajetórias contínuas retilíneas.

Uso:
  python experimento_cruzamentos_M6.py
  python experimento_cruzamentos_M6.py --segments 8 --trials 5000

Aritmética exata: orientações inteiras e interseções Fraction.
Só conta cruzamentos próprios entre interiores de segmentos não consecutivos.
"""
import argparse, csv, json, random, time
from fractions import Fraction


def orient(a, b, c):
    return ((b[0]-a[0])*(c[1]-a[1])
            - (b[1]-a[1])*(c[0]-a[0]))


def proper_intersection(a, b, c, d):
    o1, o2 = orient(a,b,c), orient(a,b,d)
    o3, o4 = orient(c,d,a), orient(c,d,b)
    if not (o1*o2 < 0 and o3*o4 < 0):
        return None
    rx, ry = b[0]-a[0], b[1]-a[1]
    sx, sy = d[0]-c[0], d[1]-c[1]
    qx, qy = c[0]-a[0], c[1]-a[1]
    den = rx*sy - ry*sx
    t = Fraction(qx*sy - qy*sx, den)
    return (Fraction(a[0]) + t*rx, Fraction(a[1]) + t*ry)


def count_trajectory(points):
    m = len(points)-1
    records, unique = [], set()
    for i in range(m):
        for j in range(i+2, m):
            p = proper_intersection(points[i], points[i+1],
                                    points[j], points[j+1])
            if p is not None:
                unique.add(p)
                records.append({"segment_1": i+1, "segment_2": j+1,
                                "x": str(p[0]), "y": str(p[1])})
    return len(records), len(unique), records


def generate_trajectory(m, rng, low=-1000, high=1000):
    pts = []
    while len(pts) < m+1:
        p = (rng.randint(low, high), rng.randint(low, high))
        if not pts or p != pts[-1]:
            pts.append(p)
    return pts


def run_experiment(m=6, trials=1000, seed=20261206,
                   low=-1000, high=1000):
    rng = random.Random(seed)
    bound = (m-1)*(m-2)//2
    results, best = [], None
    total = 0
    start = time.perf_counter()
    for trial in range(1, trials+1):
        points = generate_trajectory(m, rng, low, high)
        pair_count, unique_count, intersections = count_trajectory(points)
        row = {"trial": trial, "pair_crossings": pair_count,
               "distinct_points": unique_count,
               "vertices": json.dumps(points),
               "intersections": json.dumps(intersections)}
        results.append(row)
        total += pair_count
        if best is None or pair_count > best["pair_crossings"]:
            best = {"trial": trial, "points": points,
                    "pair_crossings": pair_count,
                    "distinct_points": unique_count,
                    "intersections": intersections}
    elapsed = time.perf_counter()-start
    hist = {}
    for row in results:
        k = str(row["pair_crossings"])
        hist[k] = hist.get(k, 0)+1
    report = {
        "segments": m, "trials": trials, "seed": seed,
        "coordinate_range": [low, high],
        "upper_bound_on_crossing_pairs": bound,
        "best_pair_crossings_found": best["pair_crossings"],
        "best_distinct_intersection_points": best["distinct_points"],
        "best_trial": best["trial"],
        "best_vertices": best["points"],
        "best_intersections": best["intersections"],
        "mean_pair_crossings": total/trials,
        "attainment_of_pair_bound_percent": 100*best["pair_crossings"]/bound
            if bound else 100.0,
        "histogram": hist, "elapsed_seconds": elapsed,
        "warning": "Busca aleatória não prova que o melhor resultado seja ótimo."
    }
    return results, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--segments", type=int, default=6)
    ap.add_argument("--trials", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--low", type=int, default=-1000)
    ap.add_argument("--high", type=int, default=1000)
    ap.add_argument("--csv", default="resultados_M6_1000_trajetorias.csv")
    ap.add_argument("--json", default="relatorio_M6_1000.json")
    args = ap.parse_args()
    if args.segments < 2 or args.trials < 1 or args.low >= args.high:
        ap.error("Parâmetros inválidos.")
    rows, report = run_experiment(args.segments, args.trials, args.seed,
                                  args.low, args.high)
    with open(args.csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    with open(args.json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()