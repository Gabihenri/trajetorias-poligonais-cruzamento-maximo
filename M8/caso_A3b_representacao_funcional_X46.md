# M8 — Caso A3b: representação funcional do cruzamento X46

## Coordenadas adaptadas a S8

Em cada trajetória finita, escolha coordenadas afins (τ,d) tais que a reta suporte de S8 seja d=0. Escreva:
[
P_i=(\tau_i,d_i).
]

Como S4, S5 e S6 cruzam propriamente S8:
[
d_3d_4<0,\quad d_4d_5<0,\quad d_5d_6<0.
]
Assim d3,d5 têm o mesmo sinal, enquanto d4,d6 têm o sinal oposto.

## Representação dos segmentos como gráficos

Como cada um dos segmentos S4=P3P4 e S6=P5P6 tem extremos em lados opostos de d=0, suas retas podem ser escritas como gráficos afins de τ em função de d:
[
\tau_4(d)=\tau_{48}+m_4d,\qquad
\tau_6(d)=\tau_{68}+m_6d,
]
onde:
[
\tau_{48}=\frac{d_3\tau_4-d_4\tau_3}{d_3-d_4},\qquad
\tau_{68}=\frac{d_5\tau_6-d_6\tau_5}{d_5-d_6},
]
e
[
m_4=\frac{\tau_4-\tau_3}{d_4-d_3},\qquad
m_6=\frac{\tau_6-\tau_5}{d_6-d_5}.
]

O cruzamento próprio S4∩S6 ocorre no ponto cuja coordenada d satisfaz:
[
\tau_{48}-\tau_{68}+(m_4-m_6)d=0.
]
Como S4 e S6 não são paralelos quando se cruzam propriamente, m4≠m6. Logo:
[
\boxed{d_{46}=\frac{\tau_{68}-\tau_{48}}{m_4-m_6}.}
]

A condição de cruzamento próprio exige que d46 pertença simultaneamente aos intervalos abertos entre d3,d4 e entre d5,d6.

## Efeito da ausência de concorrência tripla

Como X46 não pode pertencer a S8 (isso seria concorrência dos três segmentos S4,S6,S8), temos:
[
d_{46}\ne0.
]
Equivalentemente:
[
\tau_{48}\ne\tau_{68},
]
isto é, X48 e X68 são distintos ao longo de S8, como já exige a admissibilidade.

## Conclusão e limite

A representação reduz a condição S4∩S6 a uma desigualdade de localização para d46. A alternância de sinais garante que os dois segmentos cruzam a reta d=0, mas não determina sozinha o sinal de d46 nem a ordem de X48 e X68. A inclinação relativa m4−m6 continua sendo essencial.

Não há, nesta etapa, uma contradição nova nem exclusão do Caso A3b. O ganho é uma parametrização explícita que pode ser combinada com as condições de interioridade e com os parâmetros de X58.
