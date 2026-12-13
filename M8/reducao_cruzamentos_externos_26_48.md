# M8 — traducao exata dos cruzamentos externos (2,6) e (4,8)

## 1. Objetivo

Combinar a ordenacao central (f>d) com dois cruzamentos que ligam o nucleo aos blocos externos. Nesta etapa, o resultado e uma reducao exata a desigualdades de determinantes; nao se afirma ainda que elas contradizem as identidades centrais.

## 2. Cruzamento S2 x S6

Use (q=v_2), (u=v_3), (v=v_5), (w=v_6), e os parametros centrais ja definidos. Das incidencias 35 e 36:
[
v_4=-au-bv,qquad
v_4=-cu-v-dw.
]
Em particular,
[
P_5-P_1=v_2+v_3+v_4+v_5
=q+(1-a)u+(1-b)v.
]
Defina (X=(1-a)u+(1-b)v). Para o par (2,6), a formula geral de intersecao fornece:
[
s_{26}=\frac{[q+X,w]}{[q,w]}
=1+\frac{[X,w]}{[q,w]},
qquad
t_{26}=\frac{[q+X,q]}{[q,w]}
=\frac{[X,q]}{[q,w]}.
]
Logo, a condicao necessaria e suficiente de cruzamento proprio e:
[
\boxed{
0<1+\frac{[X,w]}{[q,w]}<1,
\qquad
0<\frac{[X,q]}{[q,w]}<1.
}
\]
Equivalentemente:
[
\boxed{
-1<\frac{[X,w]}{[q,w]}<0,
\qquad
0<\frac{[X,q]}{[q,w]}<1.
}
\]
Os denominadores sao nao nulos porque S2 e S6 cruzam propriamente.

## 3. Cruzamento S4 x S8

Defina (z=v_8), (Y=v_5+v_6+v_7). Como (P_7-P_3=v_4+v_5+v_6+v_7=v_4+Y), temos:
[
s_{48}=\frac{[v_4+Y,z]}{[v_4,z]}
=1+\frac{[Y,z]}{[v_4,z]},
qquad
t_{48}=\frac{[v_4+Y,v_4]}{[v_4,z]}
=\frac{[Y,v_4]}{[v_4,z]}.
]
Portanto:
[
\boxed{
-1<\frac{[Y,z]}{[v_4,z]}<0,
\qquad
0<\frac{[Y,v_4]}{[v_4,z]}<1.
}
\]
Novamente, isso e equivalente ao cruzamento proprio (4,8).

## 4. Compatibilidade com a ordem central

As identidades centrais fornecem (f>d), mas as desigualdades externas acima envolvem (v_2,v_7,v_8), ainda nao eliminados. Portanto nao e valido concluir que (f>d) contradiz (2,6) ou (4,8) sem uma relacao adicional que controle esses vetores.

A utilidade da reducao e separar precisamente as duas informacoes externas que precisam ser combinadas com a parametrizacao dos blocos extremos.

## 5. Proximo passo matematico

Substituir as representacoes angulares assinadas de (v_2,v_7,v_8) e os vetores centrais em (2,6) e (4,8). O objetivo e obter desigualdades escalares em determinantes de direcoes, preservando os comprimentos positivos e os sinais dos vetores; nao fixar sinais por convencao sem justificar.
