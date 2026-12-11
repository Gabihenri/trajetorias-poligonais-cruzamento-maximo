# M=8 — exclusão do caso em que S5*, S6*, S7*, S8* são todos não degenerados

**Classificação:** contradição rigorosa sob as hipóteses de uma sequência quase ótima compacta e dos lemas de coalescência anteriores.

## Hipóteses

Suponha uma sequência de trajetórias admissíveis quase ótimas com vértices convergentes após normalização. Pela rigidez angular, as direções-limite são, módulo (pi):
[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4).
]
Suponha, para obter contradição, que (S_5^\ast,S_6^\ast,S_7^\ast,S_8^\ast) sejam não degenerados.

Os lemas anteriores demonstram que os pares consecutivos (S_5^\ast,S_6^\ast) e (S_7^\ast,S_8^\ast) têm sobreposição de comprimento positivo. Em particular, os vetores orientados de cada par apontam para a mesma semirreta.

## Contradição usando o par obrigatório (4,6)

Escolha coordenadas em que (S_4^\ast) tenha direção ((1,1)) e (S_5^\ast,S_6^\ast) sejam verticais. Escreva:
[
P_4^\ast=(x_4,y_4),\quad
v_5=(0,e),\quad v_6=(0,f),
]
com (e,f\ne0) e (ef>0).

Então:
[
P_5^\ast=(x_4,y_4+e),\qquad
P_6^\ast=(x_4,y_4+e+f).
]

A reta-suporte de (S_4^\ast) passa por (P_4^\ast) e tem direção ((1,1)). A reta vertical-suporte de (S_6^\ast) tem equação (x=x_4). A interseção dessas duas retas é unicamente:
[
P_4^\ast=(x_4,y_4).
]

Como (e,f) têm o mesmo sinal e são não nulos, o intervalo vertical do segmento (S_6^\ast=[P_5^\ast,P_6^\ast]) não contém (y_4). Logo:
[
S_4^\ast\cap S_6^\ast=\varnothing.
]

Entretanto, os índices 4 e 6 diferem por 2. Pela admissibilidade, (S_4^{(n)}) e (S_6^{(n)}) cruzam propriamente para todo (n). Os pontos de cruzamento pertencem a segmentos convergentes e, portanto, qualquer ponto-limite desses cruzamentos deve pertencer a (S_4^\ast\cap S_6^\ast), que é vazio. Contradição.

## Conclusão

Não existe sequência quase ótima compacta com todos os quatro segmentos-limite (S_5^\ast,S_6^\ast,S_7^\ast,S_8^\ast) não degenerados.

Assim, qualquer sequência que se aproxime do limite angular superior \(\sqrt2/2\), caso exista após normalização e extração de subsequência convergente, deve ter pelo menos um segmento degenerado entre esses quatro no limite.

**Importante:** isto não exclui sequências quase ótimas em que algum desses segmentos degenera. Esse caso é agora o principal ramo a investigar; o limite superior \(A_8\le\sqrt2/2\) continua sem decisão quanto à igualdade.
