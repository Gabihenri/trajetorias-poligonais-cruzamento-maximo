# M8 — identidade assinada para a ordem dos cruzamentos em S7 e S8

## 1. Coordenadas e convencoes

Sejam \(\ell_1,\ell_4\) os suportes de S1 e S4, e
\[
O=\ell_1\cap\ell_4.
\]
As direcoes nao sao paralelas no regime angular-limite. Escolha vetores diretores \(e_1,e_4\) para essas retas, com \([e_1,e_4]\ne0\), e origem O.

Para j=7,8, escreva
\[
X_j=S_1\cap S_j=x_j e_1,\qquad
Y_j=S_4\cap S_j=y_j e_4.
\]
Sejam \(\tau_{1j}\in(0,1)\) e \(\tau_{4j}\in(0,1)\) os parametros de Xj e Yj medidos nos segmentos Sj a partir de seus respectivos vertices iniciais. Como
\[
Y_j-X_j=(\tau_{4j}-\tau_{1j})v_j,
\]
tomando determinante com e1 obtemos
\[
y_j[e_1,e_4]=(\tau_{4j}-\tau_{1j})[e_1,v_j].
\]
Portanto:
\[
\boxed{
\tau_{4j}-\tau_{1j}
=\frac{y_j[e_1,e_4]}{[e_1,v_j]}.
}
\]
A formula e valida porque o cruzamento proprio implica \([e_1,v_j]\ne0\).

## 2. Comparacao dos dois segmentos

Para j=7 e j=8:
\[
\boxed{
\frac{\tau_{47}-\tau_{17}}{\tau_{48}-\tau_{18}}
=
\frac{y_7}{y_8}
\frac{[e_1,v_8]}{[e_1,v_7]},
}
\]
quando \(y_8\ne0\). A forma sem divisao por y8 e a identidade cruzada
\[
(\tau_{47}-\tau_{17})y_8[e_1,v_7]
=(\tau_{48}-\tau_{18})y_7[e_1,v_8].
\]

## 3. O que a identidade permite concluir

- A ordem dos dois cruzamentos em Sj e determinada pelo sinal de \(y_j/[e_1,v_j]\), uma vez fixada a orientacao de e1,e4.
- Os sinais de \(y_7,y_8\) e dos determinantes \([e_1,v_7],[e_1,v_8]\) ainda nao foram determinados pelas desigualdades ja reduzidas.
- Logo, nao se pode eliminar nenhum dos quatro estratos de ordem apenas com esta identidade.
- A identidade conecta os dois estratos e pode ser combinada com as expressoes explicitas de \(v_7,v_8\), sem assumir sinais.

## 4. Aplicacao ao ramo p>0

Na parametrizacao corrente, \(e_1=v_1\), \(e_4=v_4\), e
\[
[v_1,v_4]= -pb+\lambda\rho Xa.
\]
Assim:
\[
\boxed{
\tau_{4j}-\tau_{1j}
=\frac{y_j(-pb+\lambda\rho Xa)}{[v_1,v_j]},
\quad j=7,8.
}
\]
Observe que o sinal de \([v_1,v_4]\) nao e conhecido: nao se deve pressupor que seja positivo ou negativo. Os denominadores sao exatamente
\[
[v_1,v_7]=pn+\lambda\rho Xm,
\quad
[v_1,v_8]=ps+\lambda\rho Xr.
\]
Esta expressao transforma cada escolha de ordem em uma desigualdade de sinal explicita:
\[
\operatorname{sgn}(\tau_{4j}-\tau_{1j})
=\operatorname{sgn}\left(
\frac{y_j(-pb+\lambda\rho Xa)}{[v_1,v_j]}
\right).
\]

## 5. Limite da etapa e proximo passo

A identidade e exata, mas ainda nao fixa os sinais de y7,y8 nem dos dois denominadores. O proximo passo e expressar y7,y8 pelas coordenadas dos cruzamentos em S4 e usar as condicoes de cruzamento proprio em S4×S7 e S4×S8. A analise deve ser feita por casos de sinal do fator comum \([v_1,v_4]\), sem descartar nenhum caso antecipadamente.
