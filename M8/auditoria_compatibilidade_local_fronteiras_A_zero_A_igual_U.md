# Auditoria das fronteiras singulares A=0 e A=U no ramo Z=0, W=-U

## Escopo

Este documento continua a análise local do ramo de primeira ordem
\[
Z=0,\qquad W=-U,\qquad U\ne0,
\]
na linearização do caso excepcional de M=8. Ele verifica se as condições dos pares
\((1,5),(1,6),(2,5),(2,6),(3,5),(3,6),(4,6),(5,8),(6,8)\)
produzem uma incompatibilidade nas duas fronteiras singulares
\(A=0\) e \(A=U\).

A parametrização é
\[
q=A-a,\quad c=A-U,\quad r=2a+q,
\]
com vetores de primeira ordem
\[
\begin{aligned}
U_0&=(0,0),&U_1&=(x_1,0),&U_2&=(b,0),\\
U_3&=(x_3,x_3+q),&U_4&=(a,A),&U_5&=(a,A-U),\\
U_6&=(a,A),&U_7&=(x_7,r-x_7),&U_8&=(x_8,r-x_8).
\end{aligned}
\]
As perturbações são \(P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i\).
Para cada par \((i,j)\), os quatro determinantes orientados devem satisfazer
\(\Delta_1\Delta_2<0\) e \(\Delta_3\Delta_4<0\), usando o primeiro coeficiente não nulo de cada série.

## 1. Fronteira A=0

Aqui \(q=-a\), \(c=-U\), \(r=a\). As condições de ordem mais baixa para os pares (2,5) e (2,6) dão
\[
U<b-a<0,
\]
logo \(U<0\) e \(a-b>0\).

Os pares (1,5) e (1,6) têm um determinante linear nulo. Seus coeficientes quadráticos relevantes são, respectivamente,
\[
B_{15}=-v_{0y}-v_{1y}+2v_{4y},\qquad
B_{16}=-v_{0y}-v_{1y}+2v_{6y}.
\]
As condições de cruzamento exigem
\[
U B_{15}>0,\qquad U B_{16}>0.
\]
Para (2,5) e (2,6), os determinantes lineares nulos geram
\[
U(v_{2y}-v_{4y})<0,\qquad
U(v_{2y}-v_{6y})<0.
\]
O par (4,6) fornece, na ordem seguinte,
\[
U D>0,\qquad v_{4x}-v_{6x}<0,
\quad D=v_{4x}-v_{6x}-v_{4y}+v_{6y}.
\]
Os pares (5,8) e (6,8) exigem
\[
U T_5<0,\qquad U T_6<0,
\]
onde
\[
\begin{aligned}
T_5&=-2v_{4x}+v_{7x}+v_{8x}-2v_{4y}+v_{7y}+v_{8y},\\
T_6&=-2v_{6x}+v_{7x}+v_{8x}-2v_{6y}+v_{7y}+v_{8y}.
\end{aligned}
\]

**Teste explícito de compatibilidade local.** Tome
\[
a=0,\quad U=-1,\quad q=0,\quad b=-\tfrac12,
\]
e escolha as componentes de segunda ordem relevantes:
\[
\begin{array}{c|rrrrrrrr}
i&0&1&2&4&6&7&8\\\hline
v_{iy}&0&0&0&-1&-1&0&0\\
v_{ix}&0&0&0&0&1&1&1
\end{array}
\]
(com as componentes não listadas podendo ser tomadas como zero). Todas as desigualdades listadas acima são estritas e satisfeitas. Os pares (3,5) e (3,6) também passam: \(b+q=-1/2\in(U,0)\) e \(a-b=1/2>0\).

## 2. Fronteira A=U

Aqui \(q=U-a\), \(c=0\), \(r=a+U\). As condições de ordem mais baixa dos pares (3,5) e (3,6) exigem
\[
0<a-b<U,
\]
portanto \(U>0\) e \(a-b>0\).

Os pares (1,5) e (1,6) dão a mesma combinação quadrática
\[
B=-v_{0y}-v_{1y}+2v_{5y},
\]
com condição
\[
UB<0.
\]
Os pares (2,5) e (2,6) dão
\[
U(v_{2y}-v_{5y})>0.
\]
O par (4,6) exige
\[
UD>0,\qquad v_{4x}-v_{6x}<0,
\quad D=v_{4x}-v_{6x}-v_{4y}+v_{6y}.
\]
Finalmente, (5,8) e (6,8) exigem
\[
UT_5<0,\qquad UT_6<0,
\]
com \(T_5,T_6\) definidos na seção anterior.

**Teste explícito de compatibilidade local.** Tome
\[
a=0,\quad U=1,\quad q=1,\quad b=-\tfrac12,
\]
e escolha
\[
\begin{array}{c|rrrrrrrr}
i&0&1&2&4&5&6&7&8\\\hline
v_{iy}&0&0&0&0&-1&3&0&0\\
v_{ix}&0&0&0&0&0&1&-3&-3
\end{array}
\]
(com as componentes não listadas podendo ser tomadas como zero). As desigualdades listadas são estritas e satisfeitas. Além disso, \(b+q=1/2\in(0,U)\) e \(a-b=1/2>0\), satisfazendo as condições dos pares (3,5) e (3,6).

## 3. Conclusão rigorosa

As duas fronteiras singulares **não são eliminadas** pelas condições locais examinadas. Em cada uma existe uma escolha explícita de coeficientes de segunda ordem que satisfaz simultaneamente as desigualdades necessárias dos nove pares listados.

Isso é somente uma compatibilidade de sinais em uma expansão local truncada. Não prova que exista uma trajetória poligonal admissível: ainda faltam verificar todos os pares não consecutivos, a não concorrência tripla, a distinção dos pontos de cruzamento e a realização por uma família exata para \(\varepsilon>0\). Também não prova que essas fronteiras sejam os únicos ramos possíveis.

## 4. Próxima etapa

O próximo teste deve incluir os determinantes dos seis pares não consecutivos ainda não incorporados nessa auditoria, seguido da verificação de concorrências triplas. Se as condições locais permanecerem compatíveis, será necessário construir uma família exata ou obter uma obstrução em ordem superior; não se deve inferir existência a partir dos testes de sinais.
