# M8 — bloco S7 em coordenadas dos denominadores

## 1. Mudanca invertivel

Defina
[
L=\lambda\rho X>0,\quad K=pb+aL>0,
\quad d_1=D_{17}=Lm+pn,\quad d_4=D_{47}=bm-an.
]
Como o determinante da transformacao e (-K\ne0), temos:
[
\boxed{m=(ad_1+pd_4)/K,\qquad n=(bd_1-Ld_4)/K.}
]

## 2. Numeradores transformados

Defina
[
U=p+C_x,\quad V=q+C_y=C_y-L,
\quad M=a+A,\quad N=1-b-B.
]
Entao:
[
L_{17}=Un-Vm
=\frac{(Ub-Va)d_1+(-UL-Vp)d_4}{K}.
]
E
[
G_{47}=-Mn-Nm
]
nao e a expressao correta; usando diretamente (G_{47}=-Mn-Nm) confundiria os coeficientes. A expressao correta e
[
G_{47}=-Mn-Nm
]
somente se (M=N), o que nao se assume. Portanto escrevemos explicitamente:
[
G_{47}=-M n-Nm
=\frac{(-Mb-Na)d_1+(ML-Np)d_4}{K}.
]
Os outros dois numeradores sao constantes:
[
H_{17}=C_xq-C_yp=-C_xL-C_yp,
\quad K_{47}=Ab+a(1-B).
]

## 3. Parametros

Assim:
[
\lambda_{17}=\frac{(Ub-Va)d_1+(-UL-Vp)d_4}{K d_1},
\quad
\alpha_{17}=\frac{H_{17}}{d_1},
]
[
\gamma_{47}=\frac{(-Mb-Na)d_1+(ML-Np)d_4}{K d_4},
\quad
\beta_{47}=\frac{K_{47}}{d_4}.
]

## 4. Condicoes de interioridade

A condicao (0<\alpha_{17}<1) e equivalente a
[
H_{17}d_1>0,\quad(d_1-H_{17})d_1>0.
]
Analogamente:
[
K_{47}d_4>0,\quad(d_4-K_{47})d_4>0.
]
Para lambda e gamma, defina as formas lineares
[
F=(Ub-Va)d_1+(-UL-Vp)d_4,
]
[
G=(-Mb-Na)d_1+(ML-Np)d_4.
]
Entao:
[
F d_1>0,\quad(Kd_1-F)d_1>0,
]
[
G d_4>0,\quad(Kd_4-G)d_4>0.
]
Em cada quadrante de sinais de (d1,d4), as oito condicoes sao desigualdades lineares estritas em duas variaveis, pois os sinais de d1,d4 ficam fixados e K>0.

## 5. Observacao sobre uma errata interna

A definicao correta e (G_{47}=-M n-Nm), com (M=a+A), (N=1-b-B). A formula transformada acima foi obtida substituindo (m,n) da inversa. Nao interpretar os dois coeficientes como iguais.

## 6. Conclusao

A mudanca de coordenadas efetivamente transforma a verificacao de cada quadrante em viabilidade de semiplanos abertos em (d1,d4). Os parametros alpha17 e beta47 dao restricoes de intervalo em cada denominador individual; lambda17 e gamma47 fornecem as restricoes acopladas.

Nenhum quadrante foi eliminado nesta etapa. O passo seguinte e calcular os coeficientes numericos/simbolicos a partir das variaveis centrais e testar se a intersecao de semiplanos e vazia para algum ramo, usando certificados exatos.
