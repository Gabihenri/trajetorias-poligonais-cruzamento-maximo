# M8 — fronteiras singulares A=0 e A=U em Z=0, W=-U

**Classificação:** condições necessárias obtidas por expansão direta dos 84 determinantes, restritas ao esqueleto-limite fixado e aos pares (2,5), (2,6), (3,5), (3,6). Os casos são analisados sem impor b=a. Não são provas de existência nem de impossibilidade global.

## 1. Parametrização

Mantemos
\[
A=a+q,\qquad R=A,\qquad c=A-U,\qquad r=2a+q,\qquad U\ne0.
\]
Escrevemos
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i,
\]
com os vetores de primeira ordem da parametrização completa já documentada. Para cada par, usamos os quatro determinantes orientados \(\Delta_{ij}=(d(A,B,C),d(A,B,D),d(C,D,A),d(C,D,B))\). Os sinais exigidos são \(\Delta_1\Delta_2<0\) e \(\Delta_3\Delta_4<0\), usando o primeiro coeficiente não nulo.

A expansão foi recalculada simbolicamente para cada um dos quatro pares e comparada com as especializações abaixo. Os casos \(A=0\) e \(A=U\) são distintos e não devem ser confundidos com o ramo \(b=a\).

## 2. Fronteira A=0

Aqui \(q=-a\) e \(c=-U\).

### Par (2,5)

Os termos dominantes relevantes são:
\[
\Delta_1=(v_{2y}-v_{4y})\varepsilon^2+O(\varepsilon^3),
\quad \Delta_2=U\varepsilon+O(\varepsilon^2),
\]
\[
\Delta_3=U\varepsilon+O(\varepsilon^2),
\quad \Delta_4=U(b-a)\varepsilon^2+O(\varepsilon^3).
\]
Logo:
\[
U(v_{2y}-v_{4y})<0,\qquad b-a<0.
\]

### Par (2,6)

\[
\Delta_1=U\varepsilon+O(\varepsilon^2),
\quad \Delta_2=(v_{2y}-v_{6y})\varepsilon^2+O(\varepsilon^3),
\]
\[
\Delta_3=-U\varepsilon+O(\varepsilon^2),
\quad \Delta_4=U(a-b)\varepsilon^2+O(\varepsilon^3).
\]
Assim:
\[
U(v_{2y}-v_{6y})<0,\qquad a-b>0.
\]

### Pares (3,5) e (3,6)

Os primeiros dois determinantes têm coeficientes lineares, em cada par, proporcionais a
\[
(b-a),\qquad (b-a-U),
\]
em ordem trocada. O produto negativo exige
\[
(b-a)(b-a-U)<0.
\]
Com \(b-a<0\), isso equivale a
\[
\boxed{U<b-a<0.}
\]
Os outros dois determinantes repetem a condição \(a-b>0\) já obtida.

**Conclusão para A=0:** o ramo não é eliminado. As condições necessárias combinadas são
\[
\boxed{U<b-a<0,\quad
U(v_{2y}-v_{4y})<0,\quad
U(v_{2y}-v_{6y})<0.}
\]
Em particular, \(U<0\) e \(0<a-b<-U\).

## 3. Fronteira A=U

Aqui \(q=U-a\) e \(c=0\).

### Pares (2,5) e (2,6)

Os determinantes que perdem o termo linear são:
\[
\Delta_2^{(2,5)}=(v_{2y}-v_{5y})\varepsilon^2+O(\varepsilon^3),
\]
\[
\Delta_1^{(2,6)}=(v_{2y}-v_{5y})\varepsilon^2+O(\varepsilon^3).
\]
Os determinantes parceiros têm coeficiente linear \(-U\). A primeira condição de cruzamento exige
\[
\boxed{U(v_{2y}-v_{5y})>0.}
\]
Os testes do outro lado, nos dois pares, dão \(a-b>0\).

### Pares (3,5) e (3,6)

Os coeficientes lineares dos dois primeiros determinantes são proporcionais a
\[
U-(a-b),\qquad -(a-b),
\]
em ordem trocada. Como \(a-b>0\), o produto negativo exige
\[
\boxed{0<a-b<U.}
\]
Os outros dois determinantes repetem \(a-b>0\).

**Conclusão para A=U:** o ramo não é eliminado. As condições necessárias combinadas são
\[
\boxed{0<a-b<U,\quad U(v_{2y}-v_{5y})>0.}
\]
Em particular, \(U>0\).

## 4. Comparação e interpretação

As duas fronteiras singulares exigem sinais opostos para U:
- \(A=0\): \(U<0\);
- \(A=U\): \(U>0\).

Portanto, não podem ocorrer simultaneamente no mesmo ponto do ramo (pois \(U\ne0\)); são ramos distintos. Nenhum dos dois é eliminado pelos quatro pares examinados.

As condições de segunda ordem envolvendo \(V_i\) são compatíveis isoladamente, pois impõem apenas desigualdades abertas sobre diferenças de componentes. Isso não demonstra que possam ser satisfeitas simultaneamente com todos os demais pares.

## 5. Limites e próximos testes

1. Os resultados são locais e específicos ao esqueleto-limite considerado.
2. Se algum coeficiente quadrático listado também se anular, será necessário avançar para ordem cúbica; não se pode atribuir-lhe sinal.
3. Ainda faltam os outros pares de segmentos, a não concorrência tripla e a distinção dos pontos de cruzamento para uma construção completa.
4. A cota \(A_8\le\sqrt2/2\) e a não atingibilidade da igualdade permanecem os únicos resultados globais aqui invocados. O valor exato de \(A_8\) segue em aberto.
