# M=8 — ramo S5*=0: o cruzamento (3,7) força P4* em S3*

**Classificação:** lema condicional rigoroso.

## Hipóteses

Considere uma sequência admissível quase ótima com vértices convergentes após normalização. Suponha:
- (S_5^\ast=\{P_4^\ast\}), isto é, (P_4^\ast=P_5^\ast);
- (S_3^\ast,S_4^\ast,S_7^\ast) não degenerados;
- a rigidez angular-limite: (S_3^\ast,S_4^\ast) têm direção (\pi/4), e (S_7^\ast) tem direção (3\pi/4) módulo (\pi).

Do lema do ramo (S_5^\ast=0), temos (P_4^\ast\in S_7^\ast).

## 1. Coincidência dos suportes de S3* e S4*

Como (S_3^\ast,S_4^\ast) são não degenerados, têm direções paralelas e compartilham (P_3^\ast), suas retas-suporte coincidem. Denote essa reta por (H).

Como (P_4^\ast\in S_7^\ast) e (P_4^\ast=P_5^\ast) é a extremidade de (S_4^\ast), também (P_4^\ast\in H).

As direções de (H) e do suporte de (S_7^\ast) são distintas. Portanto, essas retas se intersectam unicamente em (P_4^\ast).

## 2. Cruzamento obrigatório (3,7)

Em cada trajetória finita, (S_3^{(n)}) e (S_7^{(n)}) são não consecutivos e cruzam propriamente. Seus pontos de cruzamento pertencem aos segmentos fechados correspondentes. Pela convergência dos segmentos, qualquer limite desses pontos pertence a (S_3^\ast\cap S_7^\ast).

Como os suportes-limite se encontram unicamente em (P_4^\ast), o ponto de cruzamento converge para (P_4^\ast). Logo:
[
\boxed{P_4^\ast\in S_3^\ast.}
]

## 3. Consequência para S3* e S4*

Os segmentos (S_3^\ast=[P_2^\ast,P_3^\ast]) e (S_4^\ast=[P_3^\ast,P_4^\ast]) compartilham (P_3^\ast). Se (S_4^\ast) é não degenerado, (P_4^\ast\ne P_3^\ast). Como (P_4^\ast\in S_3^\ast), segue que:
[
[P_3^\ast,P_4^\ast]\subseteq S_3^\ast\cap S_4^\ast,
]
isto é, há sobreposição de comprimento positivo no limite.

Isso não contradiz a admissibilidade finita, pois segmentos consecutivos podem aproximar-se de colinearidade e sobreposição sem se sobrepor em cada configuração da sequência.

## Conclusão e ressalvas

No ramo (S_5^\ast=0), se (S_3^\ast,S_4^\ast,S_7^\ast) forem não degenerados, o cruzamento obrigatório (3,7) força (P_4^\ast\in S_3^\ast), e portanto sobreposição positiva de (S_3^\ast,S_4^\ast).

Não se obtém ainda contradição. Os subcasos em que (S_3^\ast) ou (S_4^\ast) degeneram permanecem separados.
