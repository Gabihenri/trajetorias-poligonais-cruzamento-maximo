# M8 — Caso A: parâmetros de interseção em função dos vértices

## Notação

Para cada segmento, seja
[
v_i=P_i-P_{i-1},\qquad w=P_8-P_7.
]
Use o determinante planar [a,b]=a_xb_y-a_yb_x.

Para i=4,5,6, a interseção dos suportes de S_i e S_8 é representada por
[
P_7+t_iw=P_{i-1}+u_iv_i.
]

## Fórmulas exatas

Tomando determinantes com v_i e com w, obtemos
[
oxed{t_i=\frac{[P_{i-1}-P_7,v_i]}{[w,v_i]}}
]
e
[
oxed{u_i=\frac{[P_7-P_{i-1},w]}{[v_i,w]}}.
]
Os denominadores são não nulos para n suficientemente grande, pois as direções-limite de S4,S5,S6 são distintas da direção-limite de S8.

O cruzamento é próprio exatamente quando
[
0<t_i<1,\qquad 0<u_i<1.
]
A distinção entre X48,X58,X68 equivale a t4,t5,t6 serem dois a dois distintos.

## Seis ordens

Em cada trajetória, os três parâmetros t4,t5,t6 são distintos. Extraindo subsequência, uma das seis ordens estritas fica fixa:
[
t_4<t_5<t_6,quad t_4<t_6<t_5,quad
t_5<t_4<t_6,quad t_5<t_6<t_4,quad
t_6<t_4<t_5,quad t_6<t_5<t_4.
]
As condições 0<u_i<1 e 0<t_i<1 devem ser mantidas simultaneamente.

## Vantagem da parametrização

As fórmulas usam apenas os vértices P_{i-1},P_i,P_7,P_8. Portanto, incorporam a estrutura poligonal e dispensam interceptos independentes das retas. Elas permitem substituir diretamente as condições de cruzamento pelas coordenadas dos vértices e estudar as taxas de aproximação a P1*.

## Limite atual

As fórmulas são identidades algébricas, mas ainda não eliminam nenhuma das seis ordens. Para obter uma obstrução, é necessário inserir as relações entre vértices consecutivos e as condições dos outros cruzamentos, especialmente X46, X47, X57 e X68.
