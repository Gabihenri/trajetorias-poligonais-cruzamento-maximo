# M8 — Condições adicionais na fronteira crítica Z=0, W=-U≠0

## Escopo

Continua-se a análise local do esqueleto-limite
\[
P_0^*=(-1,0),\ P_1^*=(1,0),\ P_2^*=P_4^*=P_5^*=P_6^*=(0,0),\
P_3^*=(2,2),\ P_7^*=(1,-1),\ P_8^*=(-1,1),
\]
com expansão
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i+O(\varepsilon^3).
\]

Na parametrização de primeira ordem já estabelecida, impõem-se
\[
Z=0,\qquad W=-U\ne0,
\]
o que equivale a
\[
r=2a+q,\quad R=A=a+q,\quad c=A-U.
\]
Os vetores de primeira ordem relevantes são
\[
\begin{aligned}
U_0&=(0,0),&U_1&=(x_1,0),&U_2&=(b,0),\\
U_3&=(x_3,x_3+q),&U_4&=(a,A),&U_5&=(a,A-U),\\
U_6&=(a,A),&U_7&=(x_7,2a+q-x_7),&
U_8&=(x_8,2a+q-x_8).
\end{aligned}
\]

Para cada par de segmentos (i,j), foram expandidos os quatro determinantes orientados
\[
[d(A,B,C),d(A,B,D),d(C,D,A),d(C,D,B)],
\]
onde A=P_{i-1}, B=P_i, C=P_{j-1}, D=P_j e
\[
d(X,Y,Z)=\det(Y-X,Z-X).
\]
Cruzamento próprio exige que o produto dos dois primeiros e o produto dos dois últimos sejam estritamente negativos (considerando o primeiro termo não nulo de cada determinante).

## Condições obtidas

### Pares (2,5) e (2,6)

Nos dois pares, os dois primeiros determinantes têm coeficientes lineares, respectivamente:
- (2,5): \(-A\) e \(U-A\);
- (2,6): \(U-A\) e \(-A\).

Logo, quando esses coeficientes são não nulos, a primeira condição de transversalidade exige
\[
A(U-A)>0.
\]

Nos dois pares, o terceiro determinante tem coeficiente linear não nulo (\(U\) ou \(-U\)), enquanto o quarto começa na ordem \(\varepsilon^2\), com coeficiente
\[
-U(a-b)\quad\text{para (2,5)},\qquad
U(a-b)\quad\text{para (2,6)}.
\]
A segunda condição de transversalidade, portanto, exige
\[
\boxed{a-b>0.}
\]
Essa conclusão é válida para U≠0, inclusive se o coeficiente quadrático correspondente também se anular? Não: se a-b=0, a ordem quadrática desaparece e é necessário examinar ordens superiores. Assim, a conclusão rigorosa é que a-b>0 é necessária quando o termo quadrático é o primeiro termo não nulo; o caso a-b=0 permanece em aberto e requer expansão de ordem superior.

### Pares (3,5) e (3,6)

Para ambos, os dois primeiros determinantes começam na ordem \(\varepsilon\), com coeficientes \(2(b+q)\) e \(2(b+q-U)\), em ordem trocada. Se ambos forem não nulos, a transversalidade exige
\[
\boxed{(b+q)(b+q-U)<0.}
\]

O terceiro determinante começa na ordem \(\varepsilon^2\), com coeficiente \(-U(a-b)\) para (3,5) e \(U(a-b)\) para (3,6); o quarto começa na ordem \(\varepsilon\), com coeficiente \(2U\) ou \(-2U\). Quando a-b≠0, as duas condições novamente dão
\[
a-b>0.
\]
Se a-b=0, os termos quadráticos se anulam e os termos de ordem superior precisam ser examinados.

### Par (6,8)

Os dois primeiros determinantes têm coeficientes lineares \(-U\) e \(U\), de modo que a primeira condição de transversalidade é satisfeita no termo dominante. O terceiro começa com \(2U\); o quarto tem coeficiente linear nulo e coeficiente quadrático
\[
-2v_{6x}+v_{7x}+v_{8x}-2v_{6y}+v_{7y}+v_{8y}.
\]
Assim, se esse coeficiente quadrático for o primeiro não nulo, a segunda condição impõe
\[
U\bigl(v_{7x}+v_{7y}+v_{8x}+v_{8y}
-2v_{6x}-2v_{6y}\bigr)<0.
\]

## Síntese lógica

No subcaso regular em que os coeficientes indicados são os primeiros termos não nulos, as condições adicionais são
\[
A(U-A)>0,\qquad
(b+q)(b+q-U)<0,\qquad
a-b>0,
\]
além da desigualdade envolvendo os componentes de \(V_6,V_7,V_8\) para o par (6,8), e das condições já obtidas anteriormente para (1,5), (1,6), (4,6) e (5,8).

Essas condições não produzem, por si sós, uma contradição algébrica. Portanto, **não se exclui a fronteira crítica** neste estágio. Os casos de anulação dos coeficientes dominantes (em particular a-b=0, A=0, A=U e b+q em {0,U}) devem ser tratados como sub-ramos separados, com expansão de ordem superior.

## Auditoria e ressalvas

1. Os coeficientes foram obtidos por expansão simbólica direta dos determinantes definidos acima.
2. As desigualdades estritas só podem ser lidas a partir do primeiro coeficiente não nulo de cada determinante; não se pode aplicar a desigualdade de ordem dominante quando esse coeficiente se anula.
3. Este documento contém condições locais necessárias para a perturbação do esqueleto indicado. Não prova existência de uma trajetória admissível completa nem impossibilidade global.
4. O resultado não altera o status de \(A_8\): permanece demonstrado apenas \(A_8\le\sqrt2/2\), com não atingimento no caso de igualdade; a determinação do supremo continua aberta.
