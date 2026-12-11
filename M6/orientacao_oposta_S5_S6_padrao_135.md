# Orientação relativa de S5 e S6 no padrão {1,3,5} — M6

**Classificação:** lema assintótico condicional demonstrado; restrição necessária, não contradição global.

## 1. Hipóteses da sequência

Considere uma sequência admissível M6 com
\[
a(P^{(n)})\to\sqrt3/2,\qquad |S_1|,|S_3|,|S_5|\to0,
\]
e o padrão de propagação em que os cinco primeiros segmentos degeneram enquanto S6 é o segmento macroscópico. Denote por
\[
Y_i=S_i\cap S_5,\qquad X_i=S_i\cap S_6,\qquad i=1,2,3.
\]
Todos esses cruzamentos são próprios e interiores. Os pares (S_i,S_5) e (S_i,S_6) são não consecutivos para i=1,2,3.

A estabilidade angular fornece que os ângulos entre S_i e S5/S6, para i=1,2,3, ficam uniformemente afastados de 0 módulo pi. Além disso, a direção projetiva de S5 e S6 converge à mesma direção.

## 2. Estimativa relativa exata entre os cruzamentos

Como S5=P4P5 e S6=P5P6, suas retas-suporte passam exatamente por P5. Os pontos Y_i e X_i pertencem à mesma reta S_i. Aplicando a lei dos senos ao triângulo P5Y_iX_i, obtemos
\[
\frac{|X_i-Y_i|}{|P_5Y_i|}
=
\frac{|\sin\angle(S_5,S_6)|}
{|\sin\angle(S_i,S_6)|}.
\]
A estabilidade angular garante que o denominador fica uniformemente afastado de zero, enquanto o ângulo agudo entre S5 e S6 tende a zero. Portanto
\[
|X_i-Y_i|=o(|P_5Y_i|),
\]
mesmo quando |P5Y_i|/|S5| tende a zero. Essa estimativa relativa é mais forte e mais precisa que a estimativa absoluta O(|S5| sin(delta_n)).

Escrevendo
\[
Y_i-P_5=-r_i u_5,\qquad X_i-P_5=t_i u_6,
\]
com r_i=|P5Y_i|>0, t_i>0, u5=(P5-P4)/|S5| e u6=(P6-P5)/|S6|, segue
\[
t_i u_6=-r_i u_5+o(r_i).
\]

## 3. Orientação necessária

Como X_i está na semirreta de S6 que parte de P5, existe t_i>0 com
\[
X_i-P5=t_i u6,
\]
onde u6 é o vetor unitário orientado de P5 para P6. A estimativa anterior implica
\[
t_i u6=-\lambda_i|S5|u5+o(|S5|).
\]
Como \lambda_i>0 e t_i>0, necessariamente
\[
u6\cdot u5\to-1.
\]
Ou seja, os vetores orientados P4→P5 e P5→P6 tornam-se opostos. A mera paralelidade não orientada não bastava: o raio de S6 tem de apontar para o lado de P5 ocupado por S5.

A demonstração não exige que \lambda_i fique afastado de zero; a estimativa relativa o(|S5|) continua válida mesmo se os cruzamentos em S5 se aproximarem de P5.

## 4. O que ainda não se conclui

A projeção central de centro P5 entre as duas retas-suporte leva Y_i a X_i. Como os raios relevantes são assintoticamente coincidentes e todos os segmentos S_i são transversais, essa correspondência projetiva é estritamente monótona no intervalo considerado; portanto, preserva a ordem dos pontos Y_i e X_i. Essa preservação é uma correspondência geométrica, não uma restrição adicional sobre a ordem dos índices i. Tampouco exclui que todos os cruzamentos X_i se aproximem de P5 com parâmetros tendendo a zero. Portanto, não prova que o padrão {1,3,5} seja impossível e não determina A6.

## 5. Próxima consequência a testar

Com S6 orientado para o raio de S5, os cruzamentos X_1,X_2,X_3 ficam, em escala relativa a |S5|, próximos dos cruzamentos Y_1,Y_2,Y_3. A próxima análise deve comparar a ordem de Y_1,Y_2,Y_3 ao longo de S5 com a ordem de X_1,X_2,X_3 ao longo de S6 e incorporar o cruzamento X_4=S4∩S6, usando os sinais dos determinantes de orientação dos extremos.
