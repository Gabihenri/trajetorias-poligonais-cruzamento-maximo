# M8 — condição algébrica completa para S3 cruzar Sj

## Contexto

Na parametrização do ramo (S_1^*=\{O\}), para (j=5,6,7,8):
[
H_{3j}=\frac{N_j}{D_j},
]
com
[
D_j=H_3(r_4-r_j)+Vr_j-s_4,
]
[
N_j=H_3Vr_4-H_3s_j-Vs_4+Vs_j.
]
Sob (V>q_j>0), (r_j>0) e (V>H_3), já foi demonstrado:
[
H_3<H_{3j}<V\iff D_j<0.
]
Isso assegura a interioridade na extensão vertical de (S_3), mas não a interioridade no segmento (S_j).

## Lema de intervalo com denominador negativo

Se (D_j<0) e (I_j=(L_j,U_j)), com (L_j<U_j), então
[
\frac{N_j}{D_j}\in(L_j,U_j)
]
se, e somente se,
[
N_j-L_jD_j<0,
qquad
N_j-U_jD_j>0.
]
A prova é direta: como (D_j<0), a desigualdade (N_j/D_j>L_j) equivale a (N_j-L_jD_j<0), enquanto (N_j/D_j<U_j) equivale a (N_j-U_jD_j>0).

## Aplicação aos quatro segmentos

Os intervalos são:
[
I_5=(H_5,H_4),quad
I_6=(H_5,H_6),quad
I_7=(H_7,H_6),quad
I_8=(H_7,H_8).
]
Portanto, além de (D_j<0), as condições são:

- (j=5): (N_5-H_5D_5<0) e (N_5-H_4D_5>0);
- (j=6): (N_6-H_5D_6<0) e (N_6-H_6D_6>0);
- (j=7): (N_7-H_7D_7<0) e (N_7-H_6D_7>0);
- (j=8): (N_8-H_7D_8<0) e (N_8-H_8D_8>0).

Os (H_k) são alturas de vértices compartilhados:
[
H_k=\frac{s_k-s_{k+1}}{r_k-r_{k+1}},
]
quando o denominador é não nulo. Os casos de suportes paralelos ou coincidentes precisam continuar separados.

## Resultado e limites

A verificação de (S_3\cap S_j\ne\varnothing) como cruzamento próprio fica reduzida a três desigualdades estritas por índice (j): (D_j<0) e as duas condições de intervalo acima. Junto com (V>\max q_j), o limite (D_j<0) também fornece os limites superiores para (V) já registrados.

Este lema não prova a viabilidade simultânea dos quatro cruzamentos, nem incorpora os cruzamentos com (S_1,S_2), os seis pares finais, a distinção dos pontos de cruzamento ou a ausência de concorrências triplas. É uma redução algébrica exata para integrar ao sistema completo.
