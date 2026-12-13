# M8 — restricoes de S5 e S4 nos dois ramos opostos

## Convencoes

Mantemos
[
v_5=(0,1),\quad v_6=(-A,-B),\quad
v_7=\varepsilon m(1,-t),\quad
v_8=-\varepsilon r(1,-k),
]
com (A,B,m,t,k,r>0), (\varepsilon\in\{-1,+1\}). Os ramos sobreviventes do teste de S6 sao:
- (\varepsilon=+1): (t<k), (m(k-t)<kA+B);
- (\varepsilon=-1): (t>k), (m(t-k)<kA+B).

Defina
[
E=kA+B-m|t-k|=kA+B+\varepsilon m(t-k).
]
Pelo teste de S6, (E>0).

## 1. Teste exato de S5

Relativamente a (P_7), os extremos de (S_5) sao
[
x_5=P_4-P_7=(A-\varepsilon m,-1+B+\varepsilon tm),
]
[
y_5=P_5-P_7=(A-\varepsilon m,B+\varepsilon tm).
]
Com (w=-\varepsilon(1,-k)), os determinantes sao
[
D_5=[x_5,y_5]=A-\varepsilon m,
]
[
U_5=[x_5,w]=\varepsilon(E-1),
qquad
V_5=[w,y_5]=-\varepsilon E.
]
Para o raio atravessar propriamente (S_5), U5 e V5 devem ter o mesmo sinal de D5. Como (E>0), isso equivale a:
[
oxed{0<E<1},qquad
oxed{\operatorname{sgn}(A-\varepsilon m)=-\varepsilon}.
]
Assim:
- Se (\varepsilon=+1), exige (m>A).
- Se (\varepsilon=-1), a condicao (A+m>0) e automatica.

## 2. Teste exato de S4

Relativamente a (P_7):
[
x_4=P_3-P_7=(a+A-\varepsilon m,b-1+B+\varepsilon tm),
]
[
y_4=P_4-P_7=(A-\varepsilon m,B-1+\varepsilon tm).
]
Os determinantes simplificam para:
[
D_4=[x_4,y_4]
=\varepsilon m(at+b)-K_{47},
]
onde
[
K_{47}=Ab+a(1-B).
]
Definindo (T=E+ak+b-1), obtemos:
[
U_4=[x_4,w]=\varepsilon T,
]
[
V_4=[w,y_4]=\varepsilon(1-E).
]
Como (0<E<1), (V_4) tem sinal (\varepsilon). A condicao de cruzamento proprio equivale entao a:
[
oxed{T=E+ak+b-1>0},
]
[
oxed{\varepsilon D_4>0}
quad\Longleftrightarrowquad
oxed{m(at+b)-\varepsilon K_{47}>0}.
]

## 3. Sistema necessario e suficiente para os cruzamentos 4,5,6

Nos dois ramos opostos, os cruzamentos da semirreta de S8 com S4,S5,S6 sao proprios se e somente se:
[
oxed{0<E<1},
]
[
oxed{E+ak+b>1},
]
[
oxed{m(at+b)>\varepsilon K_{47}},
]
mais a condicao (m>A) no ramo (\varepsilon=+1). As condicoes de S6 ja estao codificadas em (E>0) e no sinal de (t-k).

Este sistema ainda nao incorpora os cruzamentos com S1,S2,S3 nem a exclusao de concorrencias triplas.

## 4. Leitura

O cruzamento com S5 introduz o limite superior (E<1), ausente no teste isolado de S6. O cruzamento com S4 exige que a quantidade (E+ak+b) ultrapasse 1 e fornece uma condicao independente envolvendo (K_{47}).

A proxima etapa e confrontar estas condicoes com as restricoes ja obtidas para os cruzamentos (4,7), (5,7), (1,5) e com a geometria do cone angular. Nao se deve presumir o sinal de (K_{47}).
