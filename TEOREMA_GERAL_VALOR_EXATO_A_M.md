# Teorema geral — valor exato do funcional angular

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Teorema

Seja \(M\geq3\), e seja \(A_M\) o supremo do funcional
\[
a(P)=\min_{j-i\geq2}|\sin(\theta_i-\theta_j)|
\]
sobre trajetórias poligonais admissíveis com \(M\) segmentos. Então, escrevendo \(n=\lceil M/2\rceil\),
\[
\boxed{A_M=\sin\left(\frac{\pi}{n}\right)
=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right).}
\]
Além disso:
- se \(M\) é ímpar, o máximo é atingido;
- se \(M\) é par, o supremo não é atingido.

A demonstração é construtiva e usa suportes tangentes a um círculo.

---

## 1. Cota superior universal

As direções dos segmentos são pontos no círculo projetivo \(\mathbb{RP}^1\), de comprimento angular \(\pi\). Em uma trajetória admissível, quaisquer dois segmentos não consecutivos se cruzam propriamente; portanto suas direções não podem ser paralelas. Em particular, os \(n=\lceil M/2\rceil\) segmentos ímpares
\[
S_1,S_3,S_5,\ldots
\]
têm direções distintas, pois são dois a dois não consecutivos.

Ordene essas \(n\) direções no círculo projetivo. As \(n\) lacunas cíclicas somam \(\pi\), logo alguma lacuna tem tamanho no máximo \(\pi/n\). Seus extremos correspondem a dois segmentos ímpares, portanto não consecutivos. Como \(\pi/n\leq\pi/2\),
\[
a(P)\leq\sin(\pi/n).
\]
Assim,
\[
\boxed{A_M\leq\sin(\pi/n).}
\]

## 2. Lema geométrico das tangentes

Considere uma sequência de ângulos \(\theta_i\) e offsets \(c_i=3(-1)^{i-1}\). Defina os suportes
\[
L_i:\quad-\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]
Ponha
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
V_i=(-1)^i(\cos\theta_i,\sin\theta_i).
\]
Então
\[
L_i:\quad N_i\cdot(x,y)=3,\qquad
X_i(\tau)=3N_i+\tau V_i.
\]
O vetor \(V_i\) é a rotação positiva de \(90^\circ\) de \(N_i\). Todos os suportes são tangentes ao círculo de centro na origem e raio 3.

Se \(\Delta\in(-\pi,\pi)\) é a diferença angular principal entre as normais \(N_i,N_j\), então
\[
N_j=\cos\Delta\,N_i+\sin\Delta\,V_i.
\]
Substituindo \(X_i(\tau)\) na equação \(N_j\cdot(x,y)=3\), obtemos
\[
3\cos\Delta+\tau\sin\Delta=3,
\qquad
\boxed{\tau_{ij}=3\tan(\Delta/2).}
\]
A função \(\Delta\mapsto3\tan(\Delta/2)\) é estritamente crescente em \((-\pi,\pi)\). Logo a ordem angular das normais determina a ordem dos pontos de interseção em cada suporte.

Três tangentes distintas a um círculo não podem ser concorrentes: por um ponto exterior passam no máximo duas tangentes. Portanto, se os suportes são dois a dois não paralelos, todos os pontos de interseção dos pares de suportes são distintos.

---

## 3. Caso ímpar: o máximo é atingido

Seja \(M=2n-1\), com \(n\geq2\), e ponha \(D=2n=M+1\). Escolha
\[
\theta_i=(i-1)\frac{\pi}{D},\qquad
c_i=3(-1)^{i-1},\qquad i=1,\ldots,D-1.
\]
Use os suportes e a parametrização do Lema 2. Defina
\[
R=4\cot\left(\frac{\pi}{D}\right),
\]
\[
P_i=L_i\cap L_{i+1}\quad(1\leq i\leq D-2),
\qquad
P_0=X_1(R),\quad P_{D-1}=X_{D-1}(-R).
\]

### 3.1 Todos os cruzamentos não consecutivos ficam nos segmentos

O ângulo da normal \(N_i\) é
\[
\phi_i=\frac{\pi}{2}+(i-1)\frac{(D+1)\pi}{D}.
\]
Para \(m=j-i\), a diferença angular é \((D+1)m\pi/D\). Seja \(r_m\) o representante assinado de \((D+1)m\) módulo \(2D\), escolhido em \([-D,D]\). O parâmetro da interseção é
\[
\tau_{ij}=3\tan\left(\frac{r_m\pi}{2D}\right).
\]

Para \(m=1\), \(r_m=1-D\); para \(m=-1\), \(r_m=D-1\). Portanto os dois vértices adjacentes de cada suporte interno têm parâmetros
\[
\pm3\cot\left(\frac{\pi}{2D}\right).
\]

Para \(2\leq |m|\leq D-2\), a identidade de resíduos é:
\[
r_m=
\begin{cases}
m,&m\text{ par},\\
m-D,&m\text{ ímpar},
\end{cases}
\quad(m>0),
\]
e \(r_{-m}=-r_m\). Consequentemente \(|r_m|\leq D-2\), e
\[
|\tau_{ij}|
\leq3\tan\left(\frac{(D-2)\pi}{2D}\right)
=3\cot\left(\frac{\pi}{D}\right).
\]
Como
\[
\cot\left(\frac{\pi}{2D}\right)>
\cot\left(\frac{\pi}{D}\right),
\]
todos os cruzamentos não consecutivos ficam estritamente entre os parâmetros dos dois vértices adjacentes em cada suporte interno.

Nos suportes terminais, o único vértice da cadeia tem parâmetro \(-3\cot(\pi/(2D))\) no primeiro suporte e \(+3\cot(\pi/(2D))\) no último. Todos os cruzamentos não consecutivos têm módulo no máximo \(3\cot(\pi/D)<R\). Portanto ficam estritamente entre esse vértice e o extremo livre \(+R\), respectivamente \(-R\).

Não há paralelismo: \(D\) não divide \(m\) para \(1\leq|m|\leq D-2\), e \(\gcd(D+1,D)=1\). Não há concorrências triplas, pelo Lema 2. A trajetória é admissível.

### 3.2 Valor atingido

As direções são \(\theta_i=(i-1)\pi/(2n)\), módulo \(\pi\). Para \(m=|j-i|\), a distância angular projetiva é
\[
d_{ij}=\frac{\pi}{2n}\min(m,2n-m).
\]
Para pares não consecutivos, \(2\leq m\leq2n-2\), logo \(d_{ij}\geq\pi/n\), com igualdade para \(m=2\) ou \(m=2n-2\). Assim a construção satisfaz
\[
a(P)=\sin(\pi/n).
\]
Junto à cota superior,
\[
\boxed{A_{2n-1}=\sin(\pi/n),}
\]
e o máximo é atingido.

---

## 4. Caso par: o supremo é exato, mas não é atingido

Seja \(M=2n\), \(n\geq2\), e ponha \(h=\pi/n\). Para \(k=0,\ldots,n-1\), escolha
\[
\theta_{2k+1}=kh,\qquad
\theta_{2k+2}=kh+\varepsilon,
\qquad 0<\varepsilon<h,
\]
com os mesmos offsets \(c_i=3(-1)^{i-1}\). Defina
\[
R=4\cot(h/2).
\]
Os vértices internos são \(P_i=L_i\cap L_{i+1}\), e os extremos são
\[
P_0=X_1(R),\qquad P_{2n}=X_{2n}(-R).
\]

### 4.1 Admissibilidade para todo \(0<\varepsilon<h\)

Escreva \(A_k=L_{2k+1}\) e \(B_k=L_{2k+2}\). Módulo \(\pi\), as normais aparecem na ordem estrita
\[
A_0,B_0,A_1,B_1,\ldots,A_{n-1},B_{n-1}.
\]
Logo não há suportes paralelos. Pelo Lema 2, não há concorrências triplas.

Para um suporte interno \(A_k\), \(1\leq k\leq n-1\), os suportes adjacentes são \(B_k\) e \(B_{k-1}\). As diferenças angulares principais das normais são, respectivamente,
\[
-\pi+\varepsilon,\qquad \pi-h+\varepsilon.
\]
Todas as outras normais têm diferenças angulares estritamente entre esses dois valores. Pela monotonicidade de \(3\tan(\Delta/2)\), todos os cruzamentos não consecutivos ficam entre os dois vértices do segmento.

Para um suporte interno \(B_k\), \(0\leq k\leq n-2\), os suportes adjacentes são \(A_k\) e \(A_{k+1}\), com diferenças principais
\[
\pi-\varepsilon,\qquad -\pi+h-\varepsilon.
\]
Novamente, todas as outras normais ficam estritamente entre esses limites; logo os cruzamentos não consecutivos ficam entre os dois vértices.

No suporte terminal \(A_0\), o vértice com \(B_0\) é o extremo angular inferior. Todas as outras normais ficam entre \(-\pi+\varepsilon\) e \(\pi-h\), de modo que os cruzamentos não consecutivos têm parâmetros no intervalo
\[
\left(-3\cot(\varepsilon/2),\;3\cot(h/2)\right].
\]
O extremo livre está em \(+R\), com \(R=4\cot(h/2)>3\cot(h/2)\).

No suporte terminal \(B_{n-1}\), o vértice com \(A_{n-1}\) é o extremo angular superior. Todos os cruzamentos não consecutivos têm parâmetros maiores que \(-3\cot(h/2)>-R\) e menores que o parâmetro desse vértice. O extremo livre está em \(-R\).

Portanto todos os cruzamentos não consecutivos ficam estritamente no interior dos segmentos. Como não há concorrências triplas, seus pontos são distintos. A família é admissível para todo \(0<\varepsilon<h\).

### 4.2 Aproximação da cota superior

No círculo projetivo, as direções aparecem na ordem
\[
A_0,B_0,A_1,B_1,\ldots,A_{n-1},B_{n-1}.
\]
As lacunas alternam entre \(\varepsilon\) e \(h-\varepsilon\). Todas as lacunas, exceto a última, ligam direções de segmentos consecutivos na cadeia. A lacuna de tamanho \(h-\varepsilon\) entre \(B_{n-1}\) e \(A_0\) liga \(S_{2n}\) a \(S_1\), que são não consecutivos.

Qualquer outro par de direções não vizinhas na ordem circular atravessa pelo menos duas lacunas consecutivas, cuja soma é \(h\). Logo a menor separação angular entre direções de segmentos não consecutivos é exatamente \(h-\varepsilon\), e
\[
a(P_\varepsilon)=\sin(h-\varepsilon).
\]
Fazendo \(\varepsilon\to0^+\), obtemos \(A_{2n}\geq\sin h\). Com a cota superior,
\[
\boxed{A_{2n}=\sin(\pi/n).}
\]

### 4.3 Não atingibilidade

Suponha que uma trajetória admissível com \(2n\) segmentos atinja \(a(P)=\sin h\). Os \(n\) segmentos ímpares têm direções distintas e separação mútua pelo menos \(h\). Como as lacunas somam \(\pi=nh\), essas direções formam um \(n\)-gono regular no círculo projetivo. O mesmo vale para os \(n\) segmentos pares.

Se a diferença de fase entre os dois conjuntos for \(\delta\in(0,h)\), existem \(2n\) pares de direções ímpar-par vizinhas com separação menor que \(h\). Na cadeia \(S_1,\ldots,S_{2n}\), somente \(2n-1\) pares são consecutivos. Portanto algum par de direções com separação menor que \(h\) corresponde a segmentos não consecutivos, contradição.

Resta a fase coincidente. Nesse caso cada direção ocorre em um segmento ímpar e em um par. Para não haver segmentos não consecutivos paralelos, cada par coincidente precisa ser adjacente. O único emparelhamento perfeito do caminho de \(2n\) índices é
\[
(S_1,S_2),(S_3,S_4),\ldots,(S_{2n-1},S_{2n}).
\]
Em particular, \(S_1,S_2\) são colineares e adjacentes. O segmento \(S_4\) teria de cruzar propriamente ambos, pois é não consecutivo a \(S_1\) e \(S_2\). Uma reta transversal encontra a reta-suporte comum em um único ponto; não pode cruzar propriamente os interiores dos dois segmentos colineares adjacentes em pontos distintos. Se os interiores forem disjuntos, isso é impossível; se houver sobreposição, a admissibilidade é violada. Contradição.

Portanto o supremo não é atingido.

---

## 5. Conclusão geral

Para todo \(M\geq3\), com \(n=\lceil M/2\rceil\),
\[
\boxed{A_M=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right).}
\]
O máximo é atingido quando \(M\) é ímpar; quando \(M\) é par, o valor é apenas um supremo.

A construção usa apenas suportes tangentes a um círculo, offsets alternados \(+3,-3\) e, no caso par, uma perturbação angular \(\varepsilon\). O argumento é analítico; a verificação computacional dos resíduos é somente uma checagem de consistência, não substitui a prova algébrica acima.

## 6. Estado de prioridade bibliográfica

Este documento estabelece a demonstração matemática interna do problema definido neste repositório. Ele não faz afirmação de prioridade ou novidade na literatura. A auditoria bibliográfica deve ser conduzida separadamente antes de qualquer alegação de originalidade/publicação.


## 7. Regressão computacional do lema inteiro

O script verificadores/verificar_lema_residuos_teorema_geral.py verificou exatamente a identidade de resíduos do caso ímpar para \(n=2,\ldots,10000\). GitHub Actions — Python 3.13, PASS:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49066543163

A regressão também verifica numericamente a ordem de parâmetros na família par para n=2..60 e ε/h em {0.1,0.5,0.9}. Esses testes são finitos; a validade universal decorre das demonstrações analíticas nas Seções 3 e 4.
