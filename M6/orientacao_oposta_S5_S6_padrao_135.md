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

Escreva
\[
Y_i-P_5=-r_i u_5,\qquad X_i-P_5=t_i u_6,
\]
com r_i=|P5Y_i|>0, t_i>0, u5=(P5-P4)/|S5| e u6=(P6-P5)/|S6|. Pela estimativa relativa,
\[
t_i u_6=-r_i u_5+o(r_i).
\]
Dividindo por r_i e tomando normas, t_i/r_i→1. Tomando produtos escalares com u5, obtemos
\[
(t_i/r_i)(u_6\cdot u_5)\to-1,
\]
e, portanto,
\[
u_6\cdot u_5\to-1.
\]
Os vetores orientados P4→P5 e P5→P6 tornam-se opostos. A conclusão usa a orientação dos segmentos, não apenas a direção projetiva módulo pi.

## 4. Limites lógicos do resultado

Não foi demonstrada nenhuma preservação geral da ordem dos pontos Y_i e X_i. A aplicação que associa a cada transversal S_i seus dois pontos de interseção com as retas-suporte não é uma projeção central de centro P5: esse centro pertence às duas retas, tornando tal projeção degenerada. Portanto, qualquer afirmação de ordem entre Y_1,Y_2,Y_3 e X_1,X_2,X_3 deve ser provada por determinantes ou por uma parametrização explícita, e não por esse argumento.

A restrição u6·u5→−1 também não fixa a ordem dos índices i, nem exclui que todos os cruzamentos X_i se aproximem de P5 com parâmetros tendendo a zero. Assim, não prova que o padrão {1,3,5} seja impossível e não determina A6.

## 5. Próxima consequência a testar

Como X_i e Y_i pertencem à mesma transversal S_i e |X_i-Y_i|=o(|P5Y_i|), a próxima análise deve escrever as coordenadas orientadas das quatro transversais e testar diretamente os sinais dos determinantes dos pares de segmentos. Não se presume qualquer preservação de ordem.
