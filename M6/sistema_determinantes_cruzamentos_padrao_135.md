# Sistema exato de determinantes para o padrão {1,3,5} — M6

**Classificação:** reformulação algébrica exata das condições de admissibilidade; ainda não é uma prova de inviabilidade.

## 1. Normalização

Fixe P5=(0,0) e a reta-suporte de S6 como eixo horizontal, orientado de P5 para P6. Escreva P_i=(x_i,y_i), i=0,...,4. Como S1,...,S4 cruzam S6 propriamente,
\[
y_0>0,\quad y_1<0,\quad y_2>0,\quad y_3<0,\quad y_4>0.
\]
Além disso, P5=(0,0). Os quatro interceptos de S1,...,S4 com o eixo x são interiores e distintos dois a dois.

## 2. Critério determinantal

Defina
\[
D(A,B,C)=\det(B-A,C-A).
\]
Dois segmentos não degenerados AB e CD cruzam propriamente se, e somente se,
\[
D(A,B,C)D(A,B,D)<0,
\qquad
D(C,D,A)D(C,D,B)<0.
\]
As desigualdades são estritas; igualdade representa colinearidade ou incidência em extremo e não é cruzamento próprio.

## 3. As seis condições internas

O padrão de cruzamentos da cadeia P0→...→P5 exige exatamente os pares
\[
(1,3),(1,4),(1,5),(2,4),(2,5),(3,5).
\]
Portanto, imponha o critério acima aos seguintes pares de segmentos:
\[
(P_0P_1,P_2P_3),\
(P_0P_1,P_3P_4),\
(P_0P_1,P_4P_5),\
(P_1P_2,P_3P_4),\
(P_1P_2,P_4P_5),\
(P_2P_3,P_4P_5).
\]
Cada linha gera duas desigualdades estritas de produtos de determinantes. São doze desigualdades, além dos sinais alternados dos y_i e das condições de não coincidência dos seis pontos de cruzamento.

## 4. Cruzamentos com S6

Para i=1,...,4, o intercepto da reta P_{i-1}P_i com y=0 tem abscissa
\[
\xi_i=
\frac{x_{i-1}y_i-x_i y_{i-1}}{y_i-y_{i-1}}.
\]
A interioridade já decorre de y_{i-1}y_i<0. A distinção dos quatro pontos exige
\[
\xi_i\ne\xi_j\quad(i\ne j).
\]
A condição de ausência de concorrência tripla também deve ser verificada para as interseções de pares que envolvam S6; não é consequência apenas de \xi_i\ne\xi_j.

## 5. Relação exata entre os cruzamentos em S5 e S6

Escreva S5 como a reta por P4 e P5, e S6 como o eixo x. Para cada i=1,2,3, sejam Y_i=S_i∩S5 e X_i=S_i∩S6. A lei dos senos no triângulo P5Y_iX_i dá
\[
\frac{|X_i-Y_i|}{|P_5Y_i|}
=
\frac{|\sin\angle(S_5,S_6)|}
{|\sin\angle(S_i,S_6)|}.
\]
Pela estabilidade angular, o denominador fica limitado inferiormente e o numerador tende a zero. Assim, X_i−Y_i=o(|P5Y_i|). Isso é uma proximidade relativa ponto a ponto; **não** determina a ordem global dos índices i nem garante que a ordem dos X_i seja a mesma dos Y_i quando as distâncias entre estes últimos também colapsam.

## 6. Estado e próximo passo

O sistema acima é uma tradução algébrica fiel dos cruzamentos obrigatórios do padrão {1,3,5}. Ainda não foi demonstrado que ele é inconsistente com as condições assintóticas de quase otimalidade. Próximo passo: parametrizar as coordenadas por escalas pequenas e direções-limite, substituir nas doze desigualdades e estudar se seus sinais podem permanecer estritos em uma sequência admissível.

**Conclusão:** não há nova obstrução provada e A6 permanece em aberto.
