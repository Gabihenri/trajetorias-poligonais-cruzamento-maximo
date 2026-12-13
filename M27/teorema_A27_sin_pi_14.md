# Teorema — valor exato de A_27

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Enunciado

Para trajetórias poligonais admissíveis com 27 segmentos,
\[
\boxed{A_{27}=\sin\left(\frac{\pi}{14}\right),}
\]
e o máximo é atingido.

## 1. Cota superior

Os 14 segmentos ímpares \(S_1,S_3,\ldots,S_{27}\) são dois a dois não consecutivos. Pela admissibilidade, suas direções são distintas no círculo projetivo, de comprimento angular \(\pi\).

As 14 lacunas cíclicas entre essas direções somam \(\pi\). Alguma lacuna é, portanto, no máximo \(\pi/14\), e
\[
a(P)\leq\sin(\pi/14).
\]
Logo \(A_{27}\leq\sin(\pi/14)\).

## 2. Construção tangencial explícita

Para \(i=1,\ldots,27\), defina
\[
\theta_i=\frac{(i-1)\pi}{28},\qquad c_i=3(-1)^{i-1},
\]
e os suportes
\[
L_i:\quad-\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]

Introduza
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^{i-1}(\cos\theta_i,\sin\theta_i).
\]
Cada suporte pode ser escrito como \(N_i\cdot(x,y)=3\), com parametrização
\[
X_i(\tau)=3N_i+\tau U_i.
\]
Portanto, todos os 27 suportes são tangentes ao círculo de centro na origem e raio 3.

Defina os vértices internos por
\[
P_i=L_i\cap L_{i+1},\quad i=1,\ldots,26,
\]
e os extremos por
\[
P_0=X_1(30),\qquad P_{27}=X_{27}(-30).
\]
A trajetória é \(P_0,P_1,\ldots,P_{27}\).

## 3. Prova de admissibilidade

### 3.1 Não há paralelismo nem concorrência tripla

O ângulo polar da normal \(N_i\) é
\[
\phi_i=\frac{\pi}{2}+(i-1)\frac{29\pi}{28}.
\]
Para dois índices distintos, a diferença é \(29m\pi/28\), com \(1\leq |m|\leq26\). Como \(\gcd(29,28)=1\) e \(28\nmid m\), essa diferença não é múltipla de \(\pi\). Assim, quaisquer dois suportes não são paralelos.

Três tangentes distintas a um círculo não podem passar pelo mesmo ponto: por um ponto exterior passam no máximo duas tangentes. Portanto não há concorrências triplas e todos os pontos de interseção dos pares de suportes são distintos.

### 3.2 Parâmetros das interseções

Se \(\Delta\in(-\pi,\pi)\) é a diferença angular principal entre \(N_i\) e \(N_j\), a interseção de \(L_j\) com \(X_i\) tem parâmetro
\[
\tau_{ij}=3\tan(\Delta/2).
\]
Como \(\Delta=r\pi/28\), onde \(r\) é o representante assinado de \(29(j-i)\) módulo 56 em \([-28,28]\), temos
\[
\tau_{ij}=3\tan(r\pi/56).
\]

Para suportes consecutivos, \(j-i=1\) dá o resíduo \(r=-27\), e \(j-i=-1\) dá \(r=27\). Logo os parâmetros dos vértices adjacentes em cada suporte interno são
\[
\pm3\tan(27\pi/56)=\pm3\cot(\pi/56).
\]

Para pares não consecutivos, \(2\leq|j-i|\leq26\). Os resíduos assinados de \(29m\) módulo 56, para \(m=2,\ldots,26\), têm módulo no máximo 26. Portanto
\[
|\tau_{ij}|\leq3\tan(26\pi/56)
=3\tan(13\pi/28)=3\cot(\pi/28)<30.
\]
Por outro lado, \(3\cot(\pi/56)>30\). As duas desigualdades estritas seguem de
\[
\tan(\pi/56)<1/10,\qquad \tan(\pi/28)>1/10,
\]
certificadas por limites racionais no script M27/verificadores/verificar_M27_tangentes_circulo.py.

Assim, em cada suporte interno, todos os cruzamentos com suportes não consecutivos ficam estritamente entre os dois vértices adjacentes, cujos parâmetros têm módulo maior que 30. Nos suportes terminais, os extremos foram escolhidos em \(+30\) e \(-30\); todos os cruzamentos não consecutivos têm módulo estritamente menor que 30 e ficam entre o extremo e o vértice interno.

Concluímos que todos os pares de segmentos não consecutivos se cruzam propriamente. Como não há concorrências triplas, os pontos de cruzamento são distintos. A trajetória é admissível.

## 4. Valor do funcional

A direção do segmento \(S_i\), considerada módulo \(\pi\), é
\[
\theta_i=(i-1)\frac{\pi}{28}.
\]
Para dois segmentos com \(m=|j-i|\), a distância angular projetiva é
\[
d_{ij}=\frac{\pi}{28}\min(m,28-m).
\]
Para pares não consecutivos, \(2\leq m\leq26\), portanto \(d_{ij}\geq\pi/14\). A igualdade ocorre para \(m=2\) ou \(m=26\). Logo a construção satisfaz
\[
a(P)=\sin(\pi/14).
\]
Com a cota superior,
\[
\boxed{A_{27}=\sin(\pi/14).}
\]
A construção explícita mostra que o máximo é atingido.

## 5. Verificação reproduzível

Verificador racional: M27/verificadores/verificar_M27_tangentes_circulo.py

Ele verifica os limites racionais \(157/50<\pi<22/7\), as desigualdades trigonométricas usadas nos extremos e os 25 resíduos não consecutivos, todos com módulo no máximo 26.

## Conclusão

\[
\boxed{A_{27}=\sin(\pi/14),\quad\text{máximo atingido}.}


## 6. Verificação automatizada

GitHub Actions — Python 3.13, PASS:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49065683748

O verificador confirmou as desigualdades racionais que controlam os parâmetros de cruzamento e os 25 resíduos não consecutivos.
