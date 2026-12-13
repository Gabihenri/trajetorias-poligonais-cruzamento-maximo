# M8 — Caso A3b: alternância de lados dos vértices em relação à reta de S8

## Hipóteses

Em cada trajetória finita admissível, S4, S5 e S6 cruzam propriamente S8:
- S4∩S8 = X48;
- S5∩S8 = X58;
- S6∩S8 = X68.

Seja d_n uma função afim real cujo conjunto de zeros é a reta suporte de S8 na trajetória n. Cruzamento próprio implica que os extremos de cada segmento estão em semiplanos abertos opostos.

## Alternância de sinais

Temos:
[
d_n(P_3)d_n(P_4)<0,\
d_n(P_4)d_n(P_5)<0,\
d_n(P_5)d_n(P_6)<0.
]

Logo:
[
\operatorname{sgn}d_n(P_3)=\operatorname{sgn}d_n(P_5),
qquad
\operatorname{sgn}d_n(P_4)=\operatorname{sgn}d_n(P_6).
]

Em particular, P3 e P5 ficam no mesmo semiplano aberto determinado pela reta de S8, enquanto P4 e P6 ficam no semiplano oposto.

## Fórmula do parâmetro do cruzamento

Escolha coordenadas ortonormais (τ,d), com a reta suporte de S8 dada por d=0 e τ coordenada ao longo dela. Para um segmento AB com d(A)d(B)<0, o parâmetro afim de interseção, na parametrização A+t(B−A), é:
[
t_{AB}=\frac{d(A)}{d(A)-d(B)}\in(0,1).
]
A coordenada longitudinal do cruzamento é:
[
\tau(X_{AB})=
\frac{d(A)\tau(B)-d(B)\tau(A)}{d(A)-d(B)}.
]

Estas fórmulas aplicam-se a X48, X58 e X68, usando respectivamente os pares (P3,P4), (P4,P5) e (P5,P6).

## O que ainda não se conclui

A alternância de semiplanos não determina, por si só, a ordem de X48, X58 e X68 ao longo de S8. As coordenadas longitudinais dos extremos também intervêm. Não se afirma contradição neste ponto.

A próxima análise deve combinar essas expressões com o cruzamento obrigatório S4∩S6 e com as condições de interioridade dos três cruzamentos em S8.
