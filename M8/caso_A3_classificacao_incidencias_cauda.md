# M8 — Caso A3: incidências e subcasos da cauda

## Hipóteses

Caso A: S1* e S2* são não degenerados e têm a mesma orientação, com direções-limite 0,0. No subcaso A3:
[
S_4^*=S_5^*=\{Q\},\qquad Q=P_3^*=P_4^*=P_5^*.
]

## Incidências imediatas

Como S4 cruza S6, S7 e S8 propriamente em cada trajetória e S4*={Q}, o lema de incidência degenerada dá:
[
Q\in S_6^*,\quad Q\in S_7^*,\quad Q\in S_8^*.
]

Também S5 cruza S7 e S8, produzindo as mesmas incidências.

## Subcaso A3a: S7* degenerado

Se S7*={P6*}, então Q∈S7* implica P6*=Q. Como P5*=Q, segue:
[
S_6^*=[P_5^*,P_6^*]=\{Q\}.
]
Portanto S6* também degenera.

Como Q∈S8*, temos duas possibilidades:
- se S8* degenera, então P7*=Q e P8*=Q; toda a cauda S6*,S7*,S8* colapsa em Q;
- se S8* não degenera, então contém Q e, pelo cruzamento com S1 e S2, contém P1*. Seu suporte é a reta de direção 3pi/4 por P1*. Isso não é contraditório por si só.

## Subcaso A3b: S7* não degenerado

Como S7 cruza S4 e S4*={Q}, temos Q∈S7*. Pela incidência com S1 e S2, também P1*∈S7*. Logo Q pertence à reta de direção 3pi/4 por P1*.

Além disso, Q∈S8*. Se S8* degenerasse, seu ponto P7* seria Q. Mas S7*=[P6*,P7*] e P6*=P5*=Q? Não: P6*=Q só se S6* degenerar, o que não decorre apenas de S7* não degenerado. Portanto não se pode excluir S8* degenerado neste ramo sem análise adicional de S6*.

Se S6* for não degenerado, então, pela incidência com S1 e S2, contém P1*. Como também contém Q, e sua direção é pi/2, isso força Q=P1*, pois a reta vertical por P1* intersecta a reta de direção 3pi/4 por P1* somente em P1*.

Se S6* for degenerado, P6*=P5*=Q. Como S7* começa em P6*=Q e contém P1*, segue apenas que seu segmento está sobre a reta de direção 3pi/4 e inclui Q e P1*. Isso é compatível em princípio.

## O que foi e não foi provado

Foi provado:
- S7* degenerado implica S6* degenerado;
- se S6* é não degenerado, então Q=P1*;
- se S7* é não degenerado, então Q está na reta de direção 3pi/4 por P1*.

Não foi provado que A3 é impossível. Em particular, o ramo S6* e S7* degenerados, com S8* não degenerado, permanece aberto, assim como o ramo S7* não degenerado e S6* degenerado.

## Próxima etapa

Investigar as ordens dos pontos de cruzamento que convergem a Q e as incidências S6∩S8, S7∩S8 no caso de cauda degenerada. Não inferir contradição apenas da sobreposição no limite.
