# M=8 — o ponto de colapso pertence aos quatro segmentos-limite

**Classificação:** lema rigoroso sob as hipóteses de compactação e não degenerescência dos quatro segmentos-limite.

## Hipóteses

Considere uma sequência de trajetórias admissíveis quase ótimas, com vértices convergentes após normalização. Suponha que (S_5^\ast,S_6^\ast,S_7^\ast,S_8^\ast) sejam não degenerados. Pela rigidez angular, os suportes de (S_5^\ast,S_6^\ast) são uma mesma reta (V), e os suportes de (S_7^\ast,S_8^\ast) são uma mesma reta (D). As direções de (V,D) são distintas.

Seja (R=V\cap D).

## 1. Limite dos quatro cruzamentos

Em cada trajetória finita, os pares não consecutivos
[
(5,7),\quad(5,8),\quad(6,7),\quad(6,8)
]
têm cruzamentos próprios. Denote esses pontos por (R_{57}^{(n)},R_{58}^{(n)},R_{67}^{(n)},R_{68}^{(n)}).

Como os segmentos e seus extremos convergem, qualquer limite de pontos pertencentes a dois segmentos convergentes pertence à interseção dos segmentos-limite. Além disso, os pontos de cruzamento pertencem aos respectivos suportes, cujos limites são (V,D). Como (V,D) não são paralelos, sua interseção é o único ponto (R). Logo:
[
R_{57}^{(n)},R_{58}^{(n)},R_{67}^{(n)},R_{68}^{(n)}\longrightarrow R.
]

Aplicando a propriedade de fechamento dos segmentos:
[
R\in S_5^\ast\cap S_7^\ast,quad
R\in S_5^\ast\cap S_8^\ast,quad
R\in S_6^\ast\cap S_7^\ast,quad
R\in S_6^\ast\cap S_8^\ast.
]
Portanto:
[
\boxed{R\in S_5^\ast\cap S_6^\ast\cap S_7^\ast\cap S_8^\ast.}
]

## 2. Consequência para os pares consecutivos

Os segmentos (S_5^\ast,S_6^\ast) são colineares e compartilham (P_5^\ast). Como ambos são não degenerados, a interseção deles:
- é apenas (\{P_5^\ast\}), se partem do vértice em semirretas opostas;
- pode ser um intervalo, se partem na mesma semirreta e se sobrepõem.

Como (R) pertence a ambos, necessariamente (R=P_5^\ast) no primeiro caso. No segundo, (R) pode estar no intervalo de sobreposição.

Analogamente, (S_7^\ast,S_8^\ast) compartilham (P_7^\ast), e (R=P_7^\ast) se suas semirretas forem opostas; se forem a mesma semirreta, pode haver intervalo de sobreposição contendo (R).

## 3. Coordenadas sobre L

Escolha (L) como eixo (x), e as direções-limite (V) vertical e (D) de inclinação (-1). Então:
[
V:x=q_A,\qquad D:y=-x+q_B,
]
e
[
R=(q_A,q_B-q_A).
]
Os pontos (Q_A=(q_A,0)) e (Q_B=(q_B,0)) são as interseções dos suportes com (L). Portanto:
[
R\in L\iff q_A=q_B\iff Q_A=Q_B.
]
Assim, se (Q_A\ne Q_B), o ponto de colapso está estritamente fora de (L).

## 4. O que ainda não se pode concluir

A sobreposição de segmentos consecutivos pode surgir apenas no limite, embora seja proibida em cada configuração finita. Portanto, a pertença de (R) aos quatro segmentos-limite não gera contradição automática.

A próxima questão é determinar, usando a cadeia de vértices e os sentidos orientados dos oito vetores, se as sobreposições-limite exigidas podem ocorrer simultaneamente.

## Conclusão

O colapso dos quatro cruzamentos impõe uma incidência geométrica forte:
[
\boxed{R\in S_5^\ast\cap S_6^\ast\cap S_7^\ast\cap S_8^\ast.}
]
Isso força sobreposição dos dois pares consecutivos no limite, ou faz (R) coincidir com os vértices compartilhados correspondentes. É uma restrição necessária para qualquer sequência quase ótima compacta com esses quatro segmentos não degenerados.
