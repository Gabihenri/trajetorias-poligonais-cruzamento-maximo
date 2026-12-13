# M8 — lema de incidência para cruzamentos sob compactação

## Lema

Sejam (S_i^{(n)}) e (S_j^{(n)}), com (|i-j|\ge2), segmentos de uma sequência de trajetórias normalizadas. Suponha:
1. (S_i^{(n)}\) e (S_j^{(n)}\) cruzam propriamente para todo (n);
2. seus extremos convergem, e os segmentos-limite (S_i^*,S_j^*) são não degenerados.

Então os suportes-limite de (S_i^*,S_j^*) se intersectam. Em particular, se as direções-limite são paralelas, os suportes-limite coincidem.

## Demonstração

Para cada (n), escolha o ponto de cruzamento (X_n\in S_i^{(n)}\cap S_j^{(n)}). Como os extremos das trajetórias normalizadas estão em uma região limitada, (X_n) também está limitado. Extraia subsequência com (X_n\to X^*).

Como os extremos dos segmentos convergem e (X_n) pertence a ambos os segmentos, a passagem ao limite mostra
[
X^*\in S_i^*\cap S_j^*.
]
Como os segmentos-limite são não degenerados, seus suportes são retas bem definidas. Se suas direções são paralelas, duas retas paralelas que possuem ponto comum são a mesma reta.

A conclusão não afirma que o cruzamento-limite seja próprio: (X^*) pode ser extremidade de um ou dos dois segmentos.

## Aplicação ao padrão angular-limite M8

No padrão rígido
[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi,
]
os pares de segmentos com direções-limite iguais são os pares consecutivos ((1,2),(3,4),(5,6),(7,8)). O lema não cria uma nova restrição de incidência para esses pares, pois segmentos consecutivos já compartilham um vértice.

A utilidade do lema é para quaisquer outros pares não consecutivos que, em uma análise de compactação mais geral ou em um padrão angular-limite alternativo, adquiram direções paralelas. Nesses casos, se ambos os segmentos-limite forem não degenerados, os suportes devem coincidir.

## Limite lógico

Se um dos segmentos-limite degenera, o argumento não fornece uma reta-limite para ele. Além disso, a coincidência de suportes de segmentos consecutivos não viola automaticamente a admissibilidade: é preciso verificar os sentidos e se os interiores se sobrepõem. Portanto, este lema é uma ferramenta de classificação, não uma eliminação global de M8.
