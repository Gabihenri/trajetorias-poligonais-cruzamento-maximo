# Teorema — valor exato de A_26

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Enunciado

Para trajetórias admissíveis com 26 segmentos,
\[
\boxed{A_{26}=\sin\left(\frac{\pi}{13}\right),}
\]
e o supremo não é atingido.

Ponha \(h=\pi/13\).

## 1. Cota superior

Os 13 segmentos ímpares \(S_1,S_3,\ldots,S_{25}\) são dois a dois não consecutivos. Suas direções são 13 pontos distintos no círculo projetivo de comprimento \(\pi\). As 13 lacunas cíclicas somam \(\pi\), logo alguma lacuna é no máximo \(h\). Portanto
\[
A_{26}\leq\sin h.
\]

## 2. Família tangencial perturbativa

Fixe \(0<\varepsilon<h\). Para \(k=0,\ldots,12\), defina as direções
\[
\theta_{2k+1}=kh,\qquad
\theta_{2k+2}=kh+\varepsilon,
\]
e os offsets
\[
c_i=3(-1)^{i-1}.
\]
Os suportes são
\[
L_i:\quad-\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]

Ponha
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^{i-1}(\cos\theta_i,\sin\theta_i).
\]
Então
\[
L_i:\quad N_i\cdot(x,y)=3,\qquad
X_i(\tau)=3N_i+\tau U_i.
\]
Todos os suportes são tangentes ao mesmo círculo de raio 3.

Defina
\[
P_0=X_1(30),\qquad
P_i=L_i\cap L_{i+1}\quad(1\leq i\leq25),\qquad
P_{26}=X_{26}(-30).
\]

## 3. Admissibilidade da família

### 3.1 Não há paralelismo nem concorrência tripla

Os ângulos polares das normais tangenciais são
\[
\phi(A_k)=\frac{\pi}{2}+kh,\qquad
\phi(B_k)=\frac{3\pi}{2}+kh+\varepsilon,
\]
onde \(A_k=L_{2k+1}\) e \(B_k=L_{2k+2}\).

Como \(0<\varepsilon<h\), nenhum par dessas normais difere por um múltiplo de \(\pi\). Assim, quaisquer dois suportes se intersectam em um ponto finito.

Três tangentes distintas a um círculo não podem passar pelo mesmo ponto: por um ponto exterior passam no máximo duas tangentes. Logo não há concorrências triplas, e todos os pontos de interseção dos pares de suportes são distintos.

### 3.2 Ordem dos cruzamentos em cada suporte

Se \(\Delta\in(-\pi,\pi)\) é a diferença angular orientada entre as normais de dois suportes, o parâmetro da interseção na reta \(X_i\) é
\[
\tau=3\tan(\Delta/2).
\]
A função é estritamente crescente em \((-\pi,\pi)\).

A ordem circular das normais dá os seguintes intervalos:

- Para \(A_k\), \(1\leq k\leq12\), os dois suportes adjacentes na cadeia são \(B_k\), com diferença representada por \(-\pi+\varepsilon\), e \(B_{k-1}\), com diferença \(\pi-h+\varepsilon\). Todas as outras normais ficam estritamente entre essas duas.
- Para \(B_k\), \(0\leq k\leq11\), os suportes adjacentes são \(A_{k+1}\), com diferença \(-\pi+h-\varepsilon\), e \(A_k\), com diferença \(\pi-\varepsilon\). Todas as outras normais ficam estritamente entre essas duas.
- Para o suporte terminal \(A_0\), todas as outras normais ficam entre \(B_0\), em \(-\pi+\varepsilon\), e \(A_{12}\), em \(\pi-h\). O maior parâmetro não adjacente é, portanto, no máximo
  \[
  3\tan((\pi-h)/2)=3\cot(h/2)<30.
  \]
  O outro extremo da trajetória foi posto em \(\tau=30\).
- Para o suporte terminal \(B_{12}\), todas as outras normais ficam entre \(B_0\), em \(-\pi+h\), e \(A_{12}\), em \(\pi-\varepsilon\). O menor parâmetro não adjacente é, portanto, no mínimo
  \[
  -3\cot(h/2)>-30.
  \]
  O outro extremo da trajetória foi posto em \(\tau=-30\).

Como \(\tan(\pi/26)>1/10\), temos \(3\cot(\pi/26)<30\). Essa desigualdade é certificada por limites racionais no verificador M26/verificadores/verificar_M26_familia_tangencial.py.

Pela monotonicidade de \(3\tan(\Delta/2)\), todos os cruzamentos com suportes não consecutivos ficam estritamente entre os dois vértices de cada segmento, ou entre o vértice interno e o extremo escolhido nos segmentos terminais. Portanto todos os pares não consecutivos se cruzam propriamente. A ausência de concorrências triplas garante pontos distintos. A família é admissível para todo \(0<\varepsilon<h\).

## 4. Valor do funcional e limite

No círculo projetivo, as direções aparecem na ordem
\[
A_0,B_0,A_1,B_1,\ldots,A_{12},B_{12}.
\]
As lacunas são alternadamente \(\varepsilon\) e \(h-\varepsilon\). As lacunas de tamanho \(\varepsilon\) correspondem aos pares consecutivos \(S_{2k+1},S_{2k+2}\). As lacunas \(h-\varepsilon\) entre \(B_k,A_{k+1}\), \(k=0,\ldots,11\), também correspondem a pares consecutivos. A lacuna restante, entre \(B_{12}\) e \(A_0\), corresponde ao par não consecutivo \(S_{26},S_1\).

Qualquer par de direções não vizinhas na ordem circular atravessa pelo menos duas lacunas consecutivas, cuja soma é \(h\). Assim, a menor separação angular entre segmentos não consecutivos é exatamente \(h-\varepsilon\), e
\[
a(P_\varepsilon)=\sin(h-\varepsilon).
\]
Fazendo \(\varepsilon\to0^+\),
\[
A_{26}\geq\sin h.
\]
Com a cota superior,
\[
\boxed{A_{26}=\sin(\pi/13).}
\]

## 5. Não atingibilidade

Suponha que uma trajetória admissível atinja \(a(P)=\sin h\). Os 13 segmentos ímpares formam um conjunto de 13 direções com separação mútua pelo menos \(h\). Como as lacunas somam \(\pi=13h\), essas direções formam um 13-gono regular no círculo projetivo. O mesmo vale para os 13 segmentos pares.

Se a diferença de fase entre os dois conjuntos for \(\delta\in(0,h)\), existem 26 pares de direções ímpar-par vizinhas com separação angular menor que \(h\). Apenas 25 pares de segmentos são consecutivos na cadeia \(S_1,\ldots,S_{26}\). Portanto algum desses pares de direções próximas corresponderia a segmentos não consecutivos, contradizendo \(a(P)=\sin h\).

Resta a fase coincidente \(\delta=0\). Nesse caso, cada direção ocorre em um segmento ímpar e em um par. Para não haver segmentos não consecutivos paralelos, os pares coincidentes precisam ser adjacentes na cadeia. O único emparelhamento perfeito do caminho de 26 índices é
\[
(S_1,S_2),(S_3,S_4),\ldots,(S_{25},S_{26}).
\]
Em particular, \(S_1,S_2\) têm a mesma reta-suporte e compartilham \(P_1\). O segmento \(S_4\) teria de cruzar propriamente ambos, pois os pares \((S_1,S_4)\) e \((S_2,S_4)\) são não consecutivos. Uma única transversal à reta comum não pode cruzar propriamente os interiores de dois segmentos colineares adjacentes: os interiores são disjuntos ou há sobreposição colinear proibida. Contradição.

Logo o supremo não é atingido.

## 6. Verificação reproduzível

Verificador racional:
M26/verificadores/verificar_M26_familia_tangencial.py

O script certifica
\[
\sin(\pi/26)>1/10,
\]
o que implica \(\tan(\pi/26)>1/10\) e \(3\cot(\pi/26)<30\).

A demonstração geométrica das ordens de interseção está nas seções 3.1–3.2; o script verifica a única desigualdade numérica usada nos extremos.

## Conclusão

\[
\boxed{A_{26}=\sin(\pi/13),\quad\text{supremo não atingido}.}
\]


GitHub Actions — Python 3.13, PASS:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49065499579
