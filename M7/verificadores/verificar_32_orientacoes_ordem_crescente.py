#!/usr/bin/env python3
"""Certificação racional completa das 32 orientações para a ordem t_i=i-1 (M=7).

Verifica 30 certificados de Gordan e 2 testemunhas primais estritas.
Todas as operações geométricas são feitas com fractions.Fraction.
"""
from fractions import Fraction as F
from itertools import combinations

CERTIFICATES = [
  {
    "bits": [
      0,
      0,
      0,
      0,
      0
    ],
    "support": [
      7,
      8,
      15,
      17,
      25,
      39
    ],
    "weights": [
      "20/87",
      "16/87",
      "16/87",
      "5/29",
      "4/29",
      "8/87"
    ]
  },
  {
    "bits": [
      0,
      0,
      0,
      0,
      1
    ],
    "support": [
      0,
      10,
      22,
      23,
      24
    ],
    "weights": [
      "1/11",
      "3/22",
      "9/44",
      "9/44",
      "4/11"
    ]
  },
  {
    "bits": [
      0,
      0,
      0,
      1,
      0
    ],
    "support": [
      11,
      20,
      36
    ],
    "weights": [
      "6/13",
      "4/13",
      "3/13"
    ]
  },
  {
    "bits": [
      0,
      0,
      0,
      1,
      1
    ],
    "support": [
      6,
      10,
      11,
      16,
      26,
      38
    ],
    "weights": [
      "10/79",
      "13/79",
      "21/79",
      "30/79",
      "3/79",
      "2/79"
    ]
  },
  {
    "bits": [
      0,
      0,
      1,
      0,
      0
    ],
    "support": [
      25,
      32
    ],
    "weights": [
      "4/9",
      "5/9"
    ]
  },
  {
    "bits": [
      0,
      0,
      1,
      0,
      1
    ],
    "support": [
      1,
      10,
      21,
      30,
      36
    ],
    "weights": [
      "36/71",
      "18/71",
      "8/71",
      "6/71",
      "3/71"
    ]
  },
  {
    "bits": [
      0,
      0,
      1,
      1,
      0
    ],
    "support": [
      20,
      30,
      31
    ],
    "weights": [
      "1/2",
      "1/4",
      "1/4"
    ]
  },
  {
    "bits": [
      0,
      0,
      1,
      1,
      1
    ],
    "support": [
      16,
      25
    ],
    "weights": [
      "3/7",
      "4/7"
    ]
  },
  {
    "bits": [
      0,
      1,
      0,
      0,
      0
    ],
    "support": [
      29,
      36
    ],
    "weights": [
      "2/5",
      "3/5"
    ]
  },
  {
    "bits": [
      0,
      1,
      0,
      0,
      1
    ],
    "support": [
      19,
      26
    ],
    "weights": [
      "2/5",
      "3/5"
    ]
  },
  {
    "bits": [
      0,
      1,
      0,
      1,
      1
    ],
    "support": [
      28,
      37
    ],
    "weights": [
      "2/5",
      "3/5"
    ]
  },
  {
    "bits": [
      0,
      1,
      1,
      0,
      0
    ],
    "support": [
      6,
      8,
      30,
      31,
      35,
      36
    ],
    "weights": [
      "5/154",
      "5/77",
      "5/77",
      "30/77",
      "12/77",
      "45/154"
    ]
  },
  {
    "bits": [
      0,
      1,
      1,
      0,
      1
    ],
    "support": [
      14,
      21,
      38
    ],
    "weights": [
      "1/2",
      "3/8",
      "1/8"
    ]
  },
  {
    "bits": [
      0,
      1,
      1,
      1,
      0
    ],
    "support": [
      8,
      20,
      21,
      25
    ],
    "weights": [
      "1/6",
      "1/4",
      "1/4",
      "1/3"
    ]
  },
  {
    "bits": [
      0,
      1,
      1,
      1,
      1
    ],
    "support": [
      2,
      8,
      22,
      27,
      30,
      36
    ],
    "weights": [
      "1/37",
      "2/37",
      "9/37",
      "4/37",
      "12/37",
      "9/37"
    ]
  },
  {
    "bits": [
      1,
      0,
      0,
      0,
      0
    ],
    "support": [
      29,
      36
    ],
    "weights": [
      "2/5",
      "3/5"
    ]
  },
  {
    "bits": [
      1,
      0,
      0,
      0,
      1
    ],
    "support": [
      1,
      15,
      17,
      18,
      30
    ],
    "weights": [
      "1/13",
      "4/13",
      "3/13",
      "3/13",
      "2/13"
    ]
  },
  {
    "bits": [
      1,
      0,
      0,
      1,
      0
    ],
    "support": [
      11,
      16,
      25
    ],
    "weights": [
      "6/13",
      "3/13",
      "4/13"
    ]
  },
  {
    "bits": [
      1,
      0,
      0,
      1,
      1
    ],
    "support": [
      11,
      14,
      18,
      30,
      36
    ],
    "weights": [
      "4/23",
      "4/23",
      "8/23",
      "4/23",
      "3/23"
    ]
  },
  {
    "bits": [
      1,
      0,
      1,
      0,
      0
    ],
    "support": [
      9,
      31,
      32,
      37,
      38
    ],
    "weights": [
      "1/19",
      "9/19",
      "5/38",
      "9/38",
      "2/19"
    ]
  },
  {
    "bits": [
      1,
      0,
      1,
      1,
      0
    ],
    "support": [
      9,
      16,
      29
    ],
    "weights": [
      "2/11",
      "3/11",
      "6/11"
    ]
  },
  {
    "bits": [
      1,
      0,
      1,
      1,
      1
    ],
    "support": [
      1,
      18,
      26,
      33
    ],
    "weights": [
      "3/31",
      "1/31",
      "12/31",
      "15/31"
    ]
  },
  {
    "bits": [
      1,
      1,
      0,
      0,
      0
    ],
    "support": [
      3,
      11,
      23,
      25,
      28,
      35
    ],
    "weights": [
      "3/79",
      "32/395",
      "144/395",
      "12/79",
      "96/395",
      "48/395"
    ]
  },
  {
    "bits": [
      1,
      1,
      0,
      0,
      1
    ],
    "support": [
      4,
      5,
      9
    ],
    "weights": [
      "1/4",
      "1/4",
      "1/2"
    ]
  },
  {
    "bits": [
      1,
      1,
      0,
      1,
      0
    ],
    "support": [
      0,
      6,
      11,
      31
    ],
    "weights": [
      "4/17",
      "5/17",
      "6/17",
      "2/17"
    ]
  },
  {
    "bits": [
      1,
      1,
      0,
      1,
      1
    ],
    "support": [
      0,
      1,
      11,
      25
    ],
    "weights": [
      "9/20",
      "1/20",
      "3/10",
      "1/5"
    ]
  },
  {
    "bits": [
      1,
      1,
      1,
      0,
      0
    ],
    "support": [
      6,
      9,
      14,
      26,
      31,
      32
    ],
    "weights": [
      "7/39",
      "16/195",
      "12/65",
      "12/65",
      "32/195",
      "8/39"
    ]
  },
  {
    "bits": [
      1,
      1,
      1,
      0,
      1
    ],
    "support": [
      6,
      10,
      11,
      21,
      36
    ],
    "weights": [
      "3/10",
      "6/25",
      "6/25",
      "4/25",
      "3/50"
    ]
  },
  {
    "bits": [
      1,
      1,
      1,
      1,
      0
    ],
    "support": [
      12,
      16,
      17,
      31,
      37
    ],
    "weights": [
      "4/13",
      "3/13",
      "3/13",
      "2/13",
      "1/13"
    ]
  },
  {
    "bits": [
      1,
      1,
      1,
      1,
      1
    ],
    "support": [
      1,
      15,
      21,
      25,
      30,
      33
    ],
    "weights": [
      "64/611",
      "96/611",
      "120/611",
      "148/611",
      "48/611",
      "135/611"
    ]
  }
]

def xcoeff(i, j, t):
    row = [F(0) for _ in range(7)]
    row[i-1] = 1 / (t[i]-t[j])
    row[j-1] = -1 / (t[i]-t[j])
    return row

def sub(a, b):
    return [x-y for x,y in zip(a,b)]

def matrix(bits):
    t = [None] + [F(i-1) for i in range(1,8)]
    rows=[]
    for i,bit in zip(range(2,7), bits):
        low,high=((i-1,i+1) if bit==0 else (i+1,i-1))
        for j in range(1,8):
            if j in (i-1,i,i+1):
                continue
            rows.append(sub(xcoeff(i,j,t),xcoeff(i,low,t)))
            rows.append(sub(xcoeff(i,high,t),xcoeff(i,j,t)))
    assert len(rows)==40
    return rows

def verify_cert(item):
    A=matrix(item["bits"])
    weights=[F(w) for w in item["weights"]]
    assert len(item["support"])==len(weights)
    assert all(w>0 for w in weights)
    assert sum(weights,F(0))==1
    result=[sum((weights[k]*A[r][c] for k,r in enumerate(item["support"])),F(0)) for c in range(7)]
    assert result==[F(0)]*7
    return tuple(item["bits"])

def verify_primal(bits,z):
    A=matrix(bits)
    vals=[sum((row[k]*z[k] for k in range(7)),F(0)) for row in A]
    assert len(vals)==40 and min(vals)>0
    t=[None]+[F(i-1) for i in range(1,8)]
    zz=[None]+z
    dets=[(t[k]-t[i])*(zz[j]-zz[i])-(t[j]-t[i])*(zz[k]-zz[i])
          for i,j,k in combinations(range(1,8),3)]
    assert len(dets)==35 and all(d!=0 for d in dets)
    return min(vals)

def main():
    certified={verify_cert(item) for item in CERTIFICATES}
    assert len(CERTIFICATES)==30 and len(certified)==30
    primal_a=[F(1)+F(1,10000), F(0)+F(4,10000), F(3,2)+F(9,10000),
              F(0)+F(16,10000), F(3,2)+F(25,10000), F(0)+F(36,10000),
              F(1)+F(49,10000)]
    primal_b=[-F(1)+F(1,10000), F(0)+F(4,10000), -F(3,2)+F(9,10000),
              F(0)+F(16,10000), -F(3,2)+F(25,10000), F(0)+F(36,10000),
              -F(1)+F(49,10000)]
    b1=(0,1,0,1,0)
    b2=(1,0,1,0,1)
    assert b1 not in certified and b2 not in certified
    m1=verify_primal(b1,primal_a)
    m2=verify_primal(b2,primal_b)
    assert len(certified)==30
    print("30/32 orientações: certificados de Gordan exatos verificados.")
    print(f"Orientação {b1}: testemunha primal; margem mínima={m1}; 35 determinantes não nulos.")
    print(f"Orientação {b2}: testemunha primal; margem mínima={m2}; 35 determinantes não nulos.")
    print("Classificação completa das 32 orientações para esta ordem de inclinações.")

if __name__=="__main__":
    main()
