# M8 — Caso A3b: não anulação dos determinantes de ordem em S7 e S8

## Hipóteses

Considera-se uma trajetória finita admissível no ramo A3b, em que S7 cruza propriamente S1 e S2, e S8 também cruza propriamente S1 e S2. Não há concorrência de três segmentos.

Notação:
[
u_1=P_1-P_0,\
u_2=P_2-P_1,\
w_7=P_7-P_6,\
r_7=P_1-P_6,\
w_8=P_8-P_7,\
r_8=P_1-P_7.
]

## 1. Não colinearidade de S1 e S2

Se [u1,u2]=0, os suportes de S1 e S2 são colineares. Como S1 e S2 compartilham P1, seus suportes coincidem.

Uma reta que cruza propriamente esse suporte cruza S1 e S2 no mesmo ponto. Se S7 cruza ambos propriamente, isso produz concorrência de S1,S2,S7, proibida. Portanto:
[
[u_1,u_2]\ne0.
]

## 2. Não anulação de [r7,w7]

A identidade já demonstrada é:
[
t_{17}-t_{27}=
\frac{[r_7,w_7][u_1,u_2]}
{[w_7,u_1][w_7,u_2]}.
]
Os denominadores são não nulos pela transversalidade dos cruzamentos próprios. Além disso, t17≠t27: igualdade significaria que S7 cruza S1 e S2 no mesmo ponto, novamente uma concorrência tripla. Como [u1,u2]≠0:
[
[r_7,w_7]\ne0.
]

## 3. Não anulação em S8

Analogamente:
[
t_{18}-t_{28}=
\frac{[r_8,w_8][u_1,u_2]}
{[w_8,u_1][w_8,u_2]},
]
e os cruzamentos próprios distintos sobre S8 implicam:
[
[r_8,w_8]\ne0.
]

## 4. Limite

No limite A3b, r7*,w7* são colineares, e r8*,w8* também são colineares, porque P1* pertence aos suportes-limite comuns. Portanto:
[
[r_7,w_7]\to0,qquad [r_8,w_8]\to0.
]
Também [u1,u2] tende a zero porque as direções-limite de S1 e S2 coincidem. Os determinantes são não nulos em cada trajetória finita, mas desaparecem no limite.

## Conclusão

As diferenças t17−t27 e t18−t28 são estritamente não nulas em cada trajetória finita. Suas ordens são determinadas por sinais de determinantes que se anulam no limite. A não anulação não fixa o sinal assintótico; para avançar será necessário comparar as taxas de desaparecimento ou usar as restrições de interioridade dos demais cruzamentos.
