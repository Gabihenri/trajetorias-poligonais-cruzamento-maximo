# M8 — Caso B: incidências cruzadas e colapso no grupo S7/S8

## Coordenadas das retas-limite

Escolha L como eixo horizontal e denote:
[
Q_{34}=(a,0),quad Q_{56}=(b,0),quad Q_{78}=(c,0).
]
Quando os segmentos-limite relevantes são não degenerados, seus suportes são:
[
ell_{34}: y=x-a,qquad
ell_{56}: x=b,qquad
ell_{78}: y=-(x-c)=c-x.
]

As fórmulas abaixo identificam interseções de suportes. A pertinência aos segmentos-limite vem separadamente da compactação dos pontos de cruzamento próprios nas trajetórias finitas: os pontos de cruzamento pertencem aos segmentos fechados, e seus limites pertencem aos segmentos-limite fechados, inclusive quando algum segmento degenera.

## Incidências de S4 com S6, S7 e S8

Como S4×S6 é cruzamento obrigatório, seu ponto-limite pertence a S4*∩S6*. A interseção dos suportes é:
[
Z_{46}=(b,b-a).
]

Como S4×S7 e S4×S8 são ambos obrigatórios, e os suportes-limite de S4 e do grupo S7/S8 têm direções não paralelas, os dois pontos de cruzamento convergem para a mesma interseção:
[
W_{47}=W_{48}=W
=left(\frac{a+c}{2},\frac{c-a}{2}\right).
]
Consequentemente:
[
W\in S_4^*\cap S_7^*\cap S_8^*.
]
A conclusão permanece válida se algum segmento-limite degenerar: nesse caso, sua pertinência força o ponto-limite a ser o ponto degenerado.

## Incidências de S5 com S7 e S8

Os cruzamentos obrigatórios S5×S7 e S5×S8 também convergem para a interseção dos suportes vertical e diagonal:
[
V_{57}=V_{58}=V=(b,c-b).
]
Logo:
[
V\in S_5^*\cap S_7^*\cap S_8^*.
]

## Consequência para S7* e S8*

Os dois segmentos-limite S7* e S8* contêm:
- o vértice comum P7*;
- o ponto W;
- o ponto V;
- o ponto Q78 na reta L.

Todos esses pontos pertencem à mesma reta diagonal. Portanto, se ao menos um entre W e V for diferente de P7*, ambos os segmentos-limite contêm o trecho positivo entre P7* e esse ponto. Assim:
[
[ P_7^*,W ]\subseteq S_7^*\cap S_8^*
\quad\text{se }W\ne P_7^*,
]
e analogamente para V. Em particular, a ausência de sobreposição positiva no limite exigiria:
[
W=V=P_7^*.
]
Não temos, porém, direito de impor ausência de sobreposição aos segmentos-limite: a admissibilidade é exigida nas trajetórias finitas, e uma sequência de segmentos sem sobreposição pode convergir a segmentos sobrepostos.

## O que foi e não foi provado

**Provado:** as incidências cruzadas forçam W e V a pertencer simultaneamente a S7* e S8*, e determinam suas coordenadas em função de a,b,c.

**Não provado:** que a sobreposição-limite contradiga a admissibilidade das trajetórias finitas; que W=V=P7*; ou que algum dos grupos seja necessariamente não degenerado.

## Próxima redução algébrica

A igualdade W=V equivale a:
[
\frac{a+c}{2}=b,
\qquad
\frac{c-a}{2}=c-b.
]
As duas equações são equivalentes e dão:
[
oxed{a+c=2b.}
]
Portanto, a condição W=V é exatamente a progressão aritmética dos três pontos de incidência:
[
\boxed{Q_{56}=\frac{Q_{34}+Q_{78}}2.}
]
Esta relação só pode ser concluída se for demonstrado W=V; por ora, é uma condição algébrica identificada, não uma consequência da admissibilidade.
