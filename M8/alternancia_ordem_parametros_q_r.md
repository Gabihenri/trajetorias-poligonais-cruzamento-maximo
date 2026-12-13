# M8 — alternância de ordem entre parâmetros q e r

## Contexto

No ramo de quase igualdade com (S_1^*=\{O\}), foram obtidos:
[
H_3<0,\quad H_4>0,\quad H_5<0,\quad H_6>0,\quad H_7<0,\quad H_8>0,
]
e, para (j=4,5,6,7),
[
H_j=\frac{q_jr_j-q_{j+1}r_{j+1}}{r_j-r_{j+1}},
\qquad q_j,r_j>0.
]
A rigidez angular fornece (r_4>r_5) e (r_6>r_7). Além disso:
[
H_4>\max(q_4,q_5),\qquad H_6>\max(q_6,q_7).
]

## Identidades algébricas

Para cada par consecutivo:
[
H_j-q_j=\frac{r_{j+1}(q_j-q_{j+1})}{r_j-r_{j+1}},
\qquad
H_j-q_{j+1}=\frac{r_j(q_j-q_{j+1})}{r_j-r_{j+1}}.
]
Como todos os (r_j) são positivos, ambas as diferenças têm o sinal de
((q_j-q_{j+1})/(r_j-r_{j+1})).

## Consequências

1. De (H_4>q_4) e (r_4>r_5):
[
\boxed{q_4>q_5.}
]
2. De (H_6>q_6) e (r_6>r_7):
[
\boxed{q_6>q_7.}
]
3. De (H_5<0), numerador e denominador têm sinais opostos. Como (q_5,r_5,q_6,r_6>0), isso implica:
[
\boxed{(q_5-q_6)(r_5-r_6)<0.}
]
4. Analogamente, de (H_7<0):
[
\boxed{(q_7-q_8)(r_7-r_8)<0.}
]

Como (q_j=Vb_j), as duas primeiras relações também dão (b_4>b_5) e (b_6>b_7).

## Leitura correta

A cadeia local de relações é:
- pares (4,5) e (6,7): ordem de (q) e (r) coincidente;
- pares (5,6) e (7,8): ordem de (q) e (r) oposta.

As relações não determinam a ordem entre (r_5,r_6) nem entre (r_7,r_8) individualmente. Também não impõem limites de módulo a (H_5,H_7).

## Próximo teste

Combinar essas relações com as condições de cruzamento dos pares finais
((4,6),(4,7),(4,8),(5,7),(5,8),(6,8)).
Para duas retas (j,k), a altura de interseção é
[
H_{jk}=\frac{s_j-s_k}{r_j-r_k},\qquad s_j=q_jr_j,
]
quando (r_j\ne r_k). O cruzamento dos segmentos completos exige que (H_{jk}) pertença aos dois intervalos de altura dos segmentos; não basta testar apenas os trechos transversais (X_jY_j). Casos de retas paralelas ou coincidentes devem ser separados.
