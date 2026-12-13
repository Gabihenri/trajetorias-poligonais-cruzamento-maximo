# M8 — reducao do bloco S7 a quatro desigualdades lineares por ramo de sinal

## 1. Parametros e numeradores

Mantemos
[
q=-\lambda\rho X,quad
v_1=(p,q),quad v_4=(-a,-b),quad
v_7=(m,n),
]
e
[
C_x=1-a-A-X,quad C_y=1-b-B+\rho X.
]

Defina os quatro denominadores/numeradores:
[
D_{17}=pn-qm=pn+\lambda\rho Xm,
]
[
L_{17}=(p+C_x)n-(q+C_y)m,
quad
H_{17}=C_xq-C_yp,
]
[
D_{47}=bm-an,
]
[
G_{47}=(-a-A)n-(1-b-B)m,
quad
K_{47}=Ab+a(1-B).
]

Entao:
[
\lambda_{17}=L_{17}/D_{17},\quad
\alpha_{17}=H_{17}/D_{17},
]
[
\gamma_{47}=G_{47}/D_{47},\quad
\beta_{47}=K_{47}/D_{47}.
]

## 2. Conversao exata de 0<N/D<1

Para quaisquer reais N,D com D nao nulo:
[
0<N/D<1
]
equivale a
[
ND>0,\qquad (D-N)D>0.
]
Portanto o bloco S7 e exatamente:
[
L_{17}D_{17}>0,\
(D_{17}-L_{17})D_{17}>0,\
H_{17}D_{17}>0,\
(D_{17}-H_{17})D_{17}>0,
]
[
G_{47}D_{47}>0,\
(D_{47}-G_{47})D_{47}>0,\
K_{47}D_{47}>0,\
(D_{47}-K_{47})D_{47}>0.
]

## 3. Estratificacao em sinais

Fixado o sinal de (D_{17}) e (D_{47}), cada uma das oito desigualdades acima e uma desigualdade linear estrita em (m,n), pois todos os numeradores e denominadores sao lineares em m,n.

Assim, para cada escolha
[
(\operatorname{sgn}D_{17},\operatorname{sgn}D_{47})\in\{+,-\}^2,
]
a existencia de (v_7=(m,n)) que satisfaz simultaneamente os cruzamentos (1,7) e (4,7) equivale a nao vacuidade de uma intersecao de oito semiplanos abertos em R².

Este e um teste finito e exato de viabilidade linear por estrato. Nao exige assumir sinais de m,n, dos determinantes ou de K47.

## 4. Numerador K47 e cautela

Usando as identidades centrais:
[
A=ea/f,\qquad B=(1-eb)/f,
]
obtemos
[
K_{47}=Ab+a(1-B)
=\frac{a}{f}(f-1+2eb).
]
O sinal de (K_{47}) nao esta determinado apenas por (0<e,b,f<1). Portanto nao se pode fixar o sinal de (D_{47}) nesta etapa.

## 5. Conclusao

O bloco (1,7)+(4,7) foi reduzido a quatro casos de sinais para os denominadores e a viabilidade de oito desigualdades lineares estritas em m,n. Nenhum caso foi declarado impossivel sem resolver o sistema correspondente.

Proximo passo: repetir a reducao para S8 em (r,s), depois acoplar as duas viabilidades por (S_7,S_8) e a condicao de nao concorrencia tripla em S1 e S4.
