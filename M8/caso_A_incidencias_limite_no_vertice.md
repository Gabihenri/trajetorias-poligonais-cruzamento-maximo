# M8 — Caso A: incidências que convergem ao vértice P1*

## Normalização limite

No caso em que S1* e S2* são não degenerados e têm a mesma orientação, podemos escolher coordenadas ao longo da reta comum L:
[
P_0^*=(0,0),\quad P_1^*=(a,0),\quad P_2^*=(a+b,0),\qquad a,b>0.
]
Assim,
[
S_1^*=[0,a]\times\{0\},\qquad
S_2^*=[a,a+b]\times\{0\}.
]
Sua interseção é somente P1*.

## Lema de incidência no vértice

Para j=4,...,8, suponha que S_j* seja não degenerado e que os cruzamentos próprios S1^(n)∩S_j^(n) e S2^(n)∩S_j^(n) existam em cada n. Então
[
P_1^*\in S_j^*.
]

### Prova

Pela compactação dos pontos de cruzamento, qualquer subsequência convergente dos cruzamentos com S1 tem limite em S1*∩S_j*. Analogamente, os limites dos cruzamentos com S2 pertencem a S2*∩S_j*. Como S1*∩S2*={P1*}, e os suportes de S_j* e L têm direções distintas no padrão angular-limite, cada interseção de suportes é única. Portanto, ambos os pontos-limite são P1*, e P1* pertence a S_j*.

## O que não se pode concluir

O lema não implica que S_j* seja degenerado. Um segmento-limite não degenerado pode atravessar P1*; os cruzamentos finitos com S1^(n) e S2^(n) podem aproximar-se do vértice por lados diferentes.

Também não se pode aplicar diretamente a proibição de concorrência tripla: ela vale para cada configuração finita, enquanto várias interseções podem coalescer no limite.

## Consequência para a investigação

No Caso A, qualquer sequência quase ótima com S1*, S2* não degenerados exige que todos os S_j* não degenerados, j=4,...,8, passem por P1*. O próximo teste deve usar as posições orientadas dos extremos de cada S_j^(n) em relação à pequena dobra entre S1^(n) e S2^(n), e não apenas as incidências da configuração-limite.

## Compatibilidade com o ramo anterior

A parametrização anterior u=(U,0), v=(-V cos(delta), V sin(delta)) aproxima orientações opostas e, portanto, pertence ao Caso B. A obstrução analítica S3-S5 obtida naquela parametrização não exclui o Caso A.