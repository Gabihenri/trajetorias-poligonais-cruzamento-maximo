# Família algébrica admissível por interpolação — M6

**Data:** 11/12/2026  
**Classificação:** construção explícita com prova algébrica de admissibilidade para todo (0<e\le1); limite inferior rigoroso para (A_6). Não prova a igualdade com \(\sqrt3/2\).

## 1. Dados exatos

Seja (P_0,\ldots,P_6\) a testemunha racional de `testemunha_racional_quase_otima_086602537.md`. Denote seus vetores por (S_i=P_i-P_{i-1}), (i=1,\ldots,6).

Defina seis vetores-limite:
[
L_1=S_1,\quad L_2=-\tfrac12S_1,\quad
L_3=S_3,\quad L_4=-S_3,\quad
L_5=S_5,\quad L_6=-2S_5.
]
Defina (Q_0=P_0) e (Q_i=P_0+\sum_{k=1}^iL_k). A família é
[
oxed{P_i(e)=Q_i+e(P_i-Q_i),\qquad 0<e\le1.}
]
Todas as coordenadas são racionais polinomiais em (e). Em (e=1) recupera-se a testemunha certificada. Em (e\to0^+), os pares consecutivos de vetores tornam-se paralelos ou antiparalelos, mas nenhum vetor-limite é nulo.

## 2. Certificação dos dez cruzamentos

Para (A=P_{i-1}(e), B=P_i(e), C=P_{j-1}(e),D=P_j(e)), use
[
\Delta(A,B,C)=\det(B-A,C-A).
]
O cruzamento próprio equivale às duas condições
[
\Delta(A,B,C)\Delta(A,B,D)<0,\qquad
\Delta(C,D,A)\Delta(C,D,B)<0.
]

Os 10 pares são
[
(1,3),(1,4),(1,5),(1,6),(2,4),
(2,5),(2,6),(3,5),(3,6),(4,6).
]
Para cada par, os quatro determinantes são polinômios racionais em (e). A fatoração exata mostra que seus fatores não constantes têm raízes apenas fora de (0<e<1); os fatores que se anulam em (e=0) são potências de (e), e portanto têm sinal fixo para (e>0). A tabela de sinais, na ordem dos quatro determinantes acima, é:

| Par | Sinais para (0<e\le1) |
|---|---|
| (1,3) | − + + − |
| (1,4) | + − − + |
| (1,5) | − + + − |
| (1,6) | + − − + |
| (2,4) | − + + − |
| (2,5) | + − − + |
| (2,6) | − + + − |
| (3,5) | − + + − |
| (3,6) | + − − + |
| (4,6) | − + + − |

Logo, todos os dez pares cruzam propriamente em todo o intervalo aberto. A prova é algébrica: remove-se a potência máxima de (e) de cada polinômio e conta-se o número de raízes reais do fator restante em ((0,1)), por sequência de Sturm (equivalentemente, contagem exata de raízes de polinômios racionais).

## 3. Ausência de concorrência tripla

Para cada segmento (i), escreva sua reta-suporte em coordenadas homogêneas como
[
\ell_i(e)=(a_i(e),b_i(e),c_i(e)).
]
Três retas são concorrentes se e somente se
[
T_{ijk}(e)=\det(\ell_i(e),\ell_j(e),\ell_k(e))=0.
]
Foram examinados exatamente os 20 trios de segmentos dentre os seis. Para cada um, (T_{ijk}) é um polinômio racional não nulo e a contagem exata de raízes em ((0,1)) é zero. Assim não há concorrência tripla para nenhum (e\in(0,1]). Como dois cruzamentos distintos coincidirem implicaria concorrência de pelo menos três retas-suporte, os dez pontos de cruzamento são dois a dois distintos.

## 4. Limite funcional da família

Quando (e\to0^+), as direções dos segmentos convergem, em pares, às direções de (S_1,S_3,S_5). Como o funcional é o mínimo dos senos absolutos entre pares não consecutivos, seu limite é
[
\lim_{e\to0^+}a(P(e))
=\min\left\{
|\sin\angle(S_1,S_3)|,
|\sin\angle(S_1,S_5)|,
|\sin\angle(S_3,S_5)|
\right\}.
]
O mínimo é o primeiro termo, e seu quadrado é exatamente
[
\boxed{
\frac{1694080297903523212381415342243511645778736959162489}
{2258773881122766627706678557215041846913188812042250}
}.
]
Portanto,
[
\boxed{A_6\ge0.8660253749169611\ldots}
]
Este limite é ligeiramente superior ao da testemunha anterior. Ainda fica aproximadamente (2.88675\times10^{-8}) abaixo de \(\sqrt3/2\). A família construída não prova \(A_6=\sqrt3/2\).

## 5. Interpretação e correção do objetivo

A interpolação anterior não torna as três direções-base exatamente equiespaçadas: ela preserva as direções racionais (S_1,S_3,S_5) da testemunha. Assim, a família demonstra que o regime degenerado admissível pode ser parametrizado e controlado exatamente, mas não fecha a lacuna superior.

O próximo problema é deformar as três direções-limite para ângulos exatamente equiespaçados em \(60^\circ\), sem perder os sinais estritos dos determinantes para (e>0). Essa deformação não está provada aqui.
