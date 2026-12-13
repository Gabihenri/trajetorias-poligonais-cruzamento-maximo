# M8 — Caso B: rigidez incondicional dos pares (S4,S5) e (S7,S8)

## Lema geral

Sejam dois segmentos-limite consecutivos S=AB e T=BC, com direções-limite iguais módulo π quando não degenerados. Seja L uma reta não paralela a essa direção. Suponha Q_S∈S∩L e Q_T∈T∩L. Então:
[
\boxed{Q_S=Q_T.}
]

### Prova por casos

- Ambos não degenerados: seus suportes são a mesma reta, pois compartilham B e têm a mesma direção. Essa reta encontra L em um único ponto.
- S degenerado: A=B, logo S={B} e Q_S=B. Como B pertence a T e a L, e T tem direção não paralela a L, a única interseção de seu suporte com L é B; portanto Q_T=B.
- T degenerado: simetricamente, Q_S=Q_T=B.
- Ambos degenerados: S=T={B}, então Q_S=Q_T=B.

A prova inclui todas as degenerações e não requer que os segmentos tenham comprimento positivo.

## Aplicação ao limite angular de M=8

No Caso B, todos Qj pertencem à reta L, suporte comum de S1* e S2*. O padrão angular dá:
[
\theta_4^*=\theta_5^*=\pi/4\pmod\pi,
\qquad
\theta_7^*=\theta_8^*=3\pi/4\pmod\pi.
]
Ambas as direções são não paralelas a L, cuja direção é 0 módulo π.

Aplicando o lema aos segmentos consecutivos S4*,S5*:
[
\boxed{Q_4=Q_5,\quad r_4=r_5.}
]
Aplicando-o a S7*,S8*:
[
\boxed{Q_7=Q_8,\quad r_7=r_8.}
]

Essas igualdades são incondicionais dentro do Caso B; não há subcasos de degeneração restantes para esses dois pares.

## Redução resultante

Os cinco pontos-limite Q4,...,Q8 reduzem-se a no máximo três pontos distintos:
[
Q_{45},\quad Q_6,\quad Q_{78},
]
com a possibilidade adicional de coincidências entre esses três.

## Limitações

A redução não determina a ordem desses três pontos em L e não exclui o Caso B. Os cruzamentos entre segmentos não consecutivos podem convergir para vértices ou ocorrer fora dos trechos delimitados pelos pontos X1j,X2j. É necessário usar as incidências completas da cadeia para obter uma contradição.

## Classificação

Lema geométrico rigoroso; aplicação incondicional aos pares consecutivos (S4,S5) e (S7,S8) no limite. Resultado necessário, não suficiente para excluir o Caso B.
