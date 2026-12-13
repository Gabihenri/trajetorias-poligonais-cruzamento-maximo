# M8 — Caso A3b: ordem forçada de X48, X58 e X68

## Hipóteses e notação

Em coordenadas afins (τ,d), a reta suporte de S8 é d=0. Os segmentos:
- S4=P3P4;
- S5=P4P5;
- S6=P5P6

cruzam propriamente essa reta. Assim d3,d5 têm um sinal e d4,d6 o sinal oposto. Inverta a coordenada d, se necessário, para assumir:
[
d_4<0<d_5.
]

Escreva as retas suporte como:
[
\tau_i(d)=x_i+m_i d,quad i=4,5,6,
]
onde x_i é a coordenada longitudinal de Xi8. Defina:
[
A=m_4-m_5,\quad B=m_5-m_6.
]

A continuidade nos vértices P4 e P5 dá:
[
x_5-x_4=A d_4,\
x_6-x_5=B d_5.
]
O cruzamento das retas S4 e S6 ocorre na altura:
[
d_{46}=\frac{A d_4+B d_5}{A+B},
]
com A+B≠0.

## Interioridade de X46 força A e B a terem o mesmo sinal

Como X46 pertence propriamente a S4 e S6:
[
d_{46}\in(\min(d_3,d_4),\max(d_3,d_4))
\cap
(\min(d_5,d_6),\max(d_5,d_6)).
]
Em particular, como d3>0>d4 e d5>0>d6:
[
d_{46}>d_4,\qquad d_{46}<d_5.
]

Subtraindo d4:
[
d_{46}-d_4=\frac{B(d_5-d_4)}{A+B}>0.
]
Subtraindo de d5:
[
d_5-d_{46}=\frac{A(d_5-d_4)}{A+B}>0.
]
Como d5−d4>0, obtemos:
[
\frac{A}{A+B}>0,\qquad\frac{B}{A+B}>0.
]
Portanto A e B têm o mesmo sinal, e nenhum deles é zero.

## Ordem dos cruzamentos em S8

Como d4<0<d5:
[
x_5-x_4=A d_4,qquad x_6-x_5=B d_5
]
têm sinais opostos. Logo x5 é estritamente extremo entre x4,x5,x6:
[
\boxed{x_5>\max(x_4,x_6)\quad\text{ou}\quad
x_5<\min(x_4,x_6).}
]
Em termos geométricos, X58 é o cruzamento extremo na ordem longitudinal dos três pontos X48, X58 e X68 sobre a reta suporte de S8. Os cruzamentos são distintos pela admissibilidade.

## Limite lógico

O resultado é necessário e rigoroso sob as hipóteses de cruzamentos próprios S4∩S8, S5∩S8, S6∩S8 e S4∩S6. Não determina qual dos dois extremos ocorre, nem exclui o Caso A3b. Deve ser combinado com a posição de X57 (cruzamento obrigatório S5∩S7) e com a ordem de cruzamentos na cadeia S7,S8.
