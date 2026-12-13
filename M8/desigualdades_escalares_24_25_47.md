# M8 — desigualdades escalares para (2,4), (2,5) e (4,7)

## 1. Base e notacao

Na base ((u,v)=(v_3,v_5)), com ([u,v]=\Delta\ne0), as coordenadas sao:
[
v_2=(x,y),\quad v_3=(1,0),\quad
v_4=(-a,-b),\quad v_5=(0,1),\quad
v_6=(-A,-B),\quad v_7=(m,n).
]
Os parametros centrais satisfazem (a,b,A,B>0), com
[
A=\frac{ea}{f},\qquad B=\frac{1-eb}{f}.
]
As coordenadas sao relativas a ((u,v)); os determinantes abaixo estao divididos pelo fator comum \Delta.

## 2. Cruzamento (2,4)

O vetor entre os inicios dos segmentos e
[
R_{24}=P_3-P_1=v_2+v_3=(x+1,y).
]
O denominador e
[
D_{24}=[v_2,v_4]=ay-bx.
]
Os parametros sao
[
s_{24}=\frac{D_{24}-b}{D_{24}}
=1-\frac b{D_{24}},
\qquad
t_{24}=\frac{-y}{D_{24}}.
]
A condicao (0<s_{24},t_{24}<1), usando (b>0), equivale a
[
\boxed{D_{24}<-b,\qquad 0<y<-D_{24}.}
]
Em particular, (ay-bx<-b).

## 3. Cruzamento (2,5)

Agora
[
R_{25}=P_4-P_1=v_2+v_3+v_4=(x+1-a,y-b),
]
e ([v_2,v_5]=x
e0). Os parametros:
[
s_{25}=\frac{x+1-a}{x}
=1+\frac{1-a}{x},
]
[
t_{25}=\frac{bx-(1-a)y}{x}
=b-\frac{(1-a)y}{x}.
]
A condicao exata e
[
\boxed{0<1+\frac{1-a}{x}<1,\qquad
0<b-\frac{(1-a)y}{x}<1.}
]
Como (0<a<1), a primeira desigualdade implica necessariamente (x<-(1-a)<0). Com (y>0) da incidencia (2,4), a segunda tambem implica
[
bx-(1-a)y<0,
]
e o limite superior (t_{25}<1) e equivalente a
[
bx-(1-a)y>x.
]
Essas formas podem ser mantidas fracionarias para evitar multiplicacao por (x<0) sem inverter desigualdades.

## 4. Cruzamento (4,7)

Temos
[
R_{47}=P_6-P_3=v_4+v_5+v_6=(-a-A,1-b-B).
]
O denominador:
[
D_{47}=[v_4,v_7]=bm-an.
]
Os parametros:
[
s_{47}=\frac{(-a-A)n-(1-b-B)m}{bm-an},
]
[
t_{47}=\frac{a+bA-aB}{bm-an}.
]
Logo a condicao necessaria e suficiente de cruzamento proprio e
[
\boxed{
0<\frac{(-a-A)n-(1-b-B)m}{bm-an}<1,
quad
0<\frac{a+bA-aB}{bm-an}<1.
}
]
O numerador do segundo parametro e positivo:
[
a+bA-aB=a(1-B)+bA>0,
]
pois (A>0) e (0<B<1) suficientemente perto do limite (e, na verdade, (B=(1-eb)/f), cuja positividade e certa; para afirmar (B<1), requer-se (f>1-eb), nao estabelecido universalmente). Portanto a forma robusta e manter o numerador (a(1-B)+bA) sem declarar seu sinal global. Em qualquer configuracao admissivel, a desigualdade (0<t_{47}<1) exige que numerador e denominador tenham o mesmo sinal.

## 5. Restricoes novas combinadas

Das incidencias (2,4) e (2,5) segue:
[
x<-(1-a)<0,quad y>0,quad ay-bx<-b.
]
A desigualdade (ay-bx<-b) pode ser reescrita como
[
b(x-1)>ay,
]
que, junto de (x<0), mostra que a componente horizontal assinada (x) deve ser suficientemente negativa em relacao a (y) e (b).

Nao se obteve ainda uma contradicao com as condicoes (2,6), (4,7), (4,8). As restricoes de (4,7) devem ser combinadas com (4,8) para eliminar (m,n), e nao interpretadas isoladamente.

## 6. Proximo passo

Eliminar (m,n) entre os parametros de cruzamento (4,7) e (4,8), preservando as desigualdades abertas. Em paralelo, usar (x<-(1-a)) e (y>0) nas condicoes de (2,6). O objetivo e encontrar uma incompatibilidade de ordem ou provar que esta subfamilia ainda e viavel.
