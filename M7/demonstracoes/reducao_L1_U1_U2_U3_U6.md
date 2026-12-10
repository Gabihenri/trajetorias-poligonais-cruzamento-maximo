# Redução parcial da linha L1 — M=7

Considere os numeradores normalizados da comparação (U_j-L_1=N_{1j}/D_{1j}), com todos os denominadores (D_{1j}>0), conforme `M7/determinantes/comparacoes_limites_cadeias.md`.

A condição C4:236 é
[
b(1-p)+s-1>0.
]
Como (s>1), ela implica
[
b(1-p)+s>1.
]

## Comparações automáticas

### (L_1<U_1)

[
N_{11}=bv(1-p)+sv-s
=v[b(1-p)+s]-s.
]
Logo
[
N_{11}>v-s>0
]
porque (v>s). Portanto (L_1<U_1).

### (L_1<U_2) e (L_1<U_3)

As fatorações já obtidas são
[
N_{12}=(p-v)[b(p-1)-(s-1)],
]
[
N_{13}=-(v-1)[b(p-1)-(s-1)].
]
Mas
[
b(p-1)-(s-1)=-[b(1-p)+s-1]<0
]
por C4:236. Como (p-v<0) e (v-1>0), temos (N_{12}>0) e (N_{13}>0). Portanto
[
L_1<U_2,qquad L_1<U_3.
]

### (L_1<U_6)

[
N_{16}=-(v-1)[h(p-1)-(q-1)].
]
Como (h>0), (p-1<0) e (q-1>0), o termo entre colchetes é negativo. Assim (N_{16}>0), e (L_1<U_6).

## Estado da linha L1

Já estavam provadas:
[
L_1<U_5
]
e as seis comparações de (L_1) com as raízes externas dependentes de (c).

Na linha dos limites superiores das cadeias, ficam agora provadas:
[
L_1<U_1, U_2, U_3, U_5, U_6.
]
Permanecem para auditoria somente:
[
\boxed{L_1<U_4,\qquad L_1<U_7.}
]
Não se presume que estas duas sejam automáticas; seus numeradores devem ser tratados separadamente.
