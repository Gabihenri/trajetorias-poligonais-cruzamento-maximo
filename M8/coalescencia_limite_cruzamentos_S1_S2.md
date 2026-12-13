# M8 — coalescência limite dos cruzamentos com S1 e S2

## Proposição

Considere uma sequência de trajetórias admissíveis convergindo vértice a vértice para uma configuração-limite. Suponha que:
- (S_1^*) e (S_2^*) sejam não degenerados;
- suas direções-limite coincidam módulo (pi);
- para algum (j\in\{4,5,6,7,8\}), (S_j^*) seja não degenerado.

Então os pontos-limite dos cruzamentos (S_1^{(n)}\cap S_j^{(n)}) e (S_2^{(n)}\cap S_j^{(n)}) coincidem.

## Demonstração

Como (S_1^*,S_2^*) são não degenerados, têm suportes-limite bem definidos. Eles compartilham o vértice-limite (P_1^*) e têm direções paralelas; portanto, seus suportes coincidem numa reta (L).

Para (j\ge4), os pares ((1,j)) e ((2,j)) são não consecutivos. Em cada trajetória finita, existem pontos de cruzamento próprios
[
X_{1j}^{(n)}\in S_1^{(n)}\cap S_j^{(n)},\qquad
X_{2j}^{(n)}\in S_2^{(n)}\cap S_j^{(n)}.
]
Pela limitação e compactação, extraímos subsequência na qual ambos convergem. Os pontos-limite pertencem simultaneamente a (L) e ao suporte-limite de (S_j^*). Como as direções-limite de (S_j^*) e (L) são distintas no padrão angular de igualdade, essas duas retas se intersectam num único ponto. Logo,
[
X_{1j}^*=X_{2j}^*.
]

## Consequência

Para cada (j=4,\ldots,8) cujo segmento-limite não degenera, os dois cruzamentos finitos distintos com (S_1,S_2) coalescem no mesmo ponto-limite. Assim, o limite pode conter até cinco coalescências desse tipo.

Isso não contradiz a admissibilidade das trajetórias finitas: a distinção dos pontos de cruzamento não é necessariamente uma propriedade fechada sob limites.

## Observações de escopo

- (j=3) não está incluído, pois (S_2,S_3) são consecutivos e não têm cruzamento exigido.
- Se (S_j^*) degenera, não há suporte-limite único e esta prova não se aplica.
- Se (S_1^*) ou (S_2^*) degenera, a reta (L) não fica definida por esse argumento.
- A proposição é uma restrição de incidência, não uma contradição global nem uma prova de inexistência de sequências quase ótimas.
