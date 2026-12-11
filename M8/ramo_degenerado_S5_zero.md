# M=8 — ramo degenerado S5*=0

**Classificação:** consequência necessária, sem contradição ainda, sob as hipóteses explicitadas abaixo.

## Hipóteses

Considere uma sequência admissível quase ótima com vértices convergentes após normalização. Suponha:
[
S_5^\ast=\{P_4^\ast\},\qquad
S_6^\ast,S_7^\ast,S_8^\ast\text{ não degenerados}.
]
A rigidez angular dá direções-limite verticais para (S_5,S_6) e paralelas de inclinação (-1) para (S_7,S_8). Como (S_7^\ast,S_8^\ast) são não degenerados, paralelos e compartilham (P_7^\ast), seus suportes coincidem.

## 1. Incidência de P4* com S7* e S8*

Em cada trajetória finita, os pares (5,7) e (5,8) cruzam propriamente. Os pontos de cruzamento pertencem a (S_5^{(n)}), que converge ao singleton ({P_4^\ast}). Portanto ambos os pontos de cruzamento convergem a (P_4^\ast). Pela convergência dos segmentos:
[
\boxed{P_4^\ast\in S_7^\ast\cap S_8^\ast.}
]

Como (P_7^\ast) é o vértice compartilhado por (S_7^\ast,S_8^\ast), também pertence aos dois segmentos. Logo:
[
[P_4^\ast,P_7^\ast]\subseteq S_7^\ast\cap S_8^\ast.
]

Se (P_4^\ast\ne P_7^\ast), há sobreposição de comprimento positivo. Se (P_4^\ast=P_7^\ast), a conclusão reduz-se à incidência no vértice compartilhado.

## 2. Compatibilidade com S6*

Como (P_5^\ast=P_4^\ast), o segmento (S_6^\ast=[P_5^\ast,P_6^\ast]) parte de (P_4^\ast). O par (6,8) é não consecutivo e cruza em cada configuração finita. Seu ponto de cruzamento tem limite na interseção de (S_6^\ast) e (S_8^\ast). As retas-suporte-limite de direções vertical e inclinação (-1) se encontram unicamente em (P_4^\ast). Portanto o cruzamento limite é (P_4^\ast), compatível com o fato de este ser uma extremidade de (S_6^\ast) e pertencer a (S_8^\ast).

O par (4,6) também pode ter seu cruzamento convergindo a (P_4^\ast), pois (P_4^\ast) é extremidade de (S_4^\ast) e (S_6^\ast).

## 3. Resultado do ramo

As condições necessárias obtidas são:
[
P_4^\ast=P_5^\ast\in S_7^\ast\cap S_8^\ast,
\qquad
P_7^\ast\in S_7^\ast\cap S_8^\ast.
]
Assim, os dois segmentos diagonais finais contêm o segmento ([P_4^\ast,P_7^\ast]).

Não há contradição se (P_4^\ast=P_7^\ast), nem se (P_4^\ast\ne P_7^\ast): no segundo caso, a sobreposição aparece somente no limite e pode ser compatível com configurações finitas sem sobreposição.

## 4. Limite lógico

Este ramo não exclui (S_5^\ast=0). Ele reduz o caso a uma incidência forte entre os segmentos (S_7^\ast,S_8^\ast) e o ponto (P_4^\ast). Ainda é necessário examinar os cruzamentos envolvendo (S_3,S_4,S_6,S_7,S_8), além dos ramos em que algum de (S_6,S_7,S_8) também degenera.
