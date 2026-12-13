# Teorema — valor exato de A_25

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Enunciado

Para trajetórias admissíveis com 25 segmentos,
\[
\boxed{A_{25}=\sin\left(\frac{\pi}{13}\right),}
\]
e o máximo é atingido.

## 1. Cota superior

Os 13 segmentos ímpares \(S_1,S_3,\ldots,S_{25}\) são dois a dois não consecutivos. Pela admissibilidade, suas direções são distintas no círculo projetivo, cujo comprimento angular é \(\pi\).

Se \(\delta\) é a menor distância angular projetiva entre direções de segmentos não consecutivos, então as 13 lacunas cíclicas entre as direções dos segmentos ímpares somam \(\pi\). Logo alguma lacuna é no máximo \(\pi/13\), e
\[
a(P)\leq\sin(\pi/13).
\]
Portanto \(A_{25}\leq\sin(\pi/13)\).

## 2. Construção explícita

Para \(i=1,\ldots,25\), ponha
\[
\theta_i=\frac{(i-1)\pi}{26},\qquad c_i=3(-1)^{i-1},
\]
e considere os suportes
\[
L_i:\quad -\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]

Defina
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^{i-1}(\cos\theta_i,\sin\theta_i).
\]
Então \(L_i\) tem a parametrização
\[
X_i(\tau)=3N_i+\tau U_i.
\]

Os vértices são
\[
P_0=X_1(30),\qquad
P_i=L_i\cap L_{i+1}\ (1\leq i\leq24),\qquad
P_{25}=X_{25}(-30).
\]
A trajetória construída é \(P_0,P_1,\ldots,P_{25}\).

## 3. Interseções e admissibilidade

### 3.1 Todos os suportes são tangentes a um mesmo círculo

A equação de \(L_i\), após multiplicação por \((-1)^{i-1}\), fica
\[
N_i\cdot(x,y)=3.
\]
Logo cada suporte é tangente ao círculo de centro na origem e raio 3.

O ângulo polar de \(N_i\) é
\[
\phi_i=\frac{\pi}{2}+(i-1)\frac{27\pi}{26}.
\]
Para \(i\ne j\), com \(1\leq |j-i|\leq24\), a diferença
\[
\phi_j-\phi_i=(j-i)\frac{27\pi}{26}
\]
não é múltipla de \(\pi\), pois \(26\nmid(j-i)\) e \(\gcd(27,26)=1\). Portanto quaisquer dois suportes não consecutivos não são paralelos e se intersectam em um único ponto.

Além disso, três tangentes distintas a um círculo não podem ser concorrentes: por um ponto exterior passam no máximo duas tangentes ao círculo. Assim não há concorrências triplas. Consequentemente, todos os pontos de interseção dos pares de suportes são distintos.

### 3.2 Parâmetro de interseção

Fixe \(i\) e escreva \(m=j-i\). Na parametrização \(X_i(\tau)=3N_i+\tau U_i\), a interseção com \(L_j\) satisfaz
\[
3\cos\Delta+\tau\sin\Delta=3,
\qquad
\Delta=m\frac{27\pi}{26}.
\]
Logo
\[
\boxed{\tau_{ij}=3\tan\left(\frac{27m\pi}{52}\right).}
\]

Para \(m=1\), o parâmetro é
\[
\tau_{i,i+1}=3\tan(27\pi/52)=-3\cot(\pi/52).
\]
Para \(m=-1\), é \(+3\cot(\pi/52)\). Portanto, em cada suporte interno, os dois vértices adjacentes estão nos parâmetros \(\pm3\cot(\pi/52)\).

### 3.3 Cruzamentos não consecutivos ficam no interior

Reduza \(27m\) módulo 52 a um representante inteiro \(r_m\in[-26,26]\). Para \(m=2,\ldots,24\), os representantes satisfazem
\[
|r_m|\leq24.
\]
Assim,
\[
|\tau_{ij}|
=3\left|\tan(r_m\pi/52)\right|
\leq3\tan(24\pi/52)
=3\tan(6\pi/13)<30.
\]

As duas desigualdades trigonométricas usadas aqui e no parâmetro dos vértices são elementares e estritas:
- \(3\tan(6\pi/13)<30\), pois \(\cos(6\pi/13)=\sin(\pi/26)>1/10\) e \(\sin(6\pi/13)<1\);
- \(3\cot(\pi/52)>30\), pois \(\tan(\pi/52)<1/10\).

As desigualdades são verificadas com limites racionais no script M25/verificadores/verificar_M25_tangentes_circulo.py.

Portanto, em cada suporte interno, todos os cruzamentos com suportes não consecutivos têm parâmetro estritamente entre os parâmetros dos dois vértices adjacentes.

Nos suportes terminais, os extremos foram escolhidos em \(\tau=30\) e \(\tau=-30\), respectivamente. O vértice interno está em \(\tau=-3\cot(\pi/52)\) no primeiro suporte e em \(\tau=+3\cot(\pi/52)\) no último. Como todos os cruzamentos não consecutivos têm \(|\tau|<30\), eles também ficam estritamente no interior dos segmentos terminais.

Concluímos que todo par de segmentos não consecutivos cruza propriamente. A ausência de concorrências triplas garante que os pontos de cruzamento são distintos. A construção é admissível.

## 4. Valor do funcional

As direções dos segmentos são \(\theta_i=(i-1)\pi/26\), consideradas módulo \(\pi\). Para \(m=|j-i|\), a distância angular projetiva é
\[
d_{ij}=\frac{\pi}{26}\min(m,26-m).
\]
Se os segmentos são não consecutivos, \(2\leq m\leq24\), e portanto
\[
d_{ij}\geq\frac{2\pi}{26}=\frac{\pi}{13}.
\]
A igualdade ocorre para \(m=2\) ou \(m=24\). Logo
\[
a(P)=\sin(\pi/13).
\]
Com a cota superior da seção 1,
\[
\boxed{A_{25}=\sin(\pi/13),}
\]
e a construção mostra que o máximo é atingido.

## 5. Conclusão

O caso M=25 está resolvido por uma construção tangencial explícita, sem busca numérica de offsets:
\[
\boxed{A_{25}=\sin(\pi/13)\quad\text{(máximo atingido).}}
\]


## 6. Verificação reproduzível

O verificador racional de desigualdades é:
M25/verificadores/verificar_M25_tangentes_circulo.py

GitHub Actions — Python 3.13, PASS:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49065308234

A execução confirmou:
- \(157/50<\pi<22/7\);
- \(\tan(\pi/52)<1/10\), logo \(3\cot(\pi/52)>30\);
- \(\sin(\pi/26)>1/10\), logo \(\tan(6\pi/13)<10\);
- os 23 resíduos assinados não consecutivos, com módulo máximo 24.
