# M12 — testemunha exata com valor sin(29°)

## Resultado certificado

Esta construção fornece a cota inferior rigorosa
\[
\boxed{A_{12}\geq\sin(29^\circ).}
\]
Ela não prova que o supremo seja \(1/2\). Com a obstrução anterior à atingibilidade, o estado atual fica
\[
\sin(29^\circ)\leq A_{12}\leq\frac12,
\qquad\text{e }1/2\text{ não é atingido.}
\]

## Retas e direções

Para \(k=0,\ldots,11\), defina
\[
\theta_{k+1}=
\begin{cases}
15k^\circ,&k\text{ par},\\
15(k-1)^\circ+1^\circ,&k\text{ ímpar}.
\end{cases}
\]
Equivalentemente, a sequência é
\[
(0,1,30,31,60,61,90,91,120,121,150,151)^\circ.
\]
As retas suporte são
\[
L_i:\ -\sin\theta_i\,x+\cos\theta_i\,y=c_i,
\]
com
\[
(c_1,\ldots,c_{12})=
\left(0,-1,\frac{1001}{1000},-1,\frac{1001}{1000},
-1,1,-1,1,-1,1,-1\right).
\]

Defina \(n_i=(-\sin\theta_i,\cos\theta_i)\), \(d_i=(\cos\theta_i,\sin\theta_i)\) e \(X_i(s)=c_i n_i+s d_i\). Os vértices \(P_i=L_i\cap L_{i+1}\), \(i=1,\ldots,11\), são determinados pelas interseções adjacentes. O parâmetro de \(L_i\cap L_j\) em \(L_i\) é
\[
s_{ij}=\frac{c_j-c_i\cos(\theta_j-\theta_i)}
{\sin(\theta_i-\theta_j)}.
\]
Os extremos são escolhidos por
\[
P_0=X_1(s_{1,2}-150),\qquad
P_{12}=X_{12}(s_{12,11}-150).
\]

## Certificação exata

O script SymPy verifica em \(\mathbb Q(\sin1^\circ,\cos1^\circ,\sin15^\circ,\cos15^\circ)\), por decisões algébricas exatas:

- 180 margens estritamente positivas que colocam as interseções não adjacentes no interior dos dez segmentos internos;
- 20 margens estritamente positivas para as interseções não adjacentes nos dois segmentos extremos;
- 20 folgas estritamente positivas para o comprimento paramétrico 150 dos extremos;
- 220 determinantes de triplas não nulos, excluindo concorrências triplas;
- direções consecutivas distintas, logo segmentos consecutivos não colineares.

Portanto todos os 55 pares de segmentos não consecutivos cruzam propriamente, em pontos distintos. Os segmentos são não degenerados.

## Valor angular

Entre as doze direções acima, a menor separação projetiva entre pares não consecutivos é \(29^\circ\), realizada, por exemplo, por \(S_1\) e \(S_{12}\). Assim
\[
a(P)=\sin29^\circ.
\]
A construção é uma testemunha admissível exata, não apenas uma aproximação numérica.

## Interpretação

A testemunha melhora a cota inferior de M12 e deixa uma lacuna angular de apenas um grau em relação à cota superior. Ainda não há prova de uma família com \(a(P_\varepsilon)\to1/2\). A sequência de ângulos sugere uma perturbação em que os pares consecutivos de direções coalescem no limite; porém a admissibilidade geométrica e a não concorrência precisam ser certificadas uniformemente para uma família inteira antes de concluir \(A_{12}=1/2\).
