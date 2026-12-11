# M=8 — sobreposição positiva obrigatória nos dois pares consecutivos

**Classificação:** lema rigoroso sob as hipóteses de compactação, rigidez angular e não degenerescência de (S_5^\ast,S_6^\ast,S_7^\ast,S_8^\ast).

## Hipóteses e coordenadas

Na configuração-limite, escolha (L) como eixo horizontal. As direções são, após rotação/reflexão:
[
S_5^\ast,S_6^\ast:\ (0,1),\qquad
S_7^\ast,S_8^\ast:\ (-1,1).
]
Escreva (P_4^\ast=(x_4,y_4)) e os vetores orientados:
[
v_5=(0,e),\quad v_6=(0,f),\quad
v_7=(-g,g),\quad v_8=(-h,h),
]
com (e,f,g,h\ne0). Então:
[
P_5^\ast=(x_4,y_4+e),\quad
P_6^\ast=(x_4,y_4+e+f),\quad
P_7^\ast=(x_4-g,y_4+e+f+g).
]

Seja (R) o ponto comum aos quatro segmentos-limite, estabelecido no lema anterior. A reta-suporte de (S_5^\ast,S_6^\ast) é vertical (x=x_4). A reta-suporte de (S_7^\ast,S_8^\ast) passa por (P_6^\ast) e tem inclinação (-1). Logo:
[
R=(x_4, y_4+e+f).
]

## 1. O par S5, S6 tem sobreposição positiva

Os segmentos (S_5^\ast,S_6^\ast) são colineares, não degenerados e compartilham (P_5^\ast). Se não tivessem sobreposição de comprimento positivo, sua interseção seria somente ({P_5^\ast}). Como (R) pertence a ambos, teríamos (R=P_5^\ast).

Comparando as coordenadas verticais:
[
y_4+e+f=y_4+e\quad\Longrightarrow\quad f=0,
]
contradizendo a não degenerescência de (S_6^\ast). Portanto:
[
\boxed{\operatorname{length}(S_5^\ast\cap S_6^\ast)>0.}
]
Em particular, os vetores orientados (v_5,v_6) apontam para a mesma semirreta vertical (isto é, (ef>0)).

## 2. O par S7, S8 tem sobreposição positiva

Os segmentos (S_7^\ast,S_8^\ast) são colineares, não degenerados e compartilham (P_7^\ast). Se não tivessem sobreposição positiva, sua interseção seria somente ({P_7^\ast}), portanto (R=P_7^\ast).

Mas a coordenada horizontal de (R) é (x_4), enquanto:
[
P_{7,x}^\ast=x_4-g.
]
A igualdade exigiria (g=0), contradizendo a não degenerescência de (S_7^\ast). Logo:
[
\boxed{\operatorname{length}(S_7^\ast\cap S_8^\ast)>0.}
]
Consequentemente, (v_7,v_8) apontam para a mesma semirreta de direção ((-1,1)), ou seja, (gh>0).

## 3. Conclusão e alcance

As duas sobreposições são obrigatórias simultaneamente:
[
\boxed{ef>0\quad\text{e}\quad gh>0.}
]

Isso mostra que, em qualquer sequência quase ótima compacta que satisfaça as hipóteses, os pares consecutivos (S_5,S_6) e (S_7,S_8) precisam aproximar uma configuração em que cada par percorre a mesma reta no mesmo sentido, gerando sobreposição no limite.

Não é contradição com admissibilidade finita: os ângulos entre segmentos consecutivos podem ser não nulos em cada trajetória e tender a zero, enquanto a sobreposição surge apenas na configuração-limite.

O lema não cobre casos em que algum dos quatro segmentos-limite degenera. Esses casos permanecem separados e precisam ser tratados para fechar uma prova global de não atingibilidade do limite superior.
