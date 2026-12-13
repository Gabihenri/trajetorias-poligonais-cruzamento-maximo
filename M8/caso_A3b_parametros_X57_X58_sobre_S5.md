# M8 — Caso A3b: parâmetros de X57 e X58 sobre S5

## Parametrização

Em cada trajetória finita, escreva:
[
P(t)=P_4+t(P_5-P_4),\quad 0\le t\le1.
]
Como S5 cruza propriamente S7 e S8, existem parâmetros t7,t8∈(0,1) correspondentes a X57 e X58.

Escolha funções afins não nulas f7,f8 cujos conjuntos de zeros sejam, respectivamente, as retas suporte de S7 e S8. Defina:
[
a_j=f_j(P_4),\quad b_j=f_j(P_5),\quad j=7,8.
]
Cruzamento próprio equivale a:
[
a_jb_j<0.
]
A equação f_j(P(t_j))=0 dá:
[
\boxed{t_j=\frac{a_j}{a_j-b_j}}.
]

## Distinção e ordem

A ausência de concorrência tripla S5,S7,S8 implica t7≠t8. Subtraindo:
[
t_7-t_8=
\frac{a_8b_7-a_7b_8}{(a_7-b_7)(a_8-b_8)}.
]
Como a7b7<0 e a8b8<0, o denominador é não nulo. Portanto:
[
\boxed{a_8b_7-a_7b_8\ne0.}
]
O sinal dessa expressão determina qual dos cruzamentos ocorre primeiro ao percorrer S5 de P4 para P5.

## Limite degenerado

No Caso A3b, P4*,P5*→Q e S5*={Q}. Os dois pontos X57 e X58 também convergem a Q. Isso não implica t7−t8→0: os parâmetros são razões de distâncias na escala do segmento que encolhe, e podem convergir a valores distintos em [0,1].

A admissibilidade em cada n exige apenas t7≠t8; sem estimativas adicionais, não há separação uniforme entre os parâmetros nem ordem limite fixa. Por subsequência, a ordem pode ser fixada (t7<t8 ou t8<t7), mas nenhuma das duas é excluída pelas incidências-limite já conhecidas.

## Conclusão

A fórmula dá uma condição algébrica exata para a distinção dos cruzamentos X57 e X58. Ainda não fornece contradição. O próximo passo é relacionar os sinais de f7(P4), f7(P5), f8(P4), f8(P5) com a posição de X48,X58,X68 na reta de S8 e com a ordem extrema de X58 demonstrada anteriormente.
