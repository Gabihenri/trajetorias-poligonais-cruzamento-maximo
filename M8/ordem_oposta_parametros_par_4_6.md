# M8 — ordem oposta necessária para o par (4,6)

## Dados do ramo

Os intervalos verticais dos segmentos são
[
I_4=(H_3,H_4),\qquad I_6=(H_5,H_6),
]
com (H_3,H_5<0) e (H_4,H_6>0). A interseção dos suportes, se (r_4\ne r_6), tem altura
[
H_{46}=\frac{q_4r_4-q_6r_6}{r_4-r_6}.
]

O cruzamento próprio (S_4\times S_6) exige
[
H_{46}\in I_4\cap I_6,
]
e em particular
[
H_{46}<\min(H_4,H_6).
]

## Identidades

[
H_{46}-H_4=\frac{r_6(q_4-q_6)}{r_4-r_6},
\qquad
H_{46}-H_6=\frac{r_4(q_4-q_6)}{r_4-r_6}.
]
Como (r_4,r_6>0), as duas diferenças têm o mesmo sinal. A condição de estar abaixo de ambos os limites superiores força
[
\boxed{(q_4-q_6)(r_4-r_6)<0.}
]

Portanto, as ordens de (q_4,q_6) e (r_4,r_6) são opostas. Em particular, (q_4\ne q_6) e (r_4\ne r_6).

## Casos paralelos/coincidentes

Se (r_4=r_6), os suportes têm a mesma inclinação na parametrização:
- (s_4\ne s_6): suportes paralelos distintos, sem interseção;
- (s_4=s_6): suportes coincidentes, sem cruzamento próprio.

Ambos são incompatíveis com o cruzamento próprio exigido entre (S_4,S_6) em cada configuração admissível.

## Alcance

Esta condição usa apenas o limite superior comum dos intervalos. A condição inferior
[
H_{46}>\max(H_3,H_5)
]
ainda precisa ser combinada com as outras condições de cruzamento. O resultado não demonstra, isoladamente, contradição para o ramo.

## Encadeamento com relações anteriores

Já se tinha
[
q_4>q_5,\quad q_6>q_7,
]
e
[
(q_5-q_6)(r_5-r_6)<0,\quad
(q_7-q_8)(r_7-r_8)<0.
]
O novo vínculo
[
(q_4-q_6)(r_4-r_6)<0
]
acrescenta uma aresta de ordem ao sistema. O próximo passo é combiná-lo com os limites inferiores dos pares (4,6), (4,7), (4,8), (5,7), (5,8) e (6,8).
