# Teorema — valor exato de A_28

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Enunciado

Para trajetórias admissíveis com 28 segmentos,
\[
\boxed{A_{28}=\sin\left(\frac{\pi}{14}\right),}
\]
e o supremo não é atingido.

Ponha \(h=\pi/14\).

## 1. Cota superior

Os 14 segmentos ímpares \(S_1,S_3,\ldots,S_{27}\) são dois a dois não consecutivos. Suas direções são 14 pontos distintos no círculo projetivo de comprimento \(\pi\). As 14 lacunas somam \(\pi\), logo alguma é no máximo \(h\). Portanto
\[
A_{28}\leq\sin h.
\]

## 2. Família tangencial perturbativa

Para \(k=0,\ldots,13\), defina
\[
\theta_{2k+1}=kh,\qquad
\theta_{2k+2}=kh+\varepsilon,
\qquad 0<\varepsilon<h,
\]
e os offsets
\[
c_i=3(-1)^{i-1}.
\]
Os suportes são
\[
L_i:\quad-\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]

Defina
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^{i-1}(\cos\theta_i,\sin\theta_i).
\]
Então todos os suportes têm a forma
\[
N_i\cdot(x,y)=3,\qquad X_i(\tau)=3N_i+\tau U_i,
\]
e são tangentes ao mesmo círculo de raio 3.

Os vértices internos são
\[
P_i=L_i\cap L_{i+1},\qquad i=1,\ldots,27,
\]
e os extremos são
\[
P_0=X_1(30),\qquad P_{28}=X_{28}(-30).
\]

## 3. Admissibilidade

### 3.1 Suportes distintos, sem paralelismo ou concorrência tripla

Os ângulos das normais, módulo \(\pi\), aparecem na ordem estrita
\[
A_0,B_0,A_1,B_1,\ldots,A_{13},B_{13},
\]
onde \(A_k=L_{2k+1}\) e \(B_k=L_{2k+2}\). Como \(0<\varepsilon<h\), essas 28 direções são distintas. Logo nenhum par de suportes é paralelo.

Três tangentes distintas a um círculo não podem ser concorrentes. Portanto não há concorrências triplas, e todos os cruzamentos de pares de suportes são pontos distintos.

### 3.2 Parâmetro de interseção

Se \(\Delta\in(-\pi,\pi)\) é a diferença angular principal entre as normais orientadas \(N_i,N_j\), o parâmetro da interseção em \(L_i\) é
\[
\tau_{ij}=3\tan(\Delta/2).
\]
A função é estritamente crescente em \((-\pi,\pi)\). Assim, a ordem dos parâmetros de interseção em cada suporte é a ordem circular das outras normais, cortada no ponto antipodal à normal do suporte considerado.

Para um suporte interno \(A_k\), \(1\leq k\leq13\), os suportes adjacentes da cadeia são \(B_k\) e \(B_{k-1}\). Seus parâmetros são, respectivamente,
\[
-3\cot(\varepsilon/2),\qquad
3\cot((h-\varepsilon)/2).
\]
Todas as outras normais ficam estritamente entre essas duas na ordem angular principal; pela monotonicidade de \(3\tan(\Delta/2)\), todos os cruzamentos não consecutivos ficam entre os parâmetros dos dois vértices.

Para um suporte interno \(B_k\), \(0\leq k\leq12\), os suportes adjacentes são \(A_k\) e \(A_{k+1}\), com parâmetros
\[
3\cot(\varepsilon/2),\qquad
-3\cot((h-\varepsilon)/2).
\]
Novamente, todas as demais normais ficam entre esses limites angulares, e os cruzamentos não consecutivos ficam entre os dois vértices.

### 3.3 Segmentos terminais

No suporte terminal \(A_0\), o único vértice da cadeia é a interseção com \(B_0\). Todos os cruzamentos com os outros suportes têm parâmetros estritamente maiores que o parâmetro desse vértice. O maior parâmetro não consecutivo é limitado por
\[
3\tan((\pi-h)/2)=3\cot(h/2).
\]
Como \(h/2=\pi/28\),
\[
3\cot(\pi/28)<30.
\]
Logo todos esses cruzamentos ficam entre o vértice e o extremo \(P_0=X_1(30)\).

Simetricamente, no suporte terminal \(B_{13}\), todos os cruzamentos não consecutivos ficam estritamente entre o extremo \(P_{28}=X_{28}(-30)\) e o vértice interno.

A desigualdade \(3\cot(\pi/28)<30\) equivale a \(\tan(\pi/28)>1/10\) e é certificada por limites racionais no script M28/verificadores/verificar_M28_familia_tangencial.py.

Concluímos que todos os pares de segmentos não consecutivos se cruzam propriamente, em pontos distintos. A família é admissível para todo \(0<\varepsilon<h\).

## 4. Valor funcional e limite

No círculo projetivo, as direções aparecem na ordem
\[
A_0,B_0,A_1,B_1,\ldots,A_{13},B_{13}.
\]
As lacunas alternam entre \(\varepsilon\) e \(h-\varepsilon\). As lacunas \(\varepsilon\) correspondem a pares de segmentos consecutivos \((S_{2k+1},S_{2k+2})\). As lacunas \(h-\varepsilon\) entre \(B_k,A_{k+1}\), \(k=0,\ldots,12\), também correspondem a segmentos consecutivos. A lacuna restante, entre \(B_{13}\) e \(A_0\), corresponde ao par não consecutivo \(S_{28},S_1\).

Qualquer par de direções não vizinhas atravessa pelo menos duas lacunas consecutivas, cuja soma é \(h\). Portanto a menor separação angular entre direções de segmentos não consecutivos é \(h-\varepsilon\), e
\[
a(P_\varepsilon)=\sin(h-\varepsilon).
\]
Fazendo \(\varepsilon\to0^+\),
\[
A_{28}\geq\sin h.
\]
Com a cota superior,
\[
\boxed{A_{28}=\sin(\pi/14).}
\]

## 5. Não atingibilidade

Suponha que uma trajetória admissível atinja \(a(P)=\sin h\). Os 14 segmentos ímpares formam 14 direções com separação mútua pelo menos \(h\), portanto formam um 14-gono regular no círculo projetivo. O mesmo vale para os 14 segmentos pares.

Se a diferença de fase entre os dois conjuntos for \(\delta\in(0,h)\), há 28 pares de direções ímpar-par vizinhas com separação menor que \(h\). Como somente 27 pares de segmentos são consecutivos na cadeia \(S_1,\ldots,S_{28}\), pelo menos um par próximo é não consecutivo, contradição.

Resta a fase coincidente. Nesse caso, cada direção aparece uma vez em um segmento ímpar e uma vez em um par. Para não haver segmentos não consecutivos paralelos, cada par coincidente precisa ser adjacente. O único emparelhamento perfeito do caminho de 28 índices é
\[
(S_1,S_2),(S_3,S_4),\ldots,(S_{27},S_{28}).
\]
Em particular, \(S_1,S_2\) são colineares e adjacentes. O segmento \(S_4\) teria de cruzar propriamente ambos, o que é impossível para dois segmentos colineares adjacentes: seus interiores são disjuntos ou há sobreposição colinear proibida.

Logo o supremo não é atingido.

## 6. Verificação reproduzível

Verificador racional: M28/verificadores/verificar_M28_familia_tangencial.py

Ele certifica \(3\cot(\pi/28)<30\), a margem usada nos dois suportes terminais.

## Conclusão

\[
\boxed{A_{28}=\sin(\pi/14),\quad\text{supremo não atingido}.}
\]


## 7. Verificação automatizada

GitHub Actions — Python 3.13, PASS:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49065797686
