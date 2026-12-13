# M8 — Caso A: exclusão quando S4*,...,S8* são não degenerados

## Teorema

Não existe configuração-limite do Caso A em que S1* e S2* sejam não degenerados, tenham a mesma orientação, e todos S4*,...,S8* sejam não degenerados.

A conclusão permanece válida independentemente de S3* ser não degenerado ou degenerado.

## Hipóteses angulares

No padrão rígido de igualdade para M=8:
[
(\theta_1,\ldots,\theta_8)
=(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi.
]
Assim, a reta suporte comum de S1* e S2* tem direção 0, enquanto S3* e S4* têm direção-limite pi/4 quando não degenerados.

No Caso A, S1* e S2* têm o mesmo sentido. Como são não degenerados e consecutivos,
[
S_1^*\cap S_2^*=\{P_1^*\},
]
e P2* pertence à reta L de direção 0 que passa por P1*.

## Passo 1: P4*=P1*

Pelo lema de incidência, P1* pertence a S4* e S5*. Como ambos são não degenerados e suas direções-limite são distintas (pi/4 e pi/2), seus suportes se intersectam unicamente. Eles compartilham P4*. Portanto,
[
P_4^*=P_1^*.
]

## Passo 2: P2* pertence à reta de direção pi/4 por P1*

Como S4* é não degenerado, seu suporte é a reta de direção pi/4 que passa por P3* e P4*=P1*.

Há dois casos:

### Caso 2a: S3* não degenerado

S3* e S4* compartilham P3* e têm a mesma direção-limite pi/4. Seus suportes coincidem. Como P2* pertence ao suporte de S3*, segue que P2* pertence à reta de direção pi/4 que passa por P1*.

### Caso 2b: S3* degenerado

Então P2*=P3*. Como P3* pertence a S4*, também P2* pertence à reta de direção pi/4 que passa por P1*.

Portanto, em ambos os casos, P2* pertence à reta D de direção pi/4 por P1*.

## Passo 3: contradição

Já sabemos que P2* pertence à reta L de direção 0 por P1*. Como L e D têm direções distintas,
[
L\cap D=\{P_1^*\}.
]
Logo,
[
P_2^*=P_1^*.
]
Isso contradiz a não degeneração de S2*, pois S2*=[P1*,P2*].

Concluímos que o cenário suposto é impossível.

## Alcance e limitações

O teorema exclui somente o subcaso em que S4*,...,S8* são todos não degenerados. Não exclui sequências quase ótimas nas quais algum desses segmentos degenera no limite. Também não resolve o Caso B, em que S1* e S2* têm sentidos opostos.

A demonstração usa apenas incidência, direções-limite e não degeneração; não depende de estimativas de taxas de convergência.
