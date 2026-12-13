# M8 — Caso B: ramo P6*≠P7* e inclusões-limite em cadeia

## Hipótese

Considere o ramo:
[
P_6^*\ne P_7^*.
]
Como S7* e S8* têm direção-limite 3π/4, compartilham P7*, e P6* pertence a S8* pela incidência-limite S6×S8, segue:
[
\boxed{S_7^*\subseteq S_8^*.}
]
Em particular S7* é não degenerado.

## Incidência S5×S7

O cruzamento obrigatório S5×S7 tem ponto-limite V. Das retas-limite vertical x=b e diagonal y=c−x, já identificamos:
[
V=(b,c-b)=P_6^*.
]
Como o ponto de cruzamento finito pertence a S5,n e S7,n, seu limite pertence a ambos os segmentos fechados:
[
\boxed{P_6^*\in S_5^*.}
]

## Inclusão S6*⊂S5*

Os segmentos S5* e S6* são consecutivos, compartilham P5*, e têm direção-limite vertical. Além disso, P6* é a outra extremidade de S6* e pertence a S5*. Como S5* é um segmento fechado que contém P5* e P6*, contém todo o segmento entre eles:
[
\boxed{S_6^*=[P_5^*,P_6^*]\subseteq S_5^*.}
]
A conclusão inclui o caso P5*=P6*, embora aqui S6* possa degenerar.

No ramo P6*≠P7*, obtemos portanto duas inclusões-limite:
[
\boxed{S_6^*\subseteq S_5^*,\qquad S_7^*\subseteq S_8^*.}
]

## Alcance e limite

As inclusões são conclusões sobre os segmentos-limite fechados. Elas não contradizem automaticamente a admissibilidade das trajetórias finitas: segmentos consecutivos podem aproximar-se de uma configuração com sobreposição, sem se sobrepor em cada etapa.

O resultado também não prova que P5*≠P6*. Se P5*=P6*, S6* degenera e a primeira inclusão é trivial. O ramo permanece dividido em:
- P5*≠P6*: sobreposição positiva S6*⊂S5*;
- P5*=P6*: S6* degenerado.

## Próxima incidência

A incidência S4×S6 tem ponto-limite Z46 na interseção dos suportes de S4* e S6*. Como S6*⊂S5*, Z46 pertence também a S5* quando a incidência-limite é mantida. Isso pode ser comparado com o vértice comum P4* de S4* e S5*, cujas direções-limite são distintas. Se S4* e S5* forem não degenerados, sua única interseção é P4*, forçando Z46=P4*. Nos casos degenerados, a mesma conclusão pode ser estabelecida pela unicidade do ponto de S4*∩S5*.

Essa observação requer cuidado: Z46 pertence a S6* e S4*, e a inclusão S6*⊂S5* o coloca em S5*. Portanto:
[
Z_{46}\in S4^*\cap S5^*,
]
e a interseção desses dois segmentos consecutivos de direções distintas é apenas P4*. Assim:
[
\boxed{Z_{46}=P_4^*.}
]
A consequência será explorada em arquivo subsequente para verificar se força mais colapso dos vértices.
