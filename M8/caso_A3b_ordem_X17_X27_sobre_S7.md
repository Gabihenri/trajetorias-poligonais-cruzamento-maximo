# M8 — Caso A3b: ordem dos cruzamentos iniciais sobre S7

## Notação

Em cada trajetória finita:
[
u_1=P_1-P_0,\
u_2=P_2-P_1,\
w_7=P_7-P_6,\
r=P_1-P_6.
]
Use [a,b]=a_xb_y-a_yb_x.

Como S7 cruza propriamente S1 e S2, os parâmetros de interseção sobre a reta de S7, partindo de P6, são bem definidos:
[
t_{17}=\frac{[r,u_1]}{[w_7,u_1]},\qquad
t_{27}=\frac{[r,u_2]}{[w_7,u_2]}.
]
Para cruzamentos próprios em S7, ambos pertencem a (0,1).

## Diferença dos parâmetros

Subtraindo:
[
t_{17}-t_{27}=
\frac{[r,u_1][w_7,u_2]-[r,u_2][w_7,u_1]}
{[w_7,u_1][w_7,u_2]}.
]
A identidade determinantal em dimensão dois:
[
[a,b][c,d]-[a,d][c,b]=[a,c][b,d]
]
dá:
[
\boxed{
t_{17}-t_{27}=
\frac{[r,w_7][u_1,u_2]}
{[w_7,u_1][w_7,u_2]}.
}
]

Logo, a ordem de X17 e X27 ao percorrer S7 de P6 para P7 é determinada pelo sinal desse quociente.

## Interpretação

O fator [r,w7] mede a orientação de P1 em relação à reta de S7. O fator [u1,u2] mede a orientação relativa dos dois segmentos iniciais. Os denominadores medem as orientações relativas entre S7 e cada segmento inicial.

No limite do Caso A, u1 e u2 têm direções paralelas (mesma orientação dos vetores da trajetória), de modo que [u1,u2] tende a zero após normalizações limitadas. Isso não fixa o sinal para cada trajetória finita e não determina a ordem limite dos parâmetros.

## Limite lógico

A identidade é exata. Ela não demonstra que a ordem de X17,X27 sobre S7 coincide ou difere da ordem correspondente sobre S8. Para comparar as ordens será necessário controlar os fatores de orientação de ambas as retas e suas escalas de aproximação.
