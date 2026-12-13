# M8 — Caso B: classificação dos pontos-limite dos cruzamentos com S1 e S2

## Hipóteses

Considere uma sequência quase ótima no Caso B, com:
[
u_{1,n}\to a d,\qquad u_{2,n}\to -b d,
\qquad a,b>0.
]
Para cada j=4,...,8, os cruzamentos próprios são:
[
X_{1j,n}=P_{1,n}-\alpha_{j,n}u_{1,n},\qquad
X_{2j,n}=P_{1,n}+\beta_{j,n}u_{2,n},
]
com 0<α,β<1.

Pela compactação dos intervalos [0,1], pode-se extrair uma subsequência comum na qual todos os αj,n e βj,n convergem para αj e βj.

A direção-limite de Sj é transversal à direção d, conforme o padrão angular rígido de M=8. Como X2j,n−X1j,n é paralelo a Sj,n, sua componente longitudinal tende a zero:
[
a\alpha_j-b\beta_j=0.
]
Portanto:
[
\boxed{a\alpha_j=b\beta_j.}
]

## Dicotomia

Como a,b>0 e αj,βj≥0, a igualdade implica exatamente uma das alternativas:

1. αj=βj=0;
2. αj>0 e βj>0, com βj=(a/b)αj.

Não é possível que somente um dos parâmetros seja zero.

## Ponto-limite comum

Em coordenadas com P1,n→P1*:
[
X_{1j,n}\to Q_j=P_1^*-\alpha_j a d,
]
[
X_{2j,n}\to P_1^*-\beta_j b d=Q_j.
]
Assim, os dois cruzamentos convergem ao mesmo ponto Qj da semirreta de direção −d:
[
\boxed{Q_j=P_1^*-r_jd,\quad r_j=a\alpha_j=b\beta_j\ge0.}
]

Se Sj,n converge a um segmento não degenerado Sj*, então Qj pertence a Sj*, pois X1j,n e X2j,n pertencem a Sj,n e convergem a Qj. Se Sj* degenera, seu único ponto também deve ser Qj.

## Alcance e limitação

A classificação vale simultaneamente para j=4,...,8 após uma subsequência comum. Ela reduz cada incidência dupla a um único ponto-limite Qj na reta suporte comum de S1* e S2*.

Não determina a ordem dos rj, nem prova que cruzamentos entre Sj e Sk ocorram nos pequenos trechos [X1j,X2j]. Também não exclui o Caso B: os segmentos posteriores podem conter Qj e estender-se para ambos os lados, permitindo cruzamentos fora desses pontos.

## Próxima etapa

Usar as incidências entre segmentos posteriores para restringir a sequência r4,...,r8 e as posições dos cruzamentos das retas-limite. A classificação de pontos Qj é necessária, mas não suficiente para concluir a impossibilidade.
