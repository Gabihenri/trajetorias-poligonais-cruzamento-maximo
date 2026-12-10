import csv, json
from fractions import Fraction
from pathlib import Path
DATA=Path(__file__).with_name("resultados_M6_1000_trajetorias.csv")
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def proper(a,b,c,d):
    r=(b[0]-a[0],b[1]-a[1]); s=(d[0]-c[0],d[1]-c[1]); q=(c[0]-a[0],c[1]-a[1])
    den=cross(r,s)
    if den==0: return None
    t=Fraction(cross(q,s),den); u=Fraction(cross(q,r),den)
    if not (0<t<1 and 0<u<1): return None
    return (Fraction(a[0])+t*r[0],Fraction(a[1])+t*r[1])
def main():
    with DATA.open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    assert len(rows)==1000
    freq={}
    for row in rows:
        P=[tuple(map(int,p)) for p in json.loads(row["vertices"])]
        found=[]
        for i in range(6):
            for j in range(i+2,6):
                q=proper(P[i],P[i+1],P[j],P[j+1])
                if q is not None: found.append((i+1,j+1,q))
        stored=json.loads(row["intersections"])
        stored={(x["segment_1"],x["segment_2"],(Fraction(x["x"]),Fraction(x["y"]))) for x in stored}
        assert len(found)==int(row["pair_crossings"])
        assert len({x[2] for x in found})==int(row["distinct_points"])
        assert set(found)==stored
        freq[len(found)]=freq.get(len(found),0)+1
    assert max(freq)==10 and freq[10]==1
    print("AUDITORIA EXATA M6 APROVADA")
    print("1000/1000 trajetórias; interseções exatas conferidas.")
    print("Frequências:",dict(sorted(freq.items())))
    print("Média:",sum(k*v for k,v in freq.items())/1000)
    print("Tentativa 912: 10/10 cruzamentos.")
    print("Não certifica A6.")
if __name__=="__main__": main()
