# Teorema — valor exato de A_24

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Enunciado

Para trajetórias poligonais admissíveis com 24 segmentos,
\[
\boxed{A_{24}=\sin\left(\frac{\pi}{12}\right),}
\]
e o supremo não é atingido.

## 1. Cota superior

Os 12 segmentos ímpares \(S_1,S_3,\ldots,S_{23}\) são dois a dois não consecutivos. Suas direções são 12 pontos no círculo projetivo de comprimento angular \(\pi\). O menor intervalo cíclico entre esses 12 pontos não pode exceder \(\pi/12\). Logo
\[
A_{24}\leq\sin\left(\frac{\pi}{12}\right).
\]

## 2. Família perturbativa

Para \(k=0,\ldots,11\), defina
\[
\theta_{2k+1}(\varepsilon)=\frac{k\pi}{12},\qquad
\theta_{2k+2}(\varepsilon)=\frac{k\pi}{12}+\varepsilon.
\]
Os suportes são
\[
L_i(\varepsilon):\quad
-\sin\theta_i(\varepsilon)x+\cos\theta_i(\varepsilon)y=c_i,
\]
com offsets racionais fixos
\[
\begin{aligned}
(c_1,\ldots,c_{24})=(&0.00377191,-3.00396315,3.01921268,\\
&-2.99685300,2.98392992,-2.98915215,3.03912000,\\
&-2.97158757,2.97888794,-3.03796264,2.98130177,\\
&-2.99876022,2.93024908,-3.00656375,2.96262267,\\
&-3.02196802,2.98367223,-3.00948900,3.01234892,\\
&-2.96872460,2.99614396,-2.95900610,2.98004416,\\
&-2.98945470).
\end{aligned}
\]
Seja
\[
X_i(t)=c_i(-\sin\theta_i,\cos\theta_i)
+t(\cos\theta_i,\sin\theta_i).
\]
Defina os vértices internos por
\[
P_i=L_i(\varepsilon)\cap L_{i+1}(\varepsilon),
\quad i=1,\ldots,23,
\]
e os extremos por
\[
P_0=X_1(-30),\qquad P_{24}=X_{24}(-30).
\]
A trajetória é \(P_0,\ldots,P_{24}\).

## 3. Admissibilidade para epsilon suficientemente pequeno

A configuração-limite \(\varepsilon=0\) foi certificada por aritmética racional intervalar.

### 3.1 Não concorrência tripla

Para as
\[
\binom{24}{3}=2024
\]
triplas de suportes, todos os determinantes de incidência excluem zero. A margem inferior mínima para o valor absoluto é
\[
0.000320522746712134>0.
\]
Logo, por continuidade e finitude do conjunto de triplas, não há concorrências triplas para todo \(\varepsilon\) suficientemente pequeno.

### 3.2 Cruzamentos nos segmentos internos

No limite, para cada suporte interno, um dos vértices adjacentes é finito; o outro pertence ao par quase paralelo e tende a \(+\infty\) quando \(\varepsilon\to0^+\).

Os 462 cruzamentos com suportes não consecutivos ficam estritamente depois do vértice finito, com margem inferior mínima certificada
\[
22.5582211653308>0.
\]
Essas desigualdades envolvem apenas suportes com direções-base distintas e, portanto, são contínuas em \(\varepsilon=0\). Permanecem estritas para todo \(\varepsilon\) suficientemente pequeno. O outro extremo do segmento tende a \(+\infty\), pois para cada par
\[
A_k=L_{2k+1},\qquad B_k=L_{2k+2}
\]
temos
\[
c_{2k+2}-c_{2k+1}<0.
\]
Assim, o parâmetro do cruzamento de \(A_k,B_k\), medido em qualquer uma das duas retas, diverge positivamente como \(\varepsilon\to0^+\).

### 3.3 Segmentos extremos

Os 44 cruzamentos não consecutivos nos suportes extremos ficam estritamente depois do parâmetro inicial \(t=-30\), com margem inferior mínima certificada
\[
6.89756371557053>0.
\]
Por continuidade, permanecem depois do extremo fixo para \(\varepsilon\) pequeno; o outro extremo dos segmentos é o cruzamento quase paralelo, cujo parâmetro tende a \(+\infty\).

### 3.4 Conclusão de admissibilidade

Para \(0<\varepsilon<\pi/24\), as 24 direções são distintas módulo \(\pi\). As desigualdades estritas das seções anteriores garantem que todos os cruzamentos não consecutivos ficam no interior dos segmentos. A não concorrência tripla garante que os pontos de cruzamento são distintos. Não há suportes coincidentes nem sobreposição colinear.

Como há um número finito de desigualdades estritas e todos os determinantes permanecem não nulos por continuidade, existe \(\varepsilon_0>0\) tal que a família é admissível para todo
\[
0<\varepsilon<\varepsilon_0.
\]

## 4. Valor funcional

As direções seguem, na ordem projetiva,
\[
A_0,B_0,A_1,B_1,\ldots,A_{11},B_{11},
\]
com \(A_k\) em \(k\pi/12\) e \(B_k\) em \(k\pi/12+\varepsilon\).

As lacunas angulares entre \(B_k\) e \(A_{k+1}\), para \(k=0,\ldots,10\), têm tamanho \(\pi/12-\varepsilon\), mas correspondem a segmentos consecutivos. A lacuna projetiva de mesmo tamanho entre \(B_{11}\) e \(A_0\) corresponde ao par não consecutivo \(S_{24},S_1\). Todos os demais pares não consecutivos têm distância angular pelo menos \(\pi/12\). Portanto
\[
a(P_\varepsilon)=
\sin\left(\frac{\pi}{12}-\varepsilon\right).
\]
Assim,
\[
\lim_{\varepsilon\to0^+}a(P_\varepsilon)
=\sin\left(\frac{\pi}{12}\right),
\]
e, junto com a cota superior,
\[
\boxed{A_{24}=\sin\left(\frac{\pi}{12}\right).}
\]

## 5. Não atingibilidade

Suponha que uma trajetória admissível atinja a cota. Os 12 segmentos ímpares e os 12 segmentos pares formam, separadamente, conjuntos de 12 direções no círculo projetivo com separação mútua pelo menos \(\pi/12\). Cada conjunto deve, portanto, ser um 12-gono regular no círculo projetivo.

Se a diferença de fase entre os dois conjuntos for \(\delta\in(0,\pi/12)\), existem 24 pares de direções ímpar-par vizinhas com separação menor que \(\pi/12\). Como apenas 23 pares de segmentos são consecutivos na cadeia \(S_1,\ldots,S_{24}\), pelo menos um desses pares próximos é não consecutivo, contradição.

Logo a diferença de fase é zero e os conjuntos de direções coincidem. Para não haver segmentos não consecutivos paralelos, cada direção ímpar deve ser emparelhada com um segmento par adjacente. O único emparelhamento perfeito do caminho de 24 índices é
\[
(S_1,S_2),(S_3,S_4),\ldots,(S_{23},S_{24}).
\]
Em particular, \(S_1,S_2\) têm a mesma reta-suporte e compartilham o vértice \(P_1\). O segmento \(S_4\) teria de cruzar propriamente ambos em pontos distintos, o que é impossível para dois segmentos colineares adjacentes: seus interiores são disjuntos ou há sobreposição colinear.

Portanto a cota superior não é atingida. O supremo é exato, mas não é máximo.

## 6. Certificado reproduzível

Verificador:
M24/verificadores/verificar_M24_limite_parametrico.py

Execução Python 3.13:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064745180

Resultados:
- 2024/2024 determinantes de triplas excluem zero;
- 462/462 desigualdades interiores finitas são estritas;
- 44/44 desigualdades de extremos são estritas;
- 12/12 diferenças de offsets dos pares são negativas.

## Conclusão

\[
\boxed{A_{24}=\sin(\pi/12),\quad\text{supremo não atingido}.}
\]
