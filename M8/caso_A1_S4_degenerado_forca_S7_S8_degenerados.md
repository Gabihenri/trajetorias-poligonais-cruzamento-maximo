# M8 — Caso A1: se S4* degenera, S7* e S8* também degeneram

## Hipóteses

Considere uma sequência quase ótima no Caso A:
- S1* e S2* são não degenerados e têm a mesma orientação;
- as direções-limite são (0,0,pi/4,pi/4,pi/2,pi/2,3pi/4,3pi/4);
- S4* é degenerado: S4*={P3*};
- S5* é não degenerado.

## Lema de incidência com um segmento-limite degenerado

Se Sn converge ao ponto {Q} e Sn cruza propriamente Tn em cada n, com Tn convergindo a T, então Q pertence a T.

Com efeito, escolha Xn em Sn∩Tn. Como Xn∈Sn e Sn converge ao ponto Q, Xn→Q. Como os extremos de Tn convergem aos extremos de T, a distância de Xn a T tende a zero; logo Q∈T.

## Proposição

Sob as hipóteses acima, S7* e S8* são degenerados.

### Prova

Como S5* é não degenerado, pelo lema de incidência aplicado aos cruzamentos S5∩S1 e S5∩S2, temos P1*∈S5*. Sua direção-limite é pi/2, logo seu suporte é a reta vertical L que passa por P1*. Como P4*=P3* é uma extremidade de S5*, segue que P3*∈L.

Por outro lado, S4 cruza propriamente S7 e S8 em cada trajetória. Como S4*={P3*}, o lema para segmento-limite degenerado dá:
[
P_3^*\in S_7^*,\qquad P_3^*\in S_8^*.
]

Suponha que S7* seja não degenerado. Pelo lema de incidência, P1*∈S7*. Seu suporte tem direção 3pi/4 e passa por P1*. A reta L tem direção pi/2; portanto, as duas retas se intersectam unicamente em P1*. Como P3* pertence a ambas, P3*=P1*.

Isso contradiz a não degeneração de S2*. De fato, P2* pertence à reta horizontal por P1*. Além disso, P2* e P3* pertencem a uma reta de direção pi/4: se S3* é não degenerado, ela é o suporte de S3*; se S3* é degenerado, P2*=P3*. Com P3*=P1*, em ambos os casos P2*=P1*, contradição.

O mesmo raciocínio, substituindo S7* por S8*, prova que S8* também é degenerado.

Conclui-se:
[
\boxed{S_7^*=\{P_6^*\},\qquad S_8^*=\{P_7^*\}.}
]

## O que permanece possível

A proposição não força S6* a degenerar. O segmento S6* pode, em princípio, ser não degenerado e vertical, contendo P1* e tendo como extremidade P6*=P7*=P8*. Essa possibilidade exige análise adicional das incidências e da ordem dos vértices.

Também não há contradição automática pelo fato de S5* e S6* poderem ter suportes coincidentes no limite: a admissibilidade das trajetórias finitas não é fechada sob limites.

## Alcance

Este resultado cobre somente o subcaso A1 (S4* degenerado, S5* não degenerado). Não resolve o caso em que ambos degeneram, nem o Caso B.
