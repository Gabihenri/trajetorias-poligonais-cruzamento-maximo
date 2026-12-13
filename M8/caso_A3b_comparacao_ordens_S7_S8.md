# M8 — Caso A3b: comparação das ordens de cruzamento sobre S7 e S8

## Fórmula para S8

Use a notação:
[
u_1=P_1-P_0,\
u_2=P_2-P_1,\
w_8=P_8-P_7,\
r_8=P_1-P_7.
]
Com [a,b]=a_xb_y-a_yb_x, os parâmetros dos cruzamentos X18=S1∩S8 e X28=S2∩S8, medidos a partir de P7, são:
[
t_{18}=\frac{[r_8,u_1]}{[w_8,u_1]},\qquad
t_{28}=\frac{[r_8,u_2]}{[w_8,u_2]}.
]
Logo:
[
\boxed{
t_{18}-t_{28}=
\frac{[r_8,w_8][u_1,u_2]}
{[w_8,u_1][w_8,u_2]}.
}
]

## Comparação com S7

A fórmula já obtida para S7 é:
[
t_{17}-t_{27}=
\frac{[r_7,w_7][u_1,u_2]}
{[w_7,u_1][w_7,u_2]},
]
onde:
[
r_7=P_1-P_6,\
w_7=P_7-P_6.
]

Portanto, quando [u1,u2]≠0:
[
\operatorname{sgn}\frac{t_{18}-t_{28}}{t_{17}-t_{27}}
=
\operatorname{sgn}\left(
\frac{[r_8,w_8]}{[r_7,w_7]}
\frac{[w_7,u_1][w_7,u_2]}{[w_8,u_1][w_8,u_2]}
\right).
]

## Por que [u1,u2] não pode ser zero

Sob as hipóteses atuais, S7 cruza propriamente S1 e S2. Se u1 e u2 fossem colineares, os suportes de S1 e S2 coincidiriam. Como S7 não é colinear com esse suporte e cruza ambos, os dois cruzamentos seriam o mesmo ponto. Isso seria uma concorrência de S1,S2,S7, proibida. Logo:
[
[u_1,u_2]\ne0.
]
O mesmo raciocínio vale usando S8.

## Relações entre os vetores finais

Como:
[
r_8=r_7-w_7,
]
temos:
[
[r_8,w_8]=[r_7,w_8]-[w_7,w_8].
]
No limite A3b, w7 e w8 são paralelos em sentidos opostos, de modo que [w7*,w8*]=0. Contudo, o sinal de [w7,w8] para cada trajetória finita e sua ordem em relação a [r7,w8] não são determinados apenas pela configuração limite.

## Conclusão

As duas ordens são comparadas por uma razão exata de determinantes. A colinearidade dos dois segmentos iniciais é excluída pelas hipóteses de cruzamentos e ausência de concorrência tripla. Ainda não se deduz que as ordens em S7 e S8 devam coincidir ou ser opostas: isso depende de sinais de primeira ordem que não são fixados pela geometria-limite conhecida.
