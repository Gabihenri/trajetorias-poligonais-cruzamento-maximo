# M=8 — não atingibilidade do limite angular

**Data:** 11/12/2026  
**Classificação:** teorema de não atingibilidade, condicionado à definição que proíbe sobreposição colinear inclusive entre segmentos consecutivos.

## Enunciado

Nenhuma trajetória admissível de oito segmentos satisfaz
[
a(P)=\frac{\sqrt2}{2}.
]

## Prova

Suponha por contradição que (a(P)=\sqrt2/2). O argumento de empacotamento angular dos quatro índices ímpares e dos quatro pares mostra que, módulo (pi), as direções são necessariamente
[
(\theta_1,\ldots,\theta_8)
=(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4),
]
a menos de rotação e reflexão.

Em particular, (S_1) e (S_2) têm a mesma reta-suporte e compartilham o vértice (P_1). Como a admissibilidade proíbe sobreposição colinear entre segmentos consecutivos, seus interiores são disjuntos. Logo os dois segmentos estão em continuidade na mesma reta: suas partes interiores ocupam lados opostos de (P_1).

Por outro lado, (S_4) é não consecutivo tanto a (S_1) quanto a (S_2), pois (|4-1|=3) e (|4-2|=2). Pela definição de admissibilidade, (S_4) deve cruzar propriamente ambos.

Mas (S_1) e (S_2) têm a mesma reta-suporte. Como a direção de (S_4) difere da direção dessa reta por (pi/4), a reta-suporte de (S_4) intersecta a reta-suporte comum de (S_1,S_2) em um único ponto. Para que (S_4) cruze propriamente (S_1), esse ponto deve estar no interior de (S_1); para cruzar propriamente (S_2), o mesmo ponto teria de estar no interior de (S_2). Isso é impossível, pois os interiores são disjuntos.

Contradição. Portanto a igualdade não é atingida.

## Consequência

Com o limite superior angular
\[
A_8\le\frac{\sqrt2}{2},
\]
a família admissível construída em
\`construcao_limite_A8_raiz2_sobre_2_nao_atingido.md\` prova a cota inferior oposta. Portanto
\[
\boxed{A_8=\frac{\sqrt2}{2}}.
\]
A contradição acima prova que nenhuma trajetória admissível atinge esse valor. Assim, o supremo é exato e não é máximo.

**Hipótese essencial:** a admissibilidade proíbe sobreposição colinear entre segmentos consecutivos. Se a definição do problema for alterada para permitir tal sobreposição, esta prova de não atingibilidade deixa de se aplicar.
