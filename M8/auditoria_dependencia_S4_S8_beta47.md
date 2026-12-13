# M8 — auditoria cruzada: teste de S4 por S8 e restricoes de S7

## Convencoes

Mantemos
[
v_4=(-a,-b),quad v_5=(0,1),quad v_6=(-A,-B),
]
[
v_7=\varepsilon m(1,-t),quad
v_8=-\varepsilon r(1,-k),
]
com todos os escalares positivos. Defina
[
E=kA+B+\varepsilon m(t-k).
]
Os testes de S6 e S5 por S8 deram (0<E<1).

## 1. Teste de S4 por S8 refeito

Vistos de P7, os extremos de S4 sao
[
x_4=(a+A-\varepsilon m, b-1+B+\varepsilon tm),
]
[
y_4=(A-\varepsilon m, B-1+\varepsilon tm).
]
Para (w=-\varepsilon(1,-k)):
[
D_4=[x_4,y_4]=\varepsilon m(at+b)-K_{47},
]
[
U_4=[x_4,w]=\varepsilon(E+ak+b-1),
]
[
V_4=[w,y_4]=\varepsilon(1-E),
]
onde (K_{47}=Ab+a(1-B)).

Como (0<E<1), U4 e V4 tem o mesmo sinal (\varepsilon) exatamente quando
[
E+ak+b-1>0.
]
A interseccao e propria se e somente se D4 tambem tem sinal (\varepsilon), isto e,
[
m(at+b)>\varepsilon K_{47}.
]

## 2. A segunda condicao e exatamente beta47<1

O cruzamento (S_4\cap S_7) usa
[
D_{47}=bm-an=\varepsilon m(b+at)
]
para (v_7=(\varepsilon m,-\varepsilon tm)), e
[
\beta_{47}=\frac{K_{47}}{D_{47}}.
]
A condicao (0<\beta_{47}<1) equivale a
[
\varepsilon K_{47}>0,
qquad
\varepsilon K_{47}<m(at+b).
]
Portanto, a desigualdade obtida de (S_4\cap S_8),
[
m(at+b)>\varepsilon K_{47},
]
e precisamente a condicao superior (\beta_{47}<1), desde que se imponha tambem a positividade de (\beta_{47}).

Assim, o teste de S4 por S8 nao fornece uma nova cota independente para m: ele reutiliza uma das condicoes ja exigidas pela admissibilidade de (S_4\cap S_7).

## 3. Condicao restante de S4 por S8

A outra desigualdade,
[
\boxed{E+ak+b>1},
]
e independente da cota (\beta_{47}<1). Ela deve ser mantida no sistema. Junto com (0<E<1), implica
[
1-ak-b<E<1.
]
Se (ak+b\ge1), o limite inferior e nao positivo e a desigualdade inferior e automatica para E>0. Se (ak+b<1), ela e uma restricao efetiva.

## 4. Sinal de K47 por beta47

A positividade de (\beta_{47}) fixa o sinal de K47:
[
\operatorname{sgn}(K_{47})=\varepsilon.
]
Logo:
- ramo (\varepsilon=+1): (K_{47}>0);
- ramo (\varepsilon=-1): (K_{47}<0).

A condicao (m>A) no ramo (\varepsilon=+1), proveniente do teste de S5 por S8, continua adicional; no ramo (\varepsilon=-1), a condicao de sinal (A-\varepsilon m>0) e automatica.

## 5. Sistema consolidado sem duplicacao

As condicoes obtidas ate aqui para os cruzamentos de S8 com S4,S5,S6, combinadas com a admissibilidade de S4 x S7, sao:
[
0<E<1,qquad E+ak+b>1,
]
[
\operatorname{sgn}(K_{47})=\varepsilon,
qquad
m(at+b)>\varepsilon K_{47},
]
e, se (\varepsilon=+1), (m>A).

A desigualdade (m(at+b)>\varepsilon K_{47}) ja esta contida em (0<\beta_{47}<1); nao deve ser contada como uma nova obstrucao.

## Alcance

Nao ha eliminacao de nenhum dos dois ramos nesta etapa. O resultado e uma auditoria de dependencia entre restricoes, evitando contar duas vezes a mesma condicao. A proxima etapa deve combinar (E+ak+b>1) e (0<E<1) com a condicao de gamma47 e com os cruzamentos de S8 com S1,S2,S3.
