# M8 — obstrucao exata do ramo angular S7/S8 pelo segmento S6

## Resultado

Considere o ramo parametrizado por
[
v_6=(-A,-B),\qquad v_7=(m,-tm),\qquad v_8=(r,-kr),
]
com (A,B,m,t,k,r>0). A semirreta que parte de (P_7) na direcao de (v_8) nao pode cruzar propriamente (S_6). Portanto, este ramo nao pode produzir uma trajetoria admissivel M8.

## Prova

Os extremos de (S_6), vistos a partir de (P_7), sao
[
x_6=P_5-P_7=-v_6-v_7=(A-m,B+tm),
]
[
y_6=P_6-P_7=-v_7=(-m,tm).
]
A direcao da semirreta e (w=(1,-k)).

Os determinantes sao:
[
D=[x_6,y_6]=m(At+B)>0,
]
[
U=[x_6,w]=m(k-t)-kA-B,
]
[
V=[w,y_6]=m(t-k).
]

Para o raio de direcao w atravessar o interior do segmento [x6,y6], e necessario e suficiente, dado D>0, que
[
U>0,qquad V>0.
]
Mas V>0 implica t>k. Consequentemente,
[
U=m(k-t)-kA-B<0,
]
pois m>0, k-t<0 e kA+B>0. Contradicao.

Logo nao existe tal direcao de raio para nenhum conjunto de parametros positivos A,B,m,t,k.

## Alcance

A obstrucao e exata e nao depende de aproximacao assintotica, nem de normalizacao dos comprimentos. Elimina integralmente o ramo de sinais:
[
v_6=(-A,-B),quad v_7=(m,-tm),quad v_8=(r,-kr),
]
com todos os escalares positivos.

O resultado nao elimina outros cones/sinais possiveis para v7 e v8. A proxima etapa deve revisar a classificacao dos sinais dos vetores v7 e v8 e identificar quais ramos ainda podem permitir que a semirreta a partir de P7 atravesse S6, sem reintroduzir normalizacoes individuais proibidas.

## Correcao metodologica

A reducao por cones de visibilidade foi util: a obstrucao surge apenas do setor angular de S6 visto de P7. Assim, nao e necessario resolver as condicoes dos outros cinco segmentos neste ramo.
