# M8 — combinacao exata das incidencias (2,4), (2,5) e (2,6)

## 1. Dados centrais

Na base ((v_3,v_5)), escreva
[
v_2=(x,y),quad v_4=(-a,-b),quad
v_6=(-A,-B),quad X=(1-a,1-b),
]
com (a,b,A,B>0). Os tres cruzamentos considerados sao proprios.

As identidades do nucleo dao
[
A=\frac{ea}{f},qquad B=\frac{1-eb}{f}.
]
Nao se fixa o sinal de (x) ou (y) por convencao.

## 2. Condicoes corrigidas de (2,4) e (2,5)

Defina (D_{24}=ay-bx). O cruzamento (2,4) equivale a
[
D_{24}>b,qquad 0<y<D_{24}.
]
Em particular (y>0).

O cruzamento (2,5) equivale a
[
x<-(1-a),qquad
0<b+\frac{(1-a)y}{x}<1.
]
Como (x<0), a primeira metade da segunda condicao implica
[
-bx>(1-a)y.
]
A outra metade, multiplicada por (x<0) com inversao, equivale a
[
(1-a)y>(b-1)x.
]
Portanto:
[
oxed{(1-a)y<-bx<(1-b)x;?}
]
A forma sem ambiguidade e manter as duas desigualdades originais:
[
oxed{(1-a)y<-bx,qquad (1-a)y>(b-1)x.}
]
Estas sao compativeis, pois ((b-1)x>0) quando (0<b<1) e (x<0).

## 3. Condicoes de (2,6)

Defina
[
D_{26}=yA-xB,
quad N_{26}=(1-b)A-(1-a)B,
quad T_{26}=(1-a)y-(1-b)x.
]
Os parametros sao (s_{26}=1+N_{26}/D_{26}) e (t_{26}=T_{26}/D_{26}). A admissibilidade equivale a
[
D_{26}>0,quad -D_{26}<N_{26}<0,quad 0<T_{26}<D_{26}.
]
Como (x<0,y>0), (T_{26}>0) automaticamente; permanecem as duas condicoes superiores.

A desigualdade (T_{26}<D_{26}) pode ser escrita:
[
oxed{(1-a-A)y+(1-b-B)x<0.} 	ag{C1}
]
A desigualdade (N_{26}>-D_{26}) equivale a:
[
oxed{(A-B)y+(1-b)A-(1-a)B-xB>0.} 	ag{C2}
]
(forma obtida somando (D_{26}+N_{26}>0)).

## 4. Consequencia combinada segura

Das condicoes (2,4) e (2,5), temos
[
x<-(1-a)<0,qquad y>0,
]
[
ay-bx>b,qquad (1-a)y<-bx.
]
O cruzamento (2,6) acrescenta (C1) e (C2). Nenhuma dessas desigualdades, isoladamente ou em combinacao imediata, produz contradicao sem usar os valores de (A,B) e as incidencias restantes.

Substituindo (A=ea/f), (B=(1-eb)/f) em (C1):
[
\left(1-a-\frac{ea}{f}\right)y+
\left(1-b-\frac{1-eb}{f}\right)x<0.
]
Essa e uma restricao linear explicita em (x,y) com coeficientes determinados pelos parametros centrais.

## 5. Observacao de rigor sobre (2,5)

A equivalencia (t_{25}<1), para (x<0), e
[
b+\frac{(1-a)y}{x}<1
iff
(1-a)y>(1-b)(-x)
]
ou, equivalentemente, ((1-a)y>(b-1)x). Essa forma foi escrita explicitamente para evitar erro de inversao ao multiplicar por (x<0).

## 6. Proximo passo

Substituir as relacoes centrais em (C1) e (C2), e comparar com a faixa de (y/(-x)) imposta por (2,4) e (2,5). A analise deve ser feita por razao positiva (ho=y/(-x)), reduzindo o problema a intervalos unidimensionais sem perder sinais.
