# M8 — correcao: nao normalizar independentemente v7 e v8

## Erro metodologico identificado

O arquivo `M8/sistema_conjunto_quatro_triplas_nao_concorrencia.md` sugere como proximo passo "normalizar a escala de (v7,v8)" e afirma que as condicoes seriam invariantes a escala positiva individual de cada vetor. Essa afirmacao e falsa para segmentos de uma trajetoria poligonal.

Embora a direcao de (v_7) nao mude sob (v_7\mapsto c v_7), o ponto (P_7), que e a origem de (S_8), muda. Isso altera (R_{18}), (R_{48}), os parametros dos cruzamentos com (S_8) e as condicoes de interioridade. Analogamente, escalar (v_8) altera seu extremo e os parametros de intersecao. Portanto nao ha invariancia individual.

A unica normalizacao de escala universal segura e a escala global comum:
[
(v_1,\ldots,v_8)\mapsto c(v_1,\ldots,v_8),\quad c>0,
]
que preserva toda a geometria e todos os parametros afins.

## Reducao angular de sinais para S8

No ramo quase otimo, escreva:
[
v_7=(m,-tm),\quad v_8=(r,-kr),\quad m,r,t,k>0,
quad t,k\to1.
]
Aqui m e r sao comprimentos reais relativos, nao podem ser normalizados separadamente.

Como (q=-L), temos:
[
D_{18}=ps-qr=r(L-pk).
]
Como (L/p\to0) e (k\to1), eventualmente (D_{18}<0).

Tambem:
[
D_{48}=br-as=r(b+ak)>0.
]

A interioridade dos cruzamentos (1,8) e (4,8) implica, portanto:
[
D_{18}<L_{18}<0,\
D_{18}<H_{18}<0,
]
[
0<G_{48}<D_{48},\
0<K_{48}<D_{48}.
]

Com (v_7=(m,-tm)), o numerador de beta48 simplifica para:
[
K_{48}=a+bA-aB-m(at+b).
]
Logo:
[
\boxed{
0<a+bA-aB-m(at+b)<r(b+ak).
}
]
Em particular:
[
\boxed{
m<\frac{a+bA-aB}{at+b},
}
]
e necessariamente (a+bA-aB>0).

Esta e uma condicao necessaria de S8 acoplada ao comprimento real m de S7. Nao permite normalizar m ou r independentemente.

## Estado

A correcao remove a recomendacao invalida de normalizacao individual. A desigualdade para (K_{48}) e uma nova restricao necessaria exata no ramo angular (m,r>0), (n,s<0). Ainda faltam as demais condicoes de S8 e as exclusoes de concorrencia tripla.
