# M8 — Caso A3: ordem afim dos vértices em S7* e S8*

## Hipóteses do ramo

No Caso A3, S4*=S5*={Q}. Considere o ramo S7* não degenerado. Resultados anteriores:
- S6*={Q}, logo P6*=Q;
- S7* e S8* são não degenerados;
- P1* e Q pertencem a ambos S7* e S8*;
- ambos têm o mesmo suporte, de direção-limite 3pi/4;
- Q≠P1*.

## Ordem dos vértices

Escolha uma coordenada afim orientada x na reta comum, com:
[
x(P_1^*)=0,\
x(Q)=1.
]

Como S7*=[P6*,P7*]=[Q,P7*] contém P1*, temos:
[
x(P_7^*)\le 0.
]
A desigualdade pode ser igualdade: P7* pode coincidir com P1*.

Como S8*=[P7*,P8*] contém Q e x(P7*)≤0<1, segue:
[
x(P_8^*)\ge 1.
]
A igualdade também é possível: P8* pode coincidir com Q.

Portanto:
[
\boxed{x(P_7^*)\le 0<1\le x(P_8^*).}
]

Como S7* e S8* são não degenerados, P7*≠Q e P8*≠P7*. Essas condições adicionais não tornam necessariamente estritas as desigualdades x(P7*)≤0 e x(P8*)≥1.

## Interpretação

Na orientação de Q para P7*, o segmento S7* atravessa P1* e termina em P7* no lado oposto de Q. S8* parte de P7*, atravessa novamente P1* e Q, e termina em P8* no lado além de Q.

Assim, os segmentos consecutivos S7* e S8* percorrem a reta em sentidos opostos e se sobrepõem no trecho [P1*,Q]. O vértice comum P7* fica fora desse trecho, no lado de P1*.

## Limite lógico

Esta ordem é uma consequência exata das incidências-limite, não uma contradição. Ela não prova que as trajetórias finitas são impossíveis. Para isso, é necessário analisar as perturbações angulares e os parâmetros dos cruzamentos S6∩S8, S5∩S8 e S4∩S8, todos com cruzamentos próprios nas trajetórias finitas.
