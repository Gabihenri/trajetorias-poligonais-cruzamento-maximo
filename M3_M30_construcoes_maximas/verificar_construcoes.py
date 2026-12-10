from __future__ import annotations
import csv
import importlib.util
from pathlib import Path
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("generator",HERE/"gerador_trajetorias_otimas.py")
generator=importlib.util.module_from_spec(spec); spec.loader.exec_module(generator)
def main():
    rows=list(csv.DictReader((HERE/"construcao_geral_resultados_M3_M30.csv").open(newline="",encoding="utf-8")))
    assert len(rows)==28 and [int(r["M"]) for r in rows]==list(range(3,31))
    for row in rows:
        M,D=int(row["M"]),int(row["D"])
        P,eps,trials,crossings=generator.generate(M,D=D,seed=20261206)
        expected=(M-1)*(M-2)//2
        points=[]
        for i in range(M):
            for j in range(i+2,M):
                p=generator.proper_intersection(P[i],P[i+1],P[j],P[j+1])
                assert p is not None,(M,i+1,j+1)
                points.append(p)
        maxcoord=max(abs(x) for p in P for x in p)
        min2=min(2*D+eps[k+1]-2*eps[k]+eps[k-1] for k in range(1,len(eps)-1))
        assert trials==int(row["search_trials"]) and crossings==expected
        assert len(points)==expected==len(set(points))
        assert expected==int(row["expected_crossings"])==int(row["verified_crossings"])==int(row["distinct_intersections"])
        assert maxcoord==int(row["max_abs_coordinate"]) and min2==int(row["min_second_difference"])
        assert 20261206+M==int(row["seed"])
    print("AUDITORIA M3-M30 APROVADA")
    print("28 casos regenerados deterministicamente.")
    print("Todos os pares não consecutivos cruzam propriamente.")
    print("Todos os pontos de cruzamento são distintos (Fraction exato).")
    print("Contagens verificadas: Q(M)=(M-1)(M-2)/2, de M=3 a M=30.")
if __name__=="__main__": main()
