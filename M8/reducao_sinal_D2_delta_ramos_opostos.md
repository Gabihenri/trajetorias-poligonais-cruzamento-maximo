# M8 — reducao do sinal de D2 pela separacao delta=k-rho

## Hipoteses ja estabelecidas

Nos ramos sobreviventes do teste de S6:
[
v_7=\varepsilon m(1,-t),\quad
v_8=-\varepsilon r(1,-k),\quad
\varepsilon(k-t)=|k-t|.
]
Os testes de S3-S6 fornecem
[
0<H<k,qquad H=E+ak+b-1,
]
onde
[
E=kA+B-m|k-t|.
]
O cruzamento de S2 pela semirreta S8 exige
[
X(k-\rho)>k-H.
]
Como o lado direito e positivo e X>0, necessariamente
[
\boxed{\delta:=k-\rho>0.}
]
Assim (0<\rho<k) e (0<\delta<k).

## 1. Identidade exata para D2

O determinante orientado de S2 visto de P7 e
[
D_2=X[A\rho+B+a\rho+b-\rho-1+\varepsilon m(t-\rho)].
]
Substituindo (ho=k-\delta) e usando
[
H=kA+B+ak+b-1+\varepsilon m(t-k),
]
obtemos a identidade exata
[
oxed{
\frac{D_2}{X}=H+\delta(1-a-A+\varepsilon m).
}
]
O cruzamento proprio exige (operatorname{sgn}D_2=\varepsilon).

## 2. Ramo epsilon=+1

Neste ramo (t<k), e o teste de S5 ja exige (m>A). Portanto
[
1-a-A+m>1-a>0.
]
Como H>0 e delta>0,
[
D_2/X=H+\delta(1-a-A+m)>0.
]
Logo a condicao de sinal de D2 e automatica no ramo positivo. Ela nao acrescenta uma obstrucao.

## 3. Ramo epsilon=-1

Neste ramo (t>k). A condicao requerida e (D_2<0), isto e,
[
H+\delta(1-a-A-m)<0.
]
Equivale a
[
oxed{
a+A+m>1,qquad
\delta>\frac{H}{a+A+m-1}.
}
]
Como tambem (0<\delta<k), uma condicao necessaria adicional e
[
oxed{H<k(a+A+m-1).}
]
Esta restricao nao e ainda uma contradicao: os parametros centrais e m nao foram limitados suficientemente para decidir a desigualdade.

## 4. Combinacao com o intervalo dos testes S1 e S2

A condicao de S2 tambem exige
[
X\delta>k-H.
]
Portanto, no ramo negativo:
[
oxed{
\max\left\{
\frac{H}{a+A+m-1},\frac{k-H}{X}
\right\}<\delta<k.
}
]
No ramo positivo, a condicao de sinal de D2 e automatica e resta
[
\frac{k-H}{X}<\delta<k.
]
A existencia do intervalo no ramo positivo requer (X>(k-H)/k); no ramo negativo, requer simultaneamente
[
a+A+m>1,quad H<k(a+A+m-1),quad X>\frac{k-H}{k}.
]
Estas sao condicoes necessarias para os testes considerados, nao suficientes para a trajetoria completa.

## 5. Alcance

O sinal de D2 separa os ramos de forma assimetrica:
- (\varepsilon=+1): automatico, devido a (m>A);
- (\varepsilon=-1): fornece uma cota inferior nova para delta.

O sinal de D1 ainda precisa ser combinado com esta reducao. Nao foi obtida eliminacao global de nenhum ramo.
