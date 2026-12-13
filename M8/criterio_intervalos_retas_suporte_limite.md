# M8 — criterio unidimensional de incidencias no paralelas no limite

## 1. Retas-suporte dos segmentos sobreviventes

Considere uma subsequencia normalizada com (v_i^{(n)}\to v_i^*\), e suponha que (i\in I_+\). No padrao angular-limite, cada segmento sobrevivente pertence a uma das quatro direcoes:
[
h=(1,0),\ q=(1,1)/\sqrt2,\ k=(0,1),\ r=(-1,1)/\sqrt2.
]
Para cada grupo direcional (g\in\{h,q,k,r\}), todos os segmentos sobreviventes daquele grupo que compartilham vertices consecutivos estao na mesma reta-suporte. Em particular, se os dois indices do bloco (\{1,2\}), (\{3,4\}), (\{5,6\}) ou (\{7,8\}) sobrevivem, seus limites sao colineares, pois compartilham o vertice comum e suas direcoes sao paralelas.

## 2. Parametro orientado em cada reta

Fixe uma reta-suporte (L_g) e uma coordenada afim (x_g:L_g\to\mathbb R), crescente na direcao representativa (g). Cada segmento-limite sobrevivente (S_i^*subset L_g) corresponde a um intervalo fechado:
[
J_i=[\min(x_g(P_{i-1}^*),x_g(P_i^*)),
\max(x_g(P_{i-1}^*),x_g(P_i^*))].
]
Se (S_i^*,S_j^*) pertencem a grupos direcionais distintos, suas retas-suporte nao sao paralelas e se encontram em um unico ponto (X_{ij}). Defina:
[
\xi_{ij}=x_g(X_{ij}),\qquad
\eta_{ij}=x_{g'}(X_{ij}).
]
Entao a condicao de incidencia fechada e equivalente a:
[
\xi_{ij}\in J_i\quad\text{e}\quad
\eta_{ij}\in J_j.
]
Isto substitui a condicao vetorial bidimensional por duas inclusoes em intervalos.

## 3. Consequencia para a classificacao

Para um conjunto sobrevivente (I_+), cada aresta ({i,j}) do grafo de incidencias fornece duas desigualdades fechadas de intervalo. Os pontos (X_{ij}) nao sao variaveis independentes: se varios segmentos pertencem a uma mesma reta-suporte, a coordenada de intersecao e determinada pela outra reta-suporte.

Assim, cada classe combinatoria pode ser convertida em um sistema finito de desigualdades lineares nas coordenadas dos vertices-limite, depois de fixadas as quatro direcoes.

## 4. Cuidado com as retas-suporte

Se somente um dos dois segmentos de um bloco sobrevive, nao se pode atribuir automaticamente ao segmento colapsado a mesma reta-suporte-limite. Se ambos sobrevivem, a colinearidade decorre do vertice compartilhado e das direcoes-limite paralelas.

Se os dois sobrevivem, mas um ou ambos os comprimentos orientados apontam para tras, os intervalos podem se sobrepor ou apenas tocar no vertice comum. O criterio de intervalos fechados continua valido em ambos os casos.

## 5. Limite logico

O criterio caracteriza exatamente as incidencias fechadas entre segmentos sobreviventes de direcoes-limite distintas. Nao assegura que o sistema limite seja aproximavel por trajetorias admissiveis: cruzamentos distintos podem coalescer, intersecoes podem cair em extremidades e a perturbacao angular pode impor condicoes adicionais.

## 6. Proximo passo

Implementar para cada classe (I_+) a montagem automatica das desigualdades de intervalo, usando coordenadas afins nas quatro direcoes. O primeiro alvo e testar classes com (k=8,7,6), onde o maior numero de incidencias fechadas pode gerar ciclos de desigualdades impossiveis.
