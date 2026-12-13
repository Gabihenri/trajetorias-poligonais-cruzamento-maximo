# M8 — limite inferior do cruzamento (4,6): acoplamento com H5

## Condição geométrica

Para o cruzamento próprio entre (S_4) e (S_6), a altura da interseção deve pertencer a ambos os intervalos:
[
H_{46}\in(H_3,H_4)\cap(H_5,H_6).
]
Em particular,
[
H_{46}>H_5.
]

Usando
[
H_{46}=\frac{q_4r_4-q_6r_6}{r_4-r_6},\qquad
H_5=\frac{q_5r_5-q_6r_6}{r_5-r_6},
]
com (r_4\ne r_6) e (r_5\ne r_6), a condição equivale a
[
\frac{N_{456}}{(r_4-r_6)(r_5-r_6)}>0,
]
onde
[
\begin{aligned}
N_{456}={}&q_4r_4r_5-q_4r_4r_6-q_5r_4r_5\\
&+q_5r_5r_6+q_6r_4r_6-q_6r_5r_6.
\end{aligned}
]

A expressão foi obtida por diferença comum:
[
H_{46}-H_5=\frac{N_{456}}{(r_4-r_6)(r_5-r_6)}.
]

## Cuidado com sinais

Não se pode multiplicar a desigualdade original pelo produto dos denominadores sem separar o sinal de
((r_4-r_6)(r_5-r_6)).

As relações já conhecidas são:
[
(q_4-q_6)(r_4-r_6)<0,
\qquad
(q_5-q_6)(r_5-r_6)<0.
]
Elas não fixam, isoladamente, o sinal do produto dos denominadores. Portanto a condição racional acima é a forma segura, sem descartar casos.

## Alcance

A condição (H_{46}>H_5) é necessária, mas não suficiente para o cruzamento: ainda são necessárias (H_{46}>H_3), (H_{46}<H_4) e (H_{46}<H_6). Não se conclui contradição neste passo.

## Próxima eliminação

Combinar (N_{456}) com as condições análogas dos pares (4,7), (4,8), (5,7), (5,8), (6,8), preservando os sinais dos denominadores em cada ramo. O objetivo é eliminar as alturas compartilhadas e testar consistência global.
