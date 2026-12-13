# M10 — auditoria da construção igualmente espaçada (alegação de máximo corrigida)

## Teorema

\[
\boxed{A_{10}=\sin(\pi/5)=\sin36^\circ
=\frac{\sqrt{10-2\sqrt5}}4,}
\]
e o máximo é atingido.

## Cota superior

Os cinco segmentos ímpares \(S_1,S_3,S_5,S_7,S_9\) são dois a dois não consecutivos. Suas direções módulo \(\pi\) são distintas. Os cinco gaps no círculo projetivo somam \(\pi\), de modo que algum gap é no máximo \(\pi/5\). Portanto \(a(P)\leq\sin(\pi/5)\).

## Construção

Considere dez retas
\[
L_i:\quad n_i\cdot(x,y)=c_i,\qquad
n_i=(-\sin\theta_i,\cos\theta_i),\quad
\theta_i=(i-1)\pi/10.
\]
Os offsets são
\[
(c_1,\ldots,c_{10})=
\left(-1,1,-1,\frac{3277}{5000},-1,
\frac{5257}{10000},-1,\frac{3277}{5000},-1,1\right).
\]
Defina \(P_i=L_i\cap L_{i+1}\), para \(i=1,\ldots,9\), e
\[
P_0=P_1+10d_1,\qquad P_{10}=P_9+10d_{10},
\quad d_i=(\cos\theta_i,\sin\theta_i).
\]
A trajetória é \(P_0,P_1,\ldots,P_{10}\).

## Certificação dos cruzamentos próprios

Na reta \(L_i\), parametrize \(X_i(s)=c_i n_i+s d_i\). Para \(i\ne j\), o parâmetro da interseção é
\[
s_{ij}=\frac{c_j-c_i\cos(\theta_j-\theta_i)}
{\sin(\theta_i-\theta_j)}.
\]
Os sinais de orientação que colocam todos os cruzamentos entre os extremos são
\[
(+1,+1,-1,+1,-1,+1,-1,+1,-1,+1).
\]
Para cada uma das oito retas internas, as diferenças orientadas entre os parâmetros dos vértices adjacentes e de cada interseção não consecutiva são estritamente positivas. A verificação exata lista 120 margens positivas: 15 por segmento interno. Para as duas retas extremas, as 16 margens de orientação também são estritamente positivas. A extensão de comprimento 10 contém todos os cruzamentos incidentes aos segmentos extremos.

Logo os 36 pares não consecutivos de segmentos cruzam propriamente no interior de ambos os segmentos.

## Distinção dos cruzamentos e não concorrência tripla

Para cada tripla \(i<j<k\), o determinante das três equações homogêneas das retas é não nulo. São 120 determinantes não nulos, verificados exatamente pelo script. Assim não há concorrência de três retas suporte. Consequentemente, os 36 pontos de cruzamento são distintos.

Como as direções consecutivas diferem por 18 graus, retas consecutivas não são paralelas nem coincidentes; os segmentos são não degenerados e não há sobreposição colinear.

## Valor do funcional

As direções são \(0^\circ,18^\circ,\ldots,162^\circ\). Para quaisquer dois índices não consecutivos, a distância angular projetiva é pelo menos \(36^\circ\), e essa distância é realizada por pares com diferença de dois índices. Portanto
\[
a(P)=\sin36^\circ.
\]
Junto com a cota superior, conclui-se \(A_{10}=\sin36^\circ\), com máximo atingido.

## Reprodutibilidade

O script M10/verificadores/verificar_A10.py usa SymPy, com expressões algébricas exatas em \(\mathbb{Q}(\sin18^\circ,\cos18^\circ)\), para verificar 120 margens internas, 16 margens extremas e 120 determinantes triplos. O resultado esperado é PASS. Não se afirma execução em CI até que exista um workflow run confirmado.

## Relação com a tentativa anterior

A tentativa com offsets puramente alternados \((-1,1,-1,1,\ldots)\) falha na condição de interioridade da última reta. A construção atual mantém as direções igualmente espaçadas, mas altera os offsets das retas 4, 6 e 8. A falha anterior era específica daquela escolha de offsets e não constituía obstrução geral para M=10.
