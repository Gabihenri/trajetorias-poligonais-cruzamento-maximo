# Correção — M8 Caso B: realização vetorial do sistema local

## Motivo

O exemplo numérico registrado em `caso_B_identidade_Plucker_viabilidade_local.md` continha um erro aritmético: para
[
B_0=C_0=\tfrac12,\quad D_0=1,\quad F_0=\tfrac1{10},
]
a identidade de Plücker dá
[
e_0=B_0F_0+D_0C_0
=\tfrac1{20}+\tfrac12
=\boxed{\tfrac{11}{20}},
]
e não (3/4).

A conclusão de viabilidade local permanece correta, mas os parâmetros anteriormente listados precisam ser corrigidos.

## Realização explícita por vetores

Tome:
[
u=(1,0),\quad e=(-\tfrac12,-\tfrac12),\quad
v=(0,1),\quad w=(\tfrac1{10},-1).
]
Então:
[
[u,v]=1,quad [u,e]=-\tfrac12,quad [e,v]=-\tfrac12,
]
[
[u,w]=-1,quad [e,w]=\tfrac{11}{20},quad
[v,w]=-\tfrac1{10}.
]
Todos os seis determinantes satisfazem exatamente a identidade:
[
[u,e][v,w]-[u,v][e,w]+[u,w][e,v]=0.
]

## Parâmetros corrigidos

Aplicando as fórmulas exatas:
[
(\lambda_{35},\mu_{35})=(\tfrac12,\tfrac12),
]
[
(\lambda_{36},\nu_{36})=(\tfrac9{20},\tfrac12),
]
[
(\alpha_{46},\nu_{46})=(\tfrac9{11},\tfrac{10}{11}).
]
Todos pertencem estritamente a ((0,1)).

## O que isso prova — e o que não prova

Isso fornece uma realização por vetores efetivos das três interseções próprias (S_3\times S_5), (S_3\times S_6) e (S_4\times S_6), simultaneamente. Portanto, a viabilidade não é apenas formal no espaço de seis determinantes.

Não é uma trajetória completa M8: ainda não incorpora os vetores seguintes, as incidências com (S_7,S_8), as restrições de direções de todos os pares não consecutivos nem a condição de ausência de concorrências múltiplas.

A estratégia correta continua sendo testar a compatibilidade global das três interseções com as incidências finais.
