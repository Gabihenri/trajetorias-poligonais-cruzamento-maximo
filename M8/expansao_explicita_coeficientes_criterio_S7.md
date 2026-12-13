# M8 — expansao explicita dos coeficientes do criterio S7

## 1. Dados centrais

No ramo p>0:
[
L=\lambda\rho X,\quad A=ea/f,\quad B=(1-eb)/f,
]
[
C_x=1-a-A-X,\quad C_y=1-b-B+\rho X,
]
[
U=p+C_x=p+1-a-A-X,
\quad V=q+C_y=1-b-B+\rho X-L,
]
pois (q=-L).

Os coeficientes do criterio escalar sao
[
f_1=Ub-Va,\quad f_4=-UL-Vp,
\quad g_1=-(a+A)b-(1-b-B)a,
\quad g_4=(a+A)L-(1-b-B)p.
]

## 2. Expansoes verificadas

Substituindo:
[
\boxed{f_1=bp+b-a-bA+aB-X(b+a\rho)+aL.}
]
[
\boxed{f_4=-L(p+1-a-A-X)-p(1-b-B+\rho X-L).}
]
[
\boxed{g_1=-a+aB-bA.}
]
[
\boxed{g_4=L(a+A)-p(1-b-B).}
]

Com (A=ea/f) e (B=(1-eb)/f):
[
\boxed{g_1=-a+\frac{a(1-2eb)}{f}.}
]
Esta ultima identidade decorre de
(aB-bA=a(1-eb)/f-bea/f=a(1-2eb)/f).

## 3. Cuidado com sinais

Nao ha sinal universal para (g_1) a partir das hipoteses atualmente listadas. Em particular, nao assumir (g_1<0) sem obter uma desigualdade adicional que o imponha.

Os coeficientes (f_1,f_4,g_4) tambem devem ser avaliados no dominio central completo; as expansoes, por si so, nao fixam seus sinais.

## 4. Teste escalar resultante

Com
[
\varepsilon=\operatorname{sgn}(H_{17}K_{47}),\quad r>0,
]
a viabilidade do bloco isolado S7 equivale a:
[
0<f_1+\varepsilon f_4r<K,
\quad
0<g_4+\varepsilon g_1/r<K,
\quad K=pb+aL.
]
Multiplicando a segunda desigualdade por r:
[
g_4r+\varepsilon g_1>0,
\quad
(K-g_4)r-\varepsilon g_1>0.
]
A intersecao das quatro desigualdades lineares em r deve ser testada com casos separados para coeficientes nulos.

## 5. Estado

Expansao algébrica concluida. Nenhum sinal adicional nem inviabilidade foi provado nesta etapa. A proxima tarefa e combinar as desigualdades centrais ja conhecidas para obter sinais ou limites rigorosos para (f_1,f_4,g_1,g_4,H_{17},K_{47}), e entao aplicar o criterio de intervalos.
