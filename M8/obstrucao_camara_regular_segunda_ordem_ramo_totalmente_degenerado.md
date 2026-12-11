# M=8 — ramo totalmente degenerado: obstrução da câmara regular de segunda ordem

**Classificação:** obstrução rigorosa para a câmara em que os coeficientes quadráticos listados são todos não nulos. Não elimina ainda as fronteiras singulares desses coeficientes, que exigem ordens superiores.

## 1. Ramo de primeira ordem totalmente degenerado

A classificação anterior mostrou que
\[
U=W=Z=0\quad\Longrightarrow\quad A=c=R=0.
\]
Com a notação da parametrização,
\[
q=-a,\qquad c=0,\qquad r=a.
\]
Assim, os vetores de primeira ordem são
\[
\begin{aligned}
U_0&=(0,0),&U_1&=(x_1,0),&U_2&=(b,0),\\
U_3&=(x_3,x_3-a),&U_4&=(a,0),&U_5&=(a,0),\\
U_6&=(a,0),&U_7&=(x_7,a-x_7),&U_8&=(x_8,a-x_8).
\end{aligned}
\]

## 2. Primeira redução: b=a

Para o par não consecutivo (3,5), os dois primeiros determinantes têm, em primeira ordem, o mesmo coeficiente
\[
-2(a-b).
\]
Se \(a-b\ne0\), seu produto é positivo, contrariando o cruzamento próprio. Portanto:
\[
\boxed{b=a.}
\]
A mesma condição é compatível com o par (3,6). A partir daqui, escrevemos
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i+O(\varepsilon^3),
\qquad V_i=(v_{ix},v_{iy}).
\]

## 3. Coeficientes quadráticos relevantes

Defina as coordenadas lineares
\[
L_i=v_{ix}-v_{iy},\qquad K_i=v_{ix}+v_{iy},\]
e a média
\[
M=K_7+K_8.
\]

O recálculo simbólico dos determinantes fornece:

### Par (5,7)
Os quatro primeiros termos não nulos aparecem nas ordens
\[
(4,2,2,2),
\]
com coeficientes
\[
\bigl(C_{456},\ K_4-K_5,\ K_4-K_6,\ K_5-K_6\bigr),
\]
onde
\[
C_{456}=\det(V_5-V_4,V_7-V_4)
\]
não é a expressão correta para esta entrada; a expressão exata é
\[
C_{456}=\det(V_5-V_4,V_6-V_4).
\]
Em particular, a condição do segundo par de extremos impõe, se os dois coeficientes quadráticos forem não nulos,
\[
\boxed{(K_4-K_6)(K_5-K_6)<0,}
\]
isto é, \(K_6\) fica estritamente entre \(K_4\) e \(K_5\).

### Par (5,8)
Os coeficientes quadráticos do terceiro e quarto determinantes são
\[
M-2K_4,\qquad M-2K_5.
\]
Logo, na câmara em que ambos são não nulos, o cruzamento próprio exige
\[
\boxed{(M-2K_4)(M-2K_5)<0.}
\]
Portanto \(M/2\) fica estritamente entre \(K_4\) e \(K_5\).

### Par (6,8)
Os coeficientes quadráticos do terceiro e quarto determinantes são
\[
M-2K_5,\qquad M-2K_6.
\]
Assim,
\[
\boxed{(M-2K_5)(M-2K_6)<0,}
\]
e \(M/2\) fica estritamente entre \(K_5\) e \(K_6\).

## 4. Contradição na câmara regular

As três condições exigem simultaneamente:
- \(K_6\) estritamente entre \(K_4\) e \(K_5\);
- \(M/2\) estritamente entre \(K_4\) e \(K_5\);
- \(M/2\) estritamente entre \(K_5\) e \(K_6\).

Mas os intervalos abertos \((K_4,K_5)\) e \((K_5,K_6)\) são disjuntos quando \(K_6\) está estritamente entre \(K_4\) e \(K_5\). Logo não existe tal \(M/2\).

Portanto:
\[
\boxed{\text{não existe câmara regular de segunda ordem neste ramo.}}
\]

## 5. Limite lógico — fronteiras ainda abertas

A contradição acima pressupõe que os coeficientes quadráticos usados para decidir os sinais sejam não nulos. Se algum deles se anular, o determinante correspondente pode ser decidido por ordem cúbica ou superior. Os casos singulares incluem:
\[
K_4=K_5,\quad K_5=K_6,\quad K_4=K_6,
\]
ou
\[
M=2K_4,\quad M=2K_5,\quad M=2K_6.
\]
Essas fronteiras não podem ser descartadas por continuidade, pois os cruzamentos próprios exigem desigualdades estritas em cada configuração finita, mas os coeficientes dominantes podem mudar de ordem.

**Conclusão:** foi eliminada a câmara regular de segunda ordem do ramo \(U=W=Z=0\). A prova global do ramo ainda depende da classificação das fronteiras singulares acima e da expansão de ordem superior correspondente.
