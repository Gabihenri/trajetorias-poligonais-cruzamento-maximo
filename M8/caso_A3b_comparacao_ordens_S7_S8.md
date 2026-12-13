# M8 — Caso A3b: comparação corrigida das ordens sobre S7 e S8

## Correção necessária

A comparação anterior herdou uma fórmula incorreta para S7 e também usou um mesmo vetor de referência para S1 e S2. Cada segmento inicial deve ser ancorado no seu próprio ponto inicial. As fatorações anteriores por [u1,u2] e a razão de sinais delas derivada são inválidas e ficam revogadas.

## Notação

[
u_1=P_1-P_0,\quad u_2=P_2-P_1,\
w_7=P_7-P_6,\quad a_7=P_0-P_6,\
w_8=P_8-P_7,\quad a_8=P_0-P_7.
]
Use [a,b]=a_xb_y−a_yb_x.

## Fórmulas corretas em S7

[
t_{17}=\frac{[a_7,u_1]}{[w_7,u_1]},\qquad
t_{27}=\frac{[a_7+u_1,u_2]}{[w_7,u_2]}.
]
Logo:
[
\Delta_7:=t_{17}-t_{27}
=
\frac{[a_7,u_1][w_7,u_2]
-[a_7+u_1,u_2][w_7,u_1]}
{[w_7,u_1][w_7,u_2]}.
]

## Fórmulas corretas em S8

[
t_{18}=\frac{[a_8,u_1]}{[w_8,u_1]},\qquad
t_{28}=\frac{[a_8+u_1,u_2]}{[w_8,u_2]}.
]
Logo:
[
\Delta_8:=t_{18}-t_{28}
=
\frac{[a_8,u_1][w_8,u_2]
-[a_8+u_1,u_2][w_8,u_1]}
{[w_8,u_1][w_8,u_2]}.
]

## O que se pode concluir

A ordem sobre cada segmento final é dada pelo sinal de Δ7 ou Δ8, respectivamente. Não há cancelamento comum geral por [u1,u2]. Portanto, a razão Δ8/Δ7 não se reduz à expressão de determinantes apresentada na versão anterior.

Os sinais de Δ7 e Δ8 precisam ser analisados a partir das coordenadas completas dos vértices ou de uma parametrização assintótica que preserve os pontos iniciais distintos P0 e P1. A configuração-limite, isoladamente, não determina esses sinais.

## Classificação

Estas são as fórmulas corretas. A comparação simplificada anterior fica revogada. Não há conclusão provada de que as ordens em S7 e S8 coincidam ou sejam opostas.
