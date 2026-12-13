# M8 — Caso A: degeneração obrigatória em S4* ou S5*

## Proposição

Suponha uma sequência quase ótima de trajetórias admissíveis para M=8 cujo limite angular é
[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi,
]
e suponha que S1* e S2* sejam não degenerados e tenham a mesma orientação (Caso A).

Então pelo menos um dos segmentos S4* e S5* é degenerado:
[
\boxed{S_4^*=\{P_3^*\}\quad\text{ou}\quad S_5^*=\{P_4^*\}.}
]

## Demonstração

Pelo lema de incidência da compactação, se Sj* é não degenerado, para j=4 ou j=5, então P1* pertence a Sj*. De fato, Sj cruza propriamente S1 e S2 em cada trajetória da sequência, e os suportes-limite de S1* e S2* são a mesma reta, cuja interseção como segmentos é o ponto P1*.

Suponha, por absurdo, que S4* e S5* sejam ambos não degenerados. Então P1* pertence a ambos. Como suas direções-limite são distintas (pi/4 e pi/2) e eles compartilham P4*, seus suportes se intersectam unicamente em P4*. Logo,
[
P_4^*=P_1^*.
]

Como S4* é não degenerado, seu suporte é a reta de direção pi/4 que passa por P3*=P4*? Mais precisamente, passa por P3* e P4*=P1*. Assim, P3* pertence à reta D de direção pi/4 por P1*.

Agora há duas possibilidades:
- Se S3* é não degenerado, sua direção-limite também é pi/4 e compartilha P3* com S4*. Seus suportes coincidem; portanto P2* pertence a D.
- Se S3* é degenerado, P2*=P3*, e novamente P2* pertence a D.

Por outro lado, P2* pertence ao suporte-limite comum de S1* e S2*, a reta L de direção 0 por P1*. Como L e D são distintas,
[
P_2^*=P_1^*,
]
contradizendo a não degeneração de S2*.

Conclui-se que S4* ou S5* precisa degenerar.

## Consequências e próximos subcasos

A classificação do Caso A fica reduzida, inicialmente, a:
1. S4* degenerado (S3*=S4* como ponto);
2. S5* degenerado (S4*=S5* como ponto);
3. ambos degenerados.

A proposição não decide se algum desses subcasos é realizável. Também não exclui o Caso B nem configurações em que S1* ou S2* degenerem, pois essas situações estão fora das hipóteses.

A prova não usa ordem dos cruzamentos coalescentes nem estimativas de taxa.
