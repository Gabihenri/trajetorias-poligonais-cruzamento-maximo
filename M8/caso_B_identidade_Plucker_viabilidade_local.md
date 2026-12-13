# M8 — Caso B: identidade de Plücker e redução das seis condições

## 1. Quatro vetores no plano

Mantenha:
[
u=P_3-P_2,quad e=P_4-P_3,quad
v=P_5-P_4,quad w=P_6-P_5.
]
Defina os seis determinantes:
[
A=[u,v], B=[u,e], C=[e,v],D=[u,w], E=[e,w], F=[v,w].
]

Como os quatro vetores pertencem a um espaço de dimensão dois, vale a identidade de Plücker:
[
oxed{BF-AE+DC=0.}	ag{P}
]
Ela é uma relação exata, independente de qualquer limite.

## 2. Parâmetros em termos dos seis determinantes

As fórmulas anteriores dão:
[
lambda_{35}=-C/A,quad mu_{35}=-B/A,
]
[
lambda_{36}=-(E+F)/D,quad

u_{36}=-(A+B)/D,
]
[
alpha_{46}=(E+F)/E,quad

u_{46}=-C/E.
]

Suponha A≠0, D≠0 e E≠0, como exigido pelos cruzamentos próprios correspondentes. Normalize:
[
b=B/A, c=C/A, d=D/A, e_0=E/A, f=F/A.
]
Então:
[
e_0=bf+dc,
]
e os seis parâmetros tornam-se:
[
lambda_{35}=-c,quad mu_{35}=-b,
]
[
lambda_{36}=-(e_0+f)/d,quad

u_{36}=-(1+b)/d,
]
[
alpha_{46}=(e_0+f)/e_0,quad

u_{46}=-c/e_0.
]

## 3. O sistema de interioridade é localmente viável

Das condições 0<parâmetro<1, obtemos:
[
-1<b<0,quad -1<c<0,
]
[
0<-(e_0+f)/d<1,quad
0<-(1+b)/d<1,
]
[
0<(e_0+f)/e_0<1,quad
0<-c/e_0<1.
]

As últimas quatro desigualdades implicam:
[
e_0>0,quad d<0,quad f<0,quad e_0+f>0.
]
Escrevendo:
[
b=-B, c=-C, d=-D, f=-F,
]
com B,C∈(0,1), D>0 e 0<F<e_0, a identidade de Plücker dá:
[
oxed{e_0=BF+DC.}
]
As demais condições reduzem-se a:
[
oxed{0<DC-(1-B)F<D,}
]
[
oxed{D>1-B,qquad e_0>C.}
]

## 4. Exemplo numérico de viabilidade algébrica

Escolha:
[
B=1/2,quad C=1/2,quad D=1,quad F=1/10.
]
Então:
[
e_0=BF+DC=3/4,
quad e_0+f=13/20.
]
Os seis parâmetros são:
[
lambda_{35}=1/2,quad mu_{35}=1/2,
]
[
lambda_{36}=13/20,quad 
u_{36}=1/2,
]
[
alpha_{46}=13/15,quad 
u_{46}=2/3.
]
Todos pertencem estritamente a (0,1).

Isso prova que as três incidências, consideradas isoladamente no nível dos seis determinantes, não geram contradição.

**Cuidado:** o exemplo é uma solução do sistema determinantal reduzido, não uma trajetória M8. Não verifica a compatibilidade vetorial completa com comprimentos, fechamento, S7/S8 nem todas as demais interseções.

## 5. Consequência para a estratégia

A identidade de Plücker elimina uma variável, mas não exclui o Caso B. O obstáculo restante é global: incorporar as incidências com S7 e S8 e as relações de orientação/comprimento que decorrem de:
[
P_4^*=P_6^*,qquad S_5^*=S_6^*,qquad S_4^*\subseteq S_3^*.
]

O próximo teste deve parametrizar as perturbações dos vetores em torno dessas relações de sobreposição, e não continuar tentando obter contradição apenas das três interseções 35, 36 e 46.
