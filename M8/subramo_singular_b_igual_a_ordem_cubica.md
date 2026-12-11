# M8 — sub-ramo singular a=b na fronteira Z=0, W=-U≠0

**Classificação:** expansão exata até ordem cúbica para quatro determinantes críticos, sob a trajetória truncada (P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i). O resultado fornece condições necessárias compatíveis; não exclui o sub-ramo.

## 1. Contexto e hipótese singular

Mantemos o esqueleto e a parametrização de primeira ordem dos documentos anteriores:
\[
A=a+q,\quad R=A,\quad c=A-U,\quad r=2a+q,\quad U\ne0.
\]
O caso singular em foco é
\[
\boxed{b=a.}
\]
Para cada par (i,j), usamos os quatro determinantes orientados
\[
\Delta_{ij}=(d(P_{i-1},P_i,P_{j-1}),d(P_{i-1},P_i,P_j),
d(P_{j-1},P_j,P_{i-1}),d(P_{j-1},P_j,P_i)),
\]
com (d(X,Y,Z)=\det(Y-X,Z-X)). Cruzamento próprio exige produtos negativos entre as entradas 1 e 2 e entre as entradas 3 e 4.

## 2. Quatro determinantes que perdem o termo quadrático

Quando (b=a), o coeficiente de ordem 2 da quarta entrada dos pares (2,5) e (2,6), e da terceira entrada dos pares (3,5) e (3,6), é zero.

A expansão simbólica fornece o mesmo coeficiente cúbico para (2,5) e (3,5):
\[
C_+=U(v_{2x}-v_{4x})+A(v_{4x}-v_{5x}).
\]
Para (2,6) e (3,6), o coeficiente cúbico comum é
\[
C_-=U(v_{6x}-v_{2x})+A(v_{5x}-v_{6x}).
\]

Os outros determinantes do respectivo teste de lados opostos têm coeficientes lineares:
- (2,5), terceira entrada: (+U);
- (2,6), terceira entrada: (-U);
- (3,5), quarta entrada: (+2U);
- (3,6), quarta entrada: (-2U).

Portanto, se os coeficientes cúbicos acima forem os primeiros não nulos, a condição de cruzamento próprio reduz-se a
\[
\boxed{U C_+<0,\qquad U C_->0.}
\]
As quatro incidências não geram quatro condições independentes: elas repetem precisamente esses dois sinais.

## 3. Consequência

O sub-ramo (b=a) não é eliminado por esses quatro pares. As condições cúbicas são simultaneamente satisfazíveis porque (V_2,V_4,V_5,V_6) ainda oferecem graus de liberdade; por exemplo, as desigualdades são abertas e não há identidade algébrica que force (C_+) e (C_-) a terem sinais incompatíveis.

Isso não prova que exista uma trajetória admissível: ainda devem ser verificados os demais 21 pares, os termos dominantes quando outros coeficientes se anulam, a não concorrência tripla e a distinção dos pontos de cruzamento.

## 4. Limite de validade

A conclusão assume a expansão truncada com (V_i) como coeficientes de segunda ordem. Se (C_+=0) ou (C_-=0), o termo cúbico também não decide o sinal e deve-se ampliar a expansão. Não se pode inferir impossibilidade a partir da anulação simultânea de termos já calculados.

**Status:** fronteira (Z=0,W=-U\ne0,b=a) permanece aberta após este teste. O valor de (A_8) permanece indeterminado além da cota superior já demonstrada.
