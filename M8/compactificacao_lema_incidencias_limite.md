# M8 — compactificacao e incidencias-limite

## 1. Normalizacao

Considere uma sequencia admissivel de trajetorias (P^{(n)}) cujo funcional tende ao limite angular candidato. Escreva os vetores dos segmentos como (v_i^{(n)}), para (1\le i\le8).

A escala global nao altera os cruzamentos nem as direcoes. Portanto, podemos impor:
[
\max_{1\le i\le8}\|v_i^{(n)}\|=1.
]
Pela compacidade do produto de oito discos fechados unitarios, existe subsequencia (nao renomeada) tal que:
[
v_i^{(n)}\longrightarrow v_i^*\quad (1\le i\le8).
]
Pelo menos um vetor-limite e nao nulo.

Defina o conjunto de indices sobreviventes:
[
I_+=\{i:\|v_i^*\|>0\}.
]
Temos (I_+\ne\varnothing). Os indices fora de (I_+) correspondem a segmentos que colapsam.

## 2. Lema de incidencia fechada para pares sobreviventes

**Lema.** Se (i,j\in I_+), (i<j), (|i-j|\ge2), e as direcoes-limite de (v_i^*) e (v_j^*) nao sao paralelas, entao os segmentos-limite
[
[P_{i-1}^*,P_i^*],\quad [P_{j-1}^*,P_j^*]
]
se intersectam (a intersecao pode ocorrer na fronteira).

**Prova.** Para cada (n), a admissibilidade fornece parametros (s_n,t_n\in(0,1)) tais que:
[
P_{i-1}^{(n)}+s_nv_i^{(n)}
=P_{j-1}^{(n)}+t_nv_j^{(n)}.
]
Como ([0,1]^2) e compacto, extraimos subsequencia com (s_n\to s\in[0,1]) e (t_n\to t\in[0,1]). Os vertices convergem, logo:
[
P_{i-1}^*+sv_i^*
=P_{j-1}^*+tv_j^*.
]
Isso prova a intersecao dos segmentos fechados-limite. A hipotese de direcoes nao paralelas garante que o sistema de parametros tem solucao unica no limite, mas nao e necessaria para a existencia da intersecao. (square)

Observacao: a conclusao e apenas intersecao fechada. Nao se pode afirmar cruzamento proprio no limite, pois (s) ou (t) podem ser 0 ou 1.

## 3. O que o lema nao cobre

O argumento nao fornece restricao de incidencia util quando:
- um dos dois segmentos colapsa ((i\notin I_+) ou (j\notin I_+));
- os dois segmentos sobreviventes ficam paralelos no limite.

Esses casos incluem precisamente os pares dentro de cada um dos quatro blocos angulares do padrao candidato. Neles, os parametros de intersecao podem explodir ou perder unicidade, e a primeira ordem angular pode interagir com a escala dos comprimentos.

## 4. Grafo de incidencias sobreviventes

Para cada subconjunto (I_+\subseteq\{1,\ldots,8\}), pode-se construir um grafo finito:
- vertices: indices em (I_+);
- arestas: pares (i<j) nao consecutivos, pertencentes a grupos angulares distintos.

Toda aresta exige intersecao dos segmentos fechados-limite. Essa e uma condicao necessaria para qualquer sequencia quase otima com aquele conjunto de indices sobreviventes.

A classificacao dos 255 subconjuntos nao vazios pode ser reduzida por simetrias, mas a incidencia fechada isoladamente ainda nao resolve os casos em que varios cruzamentos colapsam no mesmo ponto.

## 5. Proximo passo

O proximo passo rigoroso e classificar os conjuntos (I_+) sob as simetrias de reversao e rotacao ciclica dos indices, e testar as condicoes de intersecao fechada para cada classe. Depois, os casos restantes devem ser refinados com as taxas de convergencia:
[
\|v_i^{(n)}\|,\quad \delta_i^{(n)},\quad
\text{e as distancias dos parametros de cruzamento a }0,1.
]
Nao se deve inferir impossibilidade global apenas da incidencia-limite.
