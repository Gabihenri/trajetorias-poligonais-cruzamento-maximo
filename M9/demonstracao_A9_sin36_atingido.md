# M9 — construção exata que atinge a cota superior

## Teorema

Para nove segmentos,
\[
\boxed{A_9=\sin(\pi/5)=\sin36^\circ,}
\]
e o máximo é atingido.

## Cota superior

Os cinco segmentos ímpares \(S_1,S_3,S_5,S_7,S_9\) são dois a dois não consecutivos. Suas cinco direções módulo \(\pi\) são distintas. Os cinco gaps cíclicos somam \(\pi\), portanto algum gap é no máximo \(\pi/5\). Como o funcional toma o mínimo sobre todos os pares não consecutivos, \(a(P)\leq\sin(\pi/5)\).

## Construção

Considere nove retas suporte
\[
L_i:\quad -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=(i-1)\pi/10,\quad i=1,\ldots,9,
\]
com offsets racionais
\[
(c_1,\ldots,c_9)=
\left(\frac{819}{1000},-1,1,-1,1,-1,1,-1,\frac{819}{1000}\right).
\]

Defina \(P_i=L_i\cap L_{i+1}\), para \(i=1,\ldots,8\), e os extremos
\[
P_0=P_1-10(1,0),\qquad
P_9=P_8+10(-\cos(\pi/5),\sin(\pi/5)).
\]
Então \(S_i=P_{i-1}P_i\subset L_i\).

## Certificação de cruzamentos próprios

Na reta \(L_i\), use a parametrização
\[
X_i(s)=c_i n_i+s d_i,\quad
n_i=(-\sin\theta_i,\cos\theta_i),\quad
d_i=(\cos\theta_i,\sin\theta_i).
\]
A interseção \(L_i\cap L_j\) tem parâmetro
\[
s_{ij}=\frac{c_j-c_i(n_j\cdot n_i)}{n_j\cdot d_i}.
\]
Para cada segmento interno \(S_i\), \(i=2,\ldots,8\), a ordem dos parâmetros dos extremos é alternada: o sinal de \(s_{i,i+1}-s_{i,i-1}\) é \((-1)^i\). A verificação algébrica exata mostra que, para todo \(j\) com \(|i-j|\geq2\), o parâmetro \(s_{ij}\) fica estritamente entre os parâmetros dos dois extremos. Foram verificados 91 valores estritamente positivos: 13 desigualdades por cada um dos sete segmentos internos.

Para \(S_1\) e \(S_9\), os extremos foram estendidos por comprimento 10. Os 14 cruzamentos incidentes a esses segmentos ficam estritamente entre seus extremos; os 28 testes de margem são positivos. Logo todos os 28 pares não consecutivos de segmentos cruzam propriamente.

## Distinção dos cruzamentos e ausência de concorrência tripla

Para cada tripla \(i<j<k\), foi verificado exatamente que
\[
\det\begin{pmatrix}
-\sin\theta_i&\cos\theta_i&-c_i\\
-\sin\theta_j&\cos\theta_j&-c_j\\
-\sin\theta_k&\cos\theta_k&-c_k
\end{pmatrix}\ne0.
\]
Há 84 determinantes não nulos. Portanto não há concorrência de três retas suporte. Em particular, os 28 pontos de cruzamento correspondentes aos 28 pares não consecutivos são distintos. Os ângulos consecutivos diferem por 18 graus, então não há segmentos consecutivos colineares nem degenerados.

## Valor do funcional

As nove direções são \(0,18,36,54,72,90,108,126,144\) graus. Para todo par não consecutivo, a separação angular projetiva é pelo menos 36 graus; o par \(S_1,S_3\) (e outros pares de mesma diferença de dois índices) realiza exatamente 36 graus. Assim
\[
a(P)=\sin36^\circ.
\]
Com a cota superior, conclui-se \(A_9=\sin36^\circ\), com máximo atingido.

## Reprodutibilidade e escopo

O verificador M9/verificadores/verificar_A9.py usa SymPy e expressões algébricas exatas para testar as 91 margens internas, as 28 margens dos segmentos extremos e os 84 determinantes triplos. A execução em checkout limpo do GitHub Actions foi aprovada em 11/12/2026, no run [48875885405](https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/48875885405). O workflow executou o verificador com SymPy, incluindo os testes de alinhamento dos dois extremos.

A construção prova o caso \(M=9\). Não prova, por si só, uma fórmula geral para \(A_M\).
