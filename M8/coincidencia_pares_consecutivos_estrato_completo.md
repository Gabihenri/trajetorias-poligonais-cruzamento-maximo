# M8 — coincidencia de pares consecutivos no estrato completo

## 1. Hipoteses

Considere uma sequencia quase otima normalizada no estrato completo:
[
v_i^{(n)}\to v_i^*\ne0,\qquad i=1,\ldots,8.
]
No padrao angular candidato, os quatro grupos de direcoes-limite sao distintos entre si, e cada bloco consecutivo de dois segmentos tem direcao comum.

A analise intervalar anterior demonstrou:
[
p=r=s,
]
na normalizacao (L_H:y=0), (L_Q:y=x-p), (L_K:x=r), (L_R:y=-x+s). Denote por (O=(p,0)) o ponto comum das quatro retas.

As incidencias obrigatorias entre os blocos mostram que (O) pertence a todos os oito segmentos-limite.

## 2. Coincidencia de S3 e S4

Como (P_2^*=P_4^*=O), e (P_3^*) e o vertice compartilhado:
[
S_3^*=[P_2^*,P_3^*]=[O,P_3^*],
]
[
S_4^*=[P_3^*,P_4^*]=[P_3^*,O].
]
Portanto:
[
\boxed{S_3^*=S_4^*.}
]
A hipotese de estrato completo garante (v_3^*,v_4^*\ne0), logo (P_3^*\ne O).

## 3. Coincidencia de S5 e S6

Do mesmo modo, (P_4^*=P_6^*=O):
[
S_5^*=[O,P_5^*],\quad
S_6^*=[P_5^*,O],
]
e portanto:
[
\boxed{S_5^*=S_6^*.}
]
Tambem (P_5^*\ne O), pois os vetores-limite sao nao nulos.

## 4. Alcance

As coincidencias sao conclusoes sobre os segmentos-limite, nao sobre os membros da sequencia. Em cada trajetoria admissivel, os pares consecutivos podem ser distintos, com direcoes separadas por um pequeno angulo. O resultado nao contradiz a admissibilidade, pois a sobreposicao aparece apenas no limite.

Nao se conclui, sem analise adicional, que (S_1^*=S_2^*) ou (S_7^*=S_8^*). A informacao disponivel para esses blocos e a inclusao de (O) nos dois segmentos; seus outros extremos nao foram identificados como coincidentes.

## 5. Proximo passo

Estudar a perturbacao de dois pares de segmentos que, no limite, percorrem o mesmo segmento em sentidos opostos:
[
S_3^{(n)}\to[O,P_3^*],\quad
S_4^{(n)}\to[P_3^*,O],
]
[
S_5^{(n)}\to[O,P_5^*],\quad
S_6^{(n)}\to[P_5^*,O].
]
As condicoes de cruzamento proprio para os pares nao consecutivos devem ser escritas em parametros afins ao longo desses segmentos. A primeira meta e encontrar uma contradicao de ordem entre as intersecoes de (S_3,S_4) com (S_5,S_6), ou identificar exatamente qual escala de perturbacao ainda permite evita-la.
