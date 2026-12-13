# M8 — Caso A2: S5* degenerado e S4* não degenerado

## Hipóteses

Caso A: S1* e S2* são não degenerados e têm a mesma orientação, com padrão angular-limite
(0,0,pi/4,pi/4,pi/2,pi/2,3pi/4,3pi/4).

Subcaso A2:
[
S_5^*=\{P_4^*\},\qquad S_4^*\ne\{P_3^*\}.
]

## Lema de incidência degenerada

Se S_n converge ao ponto Q e S_n cruza propriamente T_n em cada n, com T_n convergindo a T, então Q pertence a T. A prova usa pontos X_n∈S_n∩T_n: X_n→Q e, como X_n∈T_n, segue Q∈T.

Aplicando aos cruzamentos S5∩S7 e S5∩S8:
[
P_4^*\in S_7^*,\qquad P_4^*\in S_8^*.
]

## Lema de incidência não degenerada

Como S4* é não degenerado e cruza S1 e S2 em cada trajetória, o lema de incidência no Caso A implica P1*∈S4*. Seu suporte é a reta D de direção pi/4 por P1*.

Se S7* ou S8* for não degenerado, a incidência com S1 e S2 implica que P1* pertence ao segmento correspondente. Seu suporte é uma reta E de direção 3pi/4 por P1*.

As retas D e E têm direções distintas e se intersectam unicamente em P1*. Como P4* pertence a S4* (é seu vértice) e pertence ao segmento final não degenerado escolhido, segue:
[
\boxed{P_4^*=P_1^*.}
]

Portanto, no A2, se pelo menos um entre S7* e S8* for não degenerado, o vértice P4* coincide com P1*.

## Caso residual: S7* e S8* ambos degenerados

Se ambos degeneram, então
[
S_7^*=\{P_6^*\},\quad S_8^*=\{P_7^*\}.
]
Como P4* pertence a ambos, obtemos
[
P_4^*=P_6^*=P_7^*.
]
Além disso, S5*={P4*} implica P5*=P4*. Assim, P5*=P6*=P7*=P4*. Logo S6* também degenera:
[
S_6^*=\{P_5^*\}=\{P_6^*\}.
]
E S8* degenerado dá P8*=P7*=P4*. Portanto, toda a cauda de vértices colapsa:
[
\boxed{P_4^*=P_5^*=P_6^*=P_7^*=P_8^*.}
]

Essa cadeia é uma consequência necessária, não uma contradição. O cruzamento obrigatório S4∩S6 apenas implica P4*∈S4*, o que já é verdade porque P4* é extremidade de S4*.

## Conclusão e alcance

A2 foi reduzido a:
1. **A2a:** ao menos um de S7*,S8* não degenerado; então P4*=P1*.
2. **A2b:** S7*,S8* degenerados; então S6*,S7*,S8* degenerados e P4*=...=P8*.

Não foi demonstrado que qualquer desses casos seja impossível. A análise seguinte deve investigar os cruzamentos finitos próximos do vértice coalescente, sem inferir contradição apenas da degeneração no limite.
