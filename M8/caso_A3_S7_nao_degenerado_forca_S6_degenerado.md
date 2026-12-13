# M8 — Caso A3: S7* não degenerado força S6* degenerado e S8* não degenerado

## Hipóteses

Caso A, com S1* e S2* não degenerados e mesma orientação, e subcaso A3:
[
S_4^*=S_5^*=\{Q\},\qquad Q=P_3^*=P_4^*=P_5^*.
]

Pelos cruzamentos obrigatórios com S4, já temos:
[
Q\in S_6^*,\quad Q\in S_7^*,\quad Q\in S_8^*.
]

## Proposição

Se S7* é não degenerado, então:
1. S6* é degenerado;
2. S8* é não degenerado;
3. S7* e S8* têm o mesmo suporte e contêm o segmento [P1*,Q], que tem comprimento positivo.

## Prova

Como S7* é não degenerado, o lema de incidência com S1 e S2 dá P1*∈S7*. Portanto P1* e Q pertencem ao suporte de direção 3pi/4 de S7*.

Suponha S6* não degenerado. Pela incidência com S1 e S2, P1*∈S6*. Também Q∈S6*. O suporte de S6* tem direção pi/2, distinta da direção 3pi/4 de S7*. Como ambos os suportes contêm P1* e Q, necessariamente Q=P1*.

Mas Q=P3*=P4*. O segmento S3* tem direção-limite pi/4 e termina em P3*=P1*. Se S3* não degenerado, seu suporte de direção pi/4 passa por P1*, logo P2* pertence a essa diagonal; se S3* degenerado, P2*=P3*=P1*. Em ambos os casos P2* pertence à diagonal de direção pi/4 por P1*. Por outro lado P2* pertence à reta horizontal de direção 0 por P1*. Logo P2*=P1*, contradizendo a não degeneração de S2*. Portanto S6* é degenerado.

Como S6*=[P5*,P6*] e P5*=Q, a degeneração implica P6*=Q. Agora S7*=[P6*,P7*]=[Q,P7*] é não degenerado.

Se S8* fosse degenerado, como Q∈S8* e S8*={P7*}, teríamos P7*=Q. Isso faria S7*=[Q,Q] degenerado, contradição. Logo S8* é não degenerado.

Pelo lema de incidência, P1*∈S8*. Como Q∈S8* e P1*∈S7*, Q∈S7*, ambos S7* e S8* contêm P1* e Q. O ponto Q não pode ser P1*, pela contradição obtida acima. Assim [P1*,Q] tem comprimento positivo. Os suportes de S7* e S8* têm a mesma direção-limite 3pi/4 e passam por P1*, portanto coincidem. Consequentemente:
[
[P_1^*,Q]\subseteq S_7^*\cap S_8^*,
\qquad |P_1^*Q|>0.
]

## Alcance

A proposição não contradiz por si só a admissibilidade das trajetórias finitas: S7 e S8 são consecutivos, e segmentos consecutivos podem ter uma sobreposição no limite sem se sobrepor nas configurações finitas.

O resultado reduz o ramo S7* não degenerado a uma cadeia específica:
[
S_4^*=S_5^*=\{Q\},\quad
S_6^*=\{Q\},\quad
S_7^*,S_8^*\text{ não degenerados},
]
com sobreposição-limite positiva entre S7* e S8*.

Não se conclui que todo A3 é impossível. O ramo S7* degenerado permanece separado.
