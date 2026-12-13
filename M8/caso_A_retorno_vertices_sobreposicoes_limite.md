# M8 — Caso A: retorno de vértices e sobreposições no limite

## Hipóteses

Assuma uma sequência quase ótima para M=8 cujo padrão angular converge, após normalização, para
[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi.
]
Assuma ainda o Caso A: S1* e S2* são não degenerados e têm a mesma orientação. Pelo lema de incidência, P1* pertence a cada S_j* não degenerado, j=4,...,8.

Nesta nota, suponha adicionalmente que todos S4*,...,S8* são não degenerados.

## 1. Identificação de P4*

S4* e S5* têm direções-limite distintas e compartilham o vértice P4*. Ambos contêm P1*. Como seus suportes são retas não paralelas, sua interseção é única. Portanto,
[
P_4^*=P_1^*.
]

## 2. Identificação de P6*

Do mesmo modo, S6* e S7* têm direções distintas, compartilham P6* e ambos contêm P1*. Logo,
[
P_6^*=P_1^*.
]

## 3. Retorno exato em S5* e S6*

S5* liga P4*=P1* a P5*. S6* liga P5* a P6*=P1*. Como suas direções-limite são iguais módulo pi, ambos estão sobre a mesma reta. Como os dois segmentos são não degenerados, P5* != P1*, e ambos têm exatamente o mesmo conjunto de pontos:
[
oxed{S_5^*=S_6^*=[P_1^*,P_5^*].}
]
Os segmentos-limite percorrem o mesmo trecho em sentidos opostos.

## 4. Sobreposição de S7* e S8*

S7* começa em P6*=P1* e termina em P7*. S8* começa em P7*. Suas direções-limite são iguais módulo pi, portanto seus suportes coincidem. Além disso, P1* pertence a S8* pelo lema de incidência.

Como S7* é não degenerado, P1* != P7*. O segmento S8*, por conter P1* e P7*, contém todo o trecho [P1*,P7*], que é S7*. Portanto,
[
oxed{S_7^*\subseteq S_8^*}
]
e a interseção tem comprimento positivo.

## 5. Interpretação e limite lógico

A configuração-limite necessariamente contém:
- retorno exato de S6* sobre S5*;
- sobreposição de comprimento positivo entre S7* e S8*.

Isso é uma degeneração geométrica forte. Entretanto, não contradiz por si só a admissibilidade das trajetórias finitas: segmentos quase colineares podem aproximar segmentos sobrepostos sem serem colineares nem se sobreporem em cada n.

A conclusão é condicional à não degeneração de todos S4*,...,S8*. Os casos em que algum deles degenera permanecem separados e não são excluídos por esta nota.
