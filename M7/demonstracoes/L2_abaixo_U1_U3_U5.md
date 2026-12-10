# Comparações de L2 com U1, U3 e U5

Considere
\[
L_2=\frac{a(v-q)+h(r-v)}{r-q},
\]
e
\[
U_1=\frac{bv}{s},\quad
U_3=\frac{b(v-1)}{s-1},\quad
U_5=\frac vp.
\]
As condições das cadeias incluem
\[
W=a(q-s)+b(r-q)+h(s-r)>0,
\]
\[
C=h(r-1)-a(q-1)>0,
\]
\[
hr-aq>0,\qquad r-ap>0,
\]
além de \(0<p<1<q<r<s<v\) e \(a,b,h>0\) quando usados abaixo.

## 1. Prova de L2 < U1

Como o denominador comum é positivo, basta provar que o numerador de \(U_1-L_2\) é positivo. Ele é
\[
N_{21}=as(q-v)+bv(r-q)+hs(v-r).
\]
A identidade
\[
N_{21}=vW+(s-v)(aq-hr)
\]
é obtida por expansão. Temos \(vW>0\). Além disso, \(s-v<0\) e \(aq-hr<0\), pela condição \(hr-aq>0\). Portanto \(N_{21}>0\), isto é,
\[
\boxed{L_2<U_1}.
\]

## 2. Prova de L2 < U3

O numerador de \(U_3-L_2\) é
\[
\begin{aligned}
N_{23}={}&aqs-aq-asv+av-bqv+bq+brv-br\\
&-hrs+hr+hsv-hv.
\end{aligned}
\]
Por expansão,
\[
\boxed{N_{23}=(v-1)W+(v-s)C}.
\]
Como \(v-1>0\), \(v-s>0\), \(W>0\) e \(C>0\), concluímos
\[
\boxed{L_2<U_3}.
\]

## 3. Prova de L2 < U5

O numerador de \(U_5-L_2\) é
\[
N_{25}=apq-apv-hpr+hpv-qv+rv.
\]
Reagrupando,
\[
\boxed{N_{25}=(v-q)(r-ap)+q(r-q)+hp(v-r)}.
\]
Os três termos são positivos: \(v>q\), \(r-ap>0\) (condição C3:125), \(r>q\), \(h,p>0\) e \(v>r\). Assim,
\[
\boxed{L_2<U_5}.
\]

## Situação após esta rodada

Ficam demonstradas cinco das sete comparações de \(L_2\) com os limites superiores:
\[
L_2<U_1,\ U_3,\ U_4,\ U_5,\ U_6,\ U_7.
\]
A comparação ainda não resolvida é
\[
\boxed{L_2<U_2}.
\]
A prova de \(L_2<U_2\) não é afirmada neste documento.
