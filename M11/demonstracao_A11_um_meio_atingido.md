# M11 — demonstração de A11 = 1/2, máximo atingido

## Teorema

\[
\boxed{A_{11}=\sin(\pi/6)=\frac12,}
\]
e o máximo é atingido.

## Cota superior

Os seis segmentos ímpares \(S_1,S_3,S_5,S_7,S_9,S_{11}\) são dois a dois não consecutivos. Suas seis direções módulo \(\pi\) são distintas. Os seis gaps no círculo projetivo somam \(\pi\), então algum gap é no máximo \(\pi/6\). Consequentemente \(a(P)\leq\sin(\pi/6)=1/2\).

## Construção

Considere onze retas suporte
\[
L_i:\quad -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=(i-1)\pi/12.
\]
Os offsets racionais são
\[
(c_1,\ldots,c_{11})=
\left(
0,-\frac{3654}{9605},-\frac5{491},-\frac{576}{1447},0,
-\frac{421}{1167},\frac{32}{517},-\frac{2622}{9415},
\frac{1111}{6991},-\frac{1220}{7039},\frac{389}{1684}
\right).
\]
Escreva
\[
n_i=(-\sin\theta_i,\cos\theta_i),\quad
d_i=(\cos\theta_i,\sin\theta_i),\quad
X_i(s)=c_i n_i+s d_i.
\]
Defina \(P_i=L_i\cap L_{i+1}\), \(i=1,\ldots,10\). Os extremos são
\[
P_0=X_1(s_{1,2}+10),\qquad
P_{11}=X_{11}(s_{11,10}+10),
\]
onde
\[
s_{ij}=\frac{c_j-c_i\cos(\theta_j-\theta_i)}
{\sin(\theta_i-\theta_j)}
\]
é o parâmetro de \(L_i\cap L_j\) na parametrização \(X_i\). O primeiro segmento é orientado no sentido decrescente do parâmetro de \(L_1\), e o último no sentido crescente do parâmetro de \(L_{11}\).

## Cruzamentos próprios

Para as nove retas internas \(L_2,\ldots,L_{10}\), os sinais de orientação dos parâmetros são
\[
(-1,+1,-1,+1,-1,+1,-1,+1,-1).
\]
Para cada segmento interno, e cada uma das oito retas não adjacentes, os dois afastamentos orientados do parâmetro da interseção aos parâmetros dos vértices são estritamente positivos. O verificador exato testa 144 margens positivas.

Nos segmentos extremos, os nove cruzamentos de \(L_1\) com retas não adjacentes estão estritamente entre \(s_{1,2}\) e \(s_{1,2}+10\), no sentido decrescente; os nove cruzamentos de \(L_{11}\) estão entre \(s_{11,10}\) e \(s_{11,10}+10\), no sentido crescente. O verificador confirma 36 margens positivas, incluindo os limites de extensão 10.

Portanto todos os \(\binom{11}{2}-10=45\) pares não consecutivos de segmentos cruzam propriamente.

## Distinção dos pontos e ausência de concorrência tripla

Para cada tripla \(i<j<k\), o determinante da matriz das três equações homogêneas das retas é não nulo. São \(\binom{11}{3}=165\) determinantes não nulos. Logo não há três retas concorrentes e os pontos de cruzamento de pares distintos são distintos.

As direções consecutivas diferem por \(15^\circ\), portanto retas consecutivas não são paralelas nem coincidentes. Os vértices adjacentes são distintos e todos os segmentos são não degenerados.

## Valor do funcional

As onze direções módulo \(\pi\) são \(0^\circ,15^\circ,\ldots,150^\circ\). A distância angular projetiva entre quaisquer duas direções não consecutivas é pelo menos \(30^\circ\), e pares com diferença de dois índices realizam exatamente \(30^\circ\). Assim
\[
a(P)=\sin30^\circ=\frac12.
\]
Com a cota superior, conclui-se \(A_{11}=1/2\), com máximo atingido.

## Certificação e reprodutibilidade

O verificador M11/verificadores/verificar_A11.py usa SymPy e expressões algébricas exatas em \(\mathbb Q(\sin15^\circ,\cos15^\circ)\). Ele testa as 144 margens internas, as 36 margens dos segmentos extremos e os 165 determinantes triplos. A execução local nesta investigação retornou todos os testes positivos/não nulos. Não se afirma execução em CI.
