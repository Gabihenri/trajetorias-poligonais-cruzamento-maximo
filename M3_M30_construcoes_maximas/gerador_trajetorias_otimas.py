from fractions import Fraction
import argparse, random, json

def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]

def proper_intersection(a, b, c, d):
    r=(b[0]-a[0], b[1]-a[1])
    s=(d[0]-c[0], d[1]-c[1])
    q=(c[0]-a[0], c[1]-a[1])
    den=cross(r,s)
    if den == 0:
        return None
    t=Fraction(cross(q,s),den)
    u=Fraction(cross(q,r),den)
    if not (0<t<1 and 0<u<1):
        return None
    return (Fraction(a[0])+t*r[0], Fraction(a[1])+t*r[1])

def generate(M, D=1000, seed=20261206, max_tries=100000):
    if M < 2 or D < 8:
        raise ValueError("Use M >= 2 e D >= 8.")
    rng=random.Random(seed+M)
    order=list(range(0,M+1,2))+list(range(1,M+1,2))
    L=D//4-1
    for trial in range(1,max_tries+1):
        eps=[rng.randint(-L,L) for _ in range(M+1)]
        curve=[(k*D,D*k*k+eps[k]) for k in range(M+1)]
        P=[None]*(M+1)
        for rank,vertex in enumerate(order):
            P[vertex]=curve[rank]
        seen=set()
        valid=True
        for i in range(M):
            for j in range(i+2,M):
                point=proper_intersection(P[i],P[i+1],P[j],P[j+1])
                if point is None or point in seen:
                    valid=False
                    break
                seen.add(point)
            if not valid:
                break
        if valid:
            return P, eps, trial, len(seen)
    raise RuntimeError("Aumente D ou max_tries.")

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--segments",type=int,default=8)
    ap.add_argument("--D",type=int,default=1000)
    ap.add_argument("--seed",type=int,default=20261206)
    args=ap.parse_args()
    P,eps,trials,n=generate(args.segments,args.D,args.seed)
    print(json.dumps({"segments":args.segments,"vertices":P,
                      "perturbations":eps,"search_trials":trials,
                      "crossings":n,
                      "upper_bound":(args.segments-1)*(args.segments-2)//2},
                     indent=2))
