# M=8 — sistema determinantal para perturbações do esqueleto de colapso

**Classificação:** reformulação algébrica exata das condições de cruzamento; ferramenta de auditoria, não prova de existência ou impossibilidade.

## 1. Configuração-limite a perturbar

No ramo em que já foram provados
\[
P_4^*=P_2^*=O,\qquad S_5^*=S_6^*=\{O\},
\]
e se S1*,S2*,S3*,S4* não degeneram, podemos escolher coordenadas tais que:
- os suportes de S1*,S2* sejam horizontais e passem por O;
- os suportes de S3*,S4* tenham inclinação +1 e passem por O;
- os suportes de S7*,S8*, quando não degenerados, tenham inclinação -1 e passem por O.

O ponto crucial é que as incidências de limite não decidem se existe uma perturbação admissível. Para isso, é necessário manter estritas as desigualdades de cruzamento em cada configuração finita.

## 2. Determinante orientado

Para pontos X=(x_1,x_2), Y=(y_1,y_2), Z=(z_1,z_2), defina
\[
\Delta(X,Y,Z)=
(y_1-x_1)(z_2-x_2)-(y_2-x_2)(z_1-x_1).
\]

Dois segmentos AB e CD cruzam propriamente se, e somente se,
\[
\Delta(A,B,C)\Delta(A,B,D)<0,
\qquad
\Delta(C,D,A)\Delta(C,D,B)<0.
\]
As desigualdades estritas excluem interseções apenas em extremidades e colinearidade.

## 3. Os 21 pares obrigatórios

Para M=8, os pares não consecutivos são exatamente:
\[
\begin{aligned}
&(1,3),(1,4),(1,5),(1,6),(1,7),(1,8),\\
&(2,4),(2,5),(2,6),(2,7),(2,8),\\
&(3,5),(3,6),(3,7),(3,8),\\
&(4,6),(4,7),(4,8),\\
&(5,7),(5,8),(6,8).
\end{aligned}
\]

Cada par fornece duas desigualdades de produto de determinantes. Portanto, a admissibilidade exige um sistema de 42 desigualdades estritas, além das condições de direção angular e da exclusão de concorrências triplas.

## 4. Perturbação e primeira ordem não degenerada

Escreva os vértices como
\[
P_k(\varepsilon)=P_k^*+\delta_k(\varepsilon),
\qquad \delta_k(\varepsilon)\to0.
\]
Cada determinante orientado é uma expressão polinomial nas coordenadas dos vértices. Ao substituir a perturbação, obtém-se uma expansão
\[
\Delta_{ijk}(\varepsilon)
=c_r\varepsilon^r+c_{r+1}\varepsilon^{r+1}+\cdots,
\quad c_r\ne0,
\]
quando existe um primeiro termo não nulo.

O sinal para ε positivo suficientemente pequeno é o sinal de c_r. Assim, uma perturbação candidata só pode preservar um cruzamento próprio se os sinais dos dois determinantes relevantes forem opostos em cada reta, isto é, se os produtos acima forem negativos.

**Cuidado:** se o termo linear se anula, não se pode concluir nada pelo termo linear; é necessário calcular a primeira ordem não nula. E se todos os termos da expansão se anularem numa parametrização, o determinante é identicamente zero nessa família, o que representa colinearidade e não cruzamento próprio.

## 5. Primeiro bloco a testar: cruzamentos com S5 e S6

Como S5* e S6* são pontos, todos os determinantes de pares que os envolvem podem ter termo constante zero. O primeiro teste útil é extrair as ordens dominantes para:
\[
(1,5),(2,5),(3,5),(4,5),(5,7),(5,8),
\]
e
\[
(1,6),(2,6),(3,6),(4,6),(6,8).
\]

Os pares (5,7) e (5,8) obrigam o pequeno segmento S5 a atravessar os interiores de S7 e S8. Os pares (4,6) e (6,8) obrigam S6 a atravessar os interiores de S4 e S8. Isso fornece restrições simultâneas sobre a posição e a direção dos pequenos vetores
\[
v_5=P_5-P_4,\qquad v_6=P_6-P_5.
\]
Não basta escolher separadamente a inclinação de cada um: ambos compartilham a cadeia de vértices e participam de outros cruzamentos.

## 6. Exclusão de concorrências triplas

Mesmo que as 42 desigualdades estritas sejam satisfeitas, ainda é necessário verificar que os 21 pontos de cruzamento são distintos e que nenhum ponto pertence a três ou mais segmentos. Para cada tripla de segmentos, a concorrência deve ser excluída por um determinante adicional ou por comparação exata dos parâmetros de interseção.

## 7. Conclusão metodológica

A investigação entra agora num problema de viabilidade semialgébrica local:
1. parametrizar deslocamentos dos vértices em torno do esqueleto-limite;
2. expandir os determinantes até a primeira ordem não nula;
3. converter cada cruzamento obrigatório numa condição de sinal;
4. combinar as condições de todos os pares, sem tratar pares isoladamente;
5. testar separadamente as degenerações de S7* e S8*;
6. depois verificar distinção dos cruzamentos e ausência de concorrências triplas.

Até que esse sistema seja resolvido, o esqueleto-limite deve ser classificado apenas como **compatível com as incidências fechadas**, e não como limite realizável de trajetórias admissíveis.
