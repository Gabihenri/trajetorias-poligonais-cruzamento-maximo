# M8 — simplificacao do teste S3 usando E e condicao de sinal

## Definicoes

No ramo:
[
v_3=(1,0),\ v_4=(-a,-b),\ v_5=(0,1),\ v_6=(-A,-B),
]
[
v_7=\varepsilon m(1,-t),\quad
w=-\varepsilon(1,-k),
]
com parametros positivos, defina
[
E=kA+B+\varepsilon m(t-k).
]
Dos testes anteriores de S5 e S6:
[
0<E<1.
]
Do teste de S4:
[
E+ak+b>1.
]

## Simplificacao exata

Os extremos de S3 relativamente a P7 sao
[
x_3=(a+A-\varepsilon m-1,b+B-1+\varepsilon tm),
]
[
y_3=(a+A-\varepsilon m,b+B-1+\varepsilon tm).
]
Os determinantes:
[
D_3=[x_3,y_3]=1-b-B-\varepsilon tm,
]
[
U_3=[x_3,w]
=\varepsilon[k(a+A-1)+b+B-1+\varepsilon m(t-k)],
]
[
V_3=[w,y_3]
=\varepsilon[1-b-B-k(a+A)+\varepsilon m(k-t)].
]
Substituindo E e simplificando:
[
\boxed{U_3=\varepsilon(E+ak+b-k-1)},
]
[
\boxed{V_3=\varepsilon(1-b-ak-E)}.
]

## Consequencias

Como (E+ak+b>1), temos (V_3) com sinal (-\varepsilon). Para o raio cruzar propriamente S3, (U_3,V_3,D_3) devem ter o mesmo sinal. Portanto:
[
\boxed{D_3\text{ tem sinal }-\varepsilon},
]
e
[
E+ak+b-k-1<0.
]
Combinando com (E+ak+b>1):
[
\boxed{0<E+ak+b-1<k}.
]

A condicao de sinal de D3 pode ser escrita por ramo:
- (\varepsilon=+1): (1-b-B-tm<0), isto e, (b+B+tm>1).
- (\varepsilon=-1): (1-b-B+tm>0), isto e, (b+B-tm<1).

## Alcance

A desigualdade (0<E+ak+b-1<k) e uma nova restricao efetiva produzida pelo cruzamento de S8 com S3. Ela refina a condicao anterior de S4, que exigia apenas (E+ak+b>1).

Nao se obteve contradicao universal. O sistema acumulado para os testes S3,S4,S5,S6 inclui:
[
0<E<1,\quad 0<E+ak+b-1<k,
]
mais a condicao de sinal de D3 acima e as restricoes de S7 ja existentes.

A etapa seguinte deve combinar a faixa refinada de E com as desigualdades de admissibilidade de S7, sem supor sinais nao demonstrados para (K_{47}) ou (A+B).
