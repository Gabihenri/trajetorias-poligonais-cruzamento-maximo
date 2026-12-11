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

## 2. Os dois cruzamentos de cada S_i aproximam-se

Como Y_i pertence a S5 e X_i pertence a S6, e ambas as retas-suporte passam por P5 ou se aproximam de P5 com ângulo tendendo a zero, a distância entre as retas-suporte é zero (ambas passam exatamente por P5). Mais precisamente, os pontos Y_i e X_i estão na mesma reta S_i; a distância entre eles é controlada pela distância de Y_i à reta-suporte de S6 dividida pelo seno do ângulo entre S_i e S6.

Escrevendo Y_i=P5+\lambda_i(P4-P5), com 0<\lambda_i<1, e u5=(P5-P4)/|P5-P4|, temos
\[
\operatorname{dist}(Y_i,L_6)
=|Y_i-P5|\,|\sin\angle(S5,S6)|
\le |S5|\,\sin\delta_n,
\]
onde \delta_n\to0 é o ângulo agudo entre as retas-suporte. Como S_i faz ângulo uniformemente separado de zero com L6,
\[
|X_i-Y_i|\le C|S5|\sin\delta_n=o(|S5|).
\]
Consequentemente, X_i está a distância o(|S5|) de Y_i, enquanto
\[
Y_i-P5=-\lambda_i |S5|u5.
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

O resultado não fixa a ordem dos parâmetros t_i ao longo de S6. Tampouco exclui que todos os cruzamentos X_i se aproximem de P5 com parâmetros tendendo a zero. Portanto, não prova que o padrão {1,3,5} seja impossível e não determina A6.

## 5. Próxima consequência a testar

Com S6 orientado para o raio de S5, os cruzamentos X_1,X_2,X_3 ficam, em escala relativa a |S5|, próximos dos cruzamentos Y_1,Y_2,Y_3. A próxima análise deve comparar a ordem de Y_1,Y_2,Y_3 ao longo de S5 com a ordem de X_1,X_2,X_3 ao longo de S6 e incorporar o cruzamento X_4=S4∩S6, usando os sinais dos determinantes de orientação dos extremos.
