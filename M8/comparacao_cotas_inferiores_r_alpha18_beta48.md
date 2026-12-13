# M8 — comparacao exata das duas cotas inferiores para r

## 1. Cota de (1,8)

No cone angular (v_7=(m,-tm)), (v_8=(r,-kr)), com (pk-L>0), a condicao (C) de interioridade de alpha18 e:
[
Z:=L(C_x+m)+p(C_y-tm)>0.
]
A condicao (D), juntamente com (C), equivale a:
[
\boxed{r>r_{18}:=\frac{Z}{pk-L}.}
]
Portanto a cota inferior de r proveniente de (1,8) e sempre positiva.

## 2. Cota de (4,8)

A interioridade de beta48 fornece:
[
K_0:=a+bA-aB-m(at+b)>0
]
e
[
\boxed{r>r_{48}:=\frac{K_0}{b+ak}.}
]

Logo as condicoes alpha18 e beta48 exigem:
[
\boxed{r>\max\{r_{18},r_{48}\}.}
]
Nao ha liberdade para normalizar r independentemente, pois r e o comprimento de (v_8) na escala comum da trajetoria.

## 3. Comparacao por um unico polinomio

Como os denominadores sao positivos, a ordem das cotas e determinada por:
[
\Delta_r:=Z(b+ak)-K_0(pk-L).
]
- Se \(\Delta_r>0\), entao (r_{18}>r_{48}).
- Se \(\Delta_r<0\), entao (r_{48}>r_{18}).
- Se \(\Delta_r=0\), as cotas coincidem.

Com (C_x=-(h+A)), (C_y=1-b-B+\rho X), a expressao exata e:
[
\begin{aligned}
\Delta_r={}&-ALak-Abkp-BLa-Bbp-Lahk+Lakm-Lamt+La\
&-Lbh+Xakp\rho+Xbp\rho-abkp-b^2p+b kmp-bmpt+bp.
\end{aligned}
]
Esta expansao e apenas uma forma polinomial; a definicao fatorada de \(\Delta_r\) e preferivel para evitar erros.

## 4. O que foi e nao foi provado

Foi provado que ambas as condicoes impõem cotas inferiores estritas positivas para o mesmo comprimento r. Ainda nao foi provado que uma cota domina a outra em todo o dominio central, nem que a combinacao com (A),(B) e com gamma48 torne o intervalo impossivel.

O proximo passo e testar o sinal de \(\Delta_r\) sob as desigualdades de interioridade ja obtidas, e nao sobre as condicoes centrais isoladas.
