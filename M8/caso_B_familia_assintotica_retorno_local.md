# M8 — Caso B: família assintótica compatível com o retorno central local

## Objetivo

Testar se as três interseções (S_3\times S_5), (S_3\times S_6), (S_4\times S_6) continuam possíveis quando:
- (S_3,S_4) tendem à mesma direção projetiva, com orientações opostas;
- (S_5,S_6) tendem à direção vertical, também com orientações opostas;
- (P_6-P_4\to0), como exige o retorno central.

A construção abaixo mostra que essas condições locais são simultaneamente compatíveis.

## Família explícita

Para (0<t<1/10), tome:
[
u=(1,0),\quad e=(-\tfrac12,-t),\quad
v=(0,1),\quad w=(t,-1-t).
]
Escolha (P_2=(0,0)), de modo que:
[
P_3=u,quad P_4=u+e,quad
P_5=u+e+v,quad P_6=u+e+v+w.
]

Temos:
[
P_4=(\tfrac12,-t),quad
P_6=(\tfrac12+t,-2t),
]
logo:
[
P_6-P_4=(t,-t)\to(0,0).
]
Além disso, (e) é antiparalelo a (u) no limite, e (w) é antiparalelo a (v) no limite.

## Parâmetros dos três cruzamentos

Os determinantes relevantes são:
[
[u,v]=1,quad [u,e]=-t,quad [e,v]=-\tfrac12,
]
[
[u,w]=-1-t,quad
[e,w]=\tfrac12(1+t)+t^2.
]
As fórmulas exatas fornecem:
[
(\lambda_{35},\mu_{35})=(\tfrac12,t),
]
[
\lambda_{36}=\frac{\tfrac12(1+t)+t^2-t}{1+t}
=\frac{\tfrac12-\tfrac12t+t^2}{1+t},
quad
\nu_{36}=\frac{1-t}{1+t},
]
[
\alpha_{46}
=\frac{\tfrac12(1+t)+t^2-t}
{\tfrac12(1+t)+t^2},
quad
\nu_{46}
=\frac{\tfrac12}
{\tfrac12(1+t)+t^2}.
]

Para (0<t<1/10), todos esses parâmetros pertencem estritamente a ((0,1)). Portanto, os três cruzamentos são próprios em toda a família.

## Limite

Quando (t\to0^+):
[
u\to(1,0),quad e\to(-\tfrac12,0),
]
[
v\to(0,1),quad w\to(0,-1).
]
Assim:
[
S_4^*\subset S_3^*,quad
S_5^*=S_6^*,quad P_4^*=P_6^*.
]
A família realiza precisamente as relações locais do retorno central já deduzidas, sem violar os três cruzamentos considerados.

## Limite lógico

Isto não constrói uma trajetória admissível de oito segmentos. Não foram ainda escolhidos (S_1,S_2,S_7,S_8), nem verificados os demais pares não consecutivos, a distinção dos pontos de cruzamento e a ausência de concorrências triplas.

O resultado é, porém, decisivo para a estratégia: nenhuma contradição pode ser obtida apenas das três incidências (35,36,46) combinadas com as relações locais (P_4=P_6), (S_4\subset S_3), (S_5=S_6) no limite. É necessário usar restrições globais adicionais, em particular os cruzamentos envolvendo (S_7,S_8) e os segmentos iniciais.
