# M8 — teste exato do cruzamento de S8 com S3

## Convencoes

No ramo das orientacoes opostas:
[
v_3=(1,0),\quad v_4=(-a,-b),\quad v_5=(0,1),\quad v_6=(-A,-B),
]
[
v_7=\varepsilon m(1,-t),\quad
v_8=-\varepsilon r(1,-k),
]
com (a,b,A,B,m,t,k,r>0), (\varepsilon\in\{-1,+1\}). A direcao do raio de S8 a partir de P7 e (w=-\varepsilon(1,-k)).

## Extremos relativos a P7

Como (P_7=P_3+v_4+v_5+v_6+v_7), os extremos de S3 vistos de P7 sao:
[
x_3=P_2-P_7=(a+A-\varepsilon m-1,\ b+B-1+\varepsilon tm),
]
[
y_3=P_3-P_7=(a+A-\varepsilon m,\ b+B-1+\varepsilon tm).
]

## Determinantes

Com ([u,v]=u_xv_y-u_yv_x), defina:
[
D_3=[x_3,y_3]=1-b-B-\varepsilon tm,
]
[
U_3=[x_3,w]
=\varepsilon\big(k(a+A-1)+b+B-1+\varepsilon m(t-k)\big),
]
[
V_3=[w,y_3]
=\varepsilon\big(1-b-B-k(a+A)+\varepsilon m(k-t)\big).
]

A semirreta cruza propriamente S3 se e somente se
[
oxed{U_3D_3>0,\qquad V_3D_3>0.}
]
Em particular (D_3\ne0). Estas duas desigualdades sao necessarias e suficientes para o raio transversal atravessar o interior do segmento S3.

## Escrita por ramo

### Ramo (\varepsilon=+1), com (t<k)

[
D_3=1-b-B-tm,
]
[
U_3=k(a+A-1)+b+B-1+m(t-k),
]
[
V_3=1-b-B-k(a+A)+m(k-t).
]
O teste e (U_3D_3>0) e (V_3D_3>0).

### Ramo (\varepsilon=-1), com (t>k)

[
D_3=1-b-B+tm,
]
[
U_3=-k(a+A-1)-b-B+1+m(t-k),
]
[
V_3=-1+b+B+k(a+A)+m(t-k).
]
Novamente, o teste e (U_3D_3>0) e (V_3D_3>0).

## Observacao de dependencia

As condicoes (0<E<1) e (E+ak+b>1), com (E=kA+B+\varepsilon m(t-k)), devem ser combinadas com as duas desigualdades acima. Nenhuma simplificacao de sinal de (D_3) foi presumida. O teste de S3 e uma restricao nova; ainda nao foi demonstrado que contradiz os testes de S4,S5,S6 ou a admissibilidade de S7.

## Proximo passo

Analisar os dois sinais possiveis de (D_3) em cada ramo, confrontando (U_3,V_3) com a faixa de E. Depois testar S2 e S1. Nao descartar o estrato (D_3\to0) em uma sequencia limite sem examinar a taxa de aproximacao.
