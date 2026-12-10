# Obstrução à degeneração por extremidades usando separação angular — M6

**Data:** 10/12/2026  
**Estado:** proposição demonstrada, condicionada às estimativas angulares e de colapso já provadas e à definição de admissibilidade sem sobreposição colinear.

## 1. Objetivo

O teorema de compactação anterior exigia que os cruzamentos selecionados permanecessem uniformemente afastados das extremidades dos segmentos. Investigamos se essa hipótese pode ser removida quando os comprimentos dos seis segmentos são uniformemente positivos.

A resposta é positiva: a separação angular entre cada transversal e os segmentos que ela cruza impede que os dois cruzamentos colapsados terminem no vértice comum dos segmentos consecutivos.

## 2. Lema local

Sejam, para cada n, dois segmentos (A_nB_n) e (B_nC_n), ambos de comprimento pelo menos (delta>0), e uma reta (T_n) que cruza propriamente os interiores dos dois segmentos em (X_n) e (Y_n). Suponha que:

1. a distância projetiva entre as direções dos dois segmentos tende a zero;
2. (|X_n-Y_n|	o0);
3. a distância angular projetiva entre (T_n) e cada uma das duas direções é pelo menos uma constante (gamma>0).

Então tais configurações não podem existir se os segmentos-limite forem proibidos de ter sobreposição colinear.

### Demonstração

Normalize as configurações em um conjunto limitado e extraia subsequência convergente. Como os comprimentos são pelo menos (delta), os segmentos-limite não degeneram. As direções dos dois segmentos-limite são paralelas, pois a distância angular projetiva tende a zero. Os pontos (X_n,Y_n) convergem para um mesmo ponto (X), pertencente aos dois segmentos-limite.

Se (X
e B), os segmentos-limite colineares têm um ponto comum distinto do vértice compartilhado (B). Como ambos também contêm (B), seus interiores se sobrepõem em um intervalo não degenerado, contradizendo a proibição de sobreposição colinear.

Resta (X=B). Considere os raios que partem de (B) em direção a (A) e a (C). Se esses raios apontam para o mesmo lado da reta comum, os segmentos-limite se sobrepõem. Se apontam para lados opostos, escreva
[
X_n-B_n=lambda_n u_n,qquad
Y_n-B_n=mu_n v_n,
]
com (lambda_n,mu_n>0), onde (u_n,v_n) são os vetores unitários dos raios. Como (X_n,Y_nin T_n),
[
Y_n-X_n=mu_n v_n-lambda_n u_n
]
é paralelo a (T_n). No limite, os raios são opostos e (u_n,v_n) tornam-se paralelos módulo sinal. Assim, a direção de (mu_n v_n-lambda_n u_n), sempre que o vetor não é nulo, aproxima-se da direção comum dos segmentos. Portanto a direção de (T_n) também se aproxima dessa direção, contradizendo a separação angular inferior (gamma).

Logo o caso (X=B) também é impossível. (square)

## 3. Aplicação à trajetória M6

Considere uma sequência de trajetórias admissíveis com seis segmentos, normalizadas pelo diâmetro dos vértices, tal que
[
a(P^{(n)})longrightarrowrac{sqrt3}{2}.
]
Suponha, por contradição, que exista (delta>0) tal que todos os seis comprimentos sejam pelo menos (delta).

A estabilidade angular anterior implica que as direções de (S_3^{(n)}) e (S_4^{(n)}) se tornam paralelas. A estimativa de colapso normalizado, usando (S_1^{(n)}) como transversal, implica que
[
|S_1^{(n)}cap S_3^{(n)}-
S_1^{(n)}cap S_4^{(n)}|longrightarrow0.
]
Os dois cruzamentos são próprios em cada configuração.

Além disso, pela definição de (a(P)), os ângulos projetivos entre (S_1) e cada um de (S_3,S_4) são pelo menos
[
arcsin(a(P^{(n)})),
]
que tende a (pi/3). Em particular, ficam uniformemente afastados de zero. Isso fornece a hipótese (gamma>0) do lema local.

O lema produz uma contradição. Portanto:
[
oxed{
a(P^{(n)})	osqrt3/2
quadLongrightarrowquad
min_{1le ile6}|S_i^{(n)}|	o0
	ext{ ao longo de alguma subsequência.}
}
]

## 4. Interpretação

O mecanismo de cruzamentos que se aproximam das extremidades não salva uma sequência quase ótima quando todos os segmentos mantêm comprimento uniformemente positivo. O caso em que os dois cruzamentos convergem ao vértice compartilhado também é excluído: para cruzar os dois raios em lados opostos muito perto do vértice, a transversal teria de se tornar quase paralela aos segmentos, o que contradiz a separação angular.

Assim, qualquer sequência maximizante para M6, se existir, precisa apresentar segmentos de comprimento tendendo a zero após normalização por diâmetro.

## 5. Limites e dependências

- O resultado não prova que exista uma sequência quase ótima.
- Não prova (A_6<sqrt3/2): segmentos podem degenerar em comprimento.
- A prova usa que a proibição de sobreposição colinear vale também para segmentos consecutivos.
- A demonstração local usa a convergência das direções e a existência dos cruzamentos próprios em cada etapa; não exige que os parâmetros dos cruzamentos permaneçam afastados das extremidades.
- O argumento é geométrico e não depende de coordenadas inteiras.

**Classificação:** proposição demonstrada por compactação e análise local de direções, sob as hipóteses explicitadas.
