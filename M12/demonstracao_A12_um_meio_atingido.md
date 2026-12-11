# M12 — demonstração de A12 = 1/2, máximo atingido

## Teorema

\[
\boxed{A_{12}=\sin(\pi/6)=\frac12,}
\]
e o máximo é atingido.

## Cota superior

Os seis segmentos ímpares \(S_1,S_3,S_5,S_7,S_9,S_{11}\) são dois a dois não consecutivos. Suas seis direções módulo \(\pi\) são distintas. Os seis gaps no círculo projetivo somam \(\pi\); algum gap é no máximo \(\pi/6\). Portanto \(a(P)\leq 1/2\).

## Construção exata

Considere doze retas suporte
\[
L_i:\quad-\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad\theta_i=(i-1)\pi/12.
\]
Escolha os offsets racionais
\[
(c_1,\ldots,c_{12})=
\left(
0,-\frac{14081}{25000},-\frac{69971}{1000000},
-\frac{464979}{1000000},0,
-\frac{164903}{500000},\frac{140301}{1000000},
-\frac{181721}{1000000},\frac{156669}{500000},
-\frac{15101}{250000},\frac{377829}{1000000},
-\frac{1581}{25000}
\right).
\]
Defina \(n_i=(-\sin\theta_i,\cos\theta_i)\), \(d_i=(\cos\theta_i,\sin\theta_i)\) e \(X_i(s)=c_i n_i+s d_i\). Para \(i=1,\ldots,11\), seja \(P_i=L_i\cap L_{i+1}\). O parâmetro da interseção \(L_i\cap L_j\) em \(L_i\) é
\[
s_{ij}=\frac{c_j-c_i\cos(\theta_j-\theta_i)}
{\sin(\theta_i-\theta_j)}.
\]
Os extremos são
\[
P_0=X_1(s_{1,2}+100),\qquad
P_{12}=X_{12}(s_{12,11}-100).
\]
Logo os segmentos extremos seguem o sentido decrescente do parâmetro nas suas respectivas retas.

## Certificação de cruzamentos próprios

Para os dez segmentos internos \(S_2,\ldots,S_{11}\), os sinais de orientação dos parâmetros são
\[
(-1,+1,-1,+1,-1,+1,-1,+1,-1,+1).
\]
O verificador calcula, em aritmética algébrica exata, as duas margens orientadas entre cada interseção não consecutiva e os parâmetros dos vértices adjacentes. Todas as 190 margens são estritamente positivas.

Para cada segmento extremo, as dez interseções com retas não adjacentes ficam estritamente entre o vértice e o extremo livre. As 20 margens de interioridade e as 20 folgas em relação à extensão de comprimento 100 são estritamente positivas.

Assim, os 55 pares não consecutivos de segmentos cruzam propriamente.

## Pontos de cruzamento distintos

Para cada tripla \(i<j<k\), o determinante das três equações homogêneas das retas é não nulo. Os 220 determinantes são verificados exatamente pelo script. Logo não há concorrência tripla e os 55 pontos de cruzamento são distintos.

As direções consecutivas diferem por 15 graus, de modo que retas consecutivas não são paralelas nem coincidentes. Os segmentos são não degenerados e não há sobreposição colinear.

## Valor do funcional

As doze direções são \(0^\circ,15^\circ,\ldots,165^\circ\). Para quaisquer dois segmentos não consecutivos, a separação angular projetiva é pelo menos \(30^\circ\), e pares com diferença de dois índices realizam exatamente \(30^\circ\). Portanto
\[
a(P)=\sin30^\circ=\frac12.
\]
Com a cota superior, conclui-se \(A_{12}=1/2\), com máximo atingido.

## Reprodutibilidade

O verificador M12/verificadores/verificar_A12.py utiliza SymPy e expressões exatas em Q(sin15 graus, cos15 graus). Ele testa 190 margens internas, 20 margens de interioridade dos extremos, 20 folgas de extensão e 220 determinantes triplos. A verificação algébrica foi executada nesta investigação e todos os sinais foram confirmados. CI ainda não foi confirmado.
