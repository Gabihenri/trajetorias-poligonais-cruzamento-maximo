# M=8 — grafo das coalescências: 21 cruzamentos em seis componentes

**Classificação:** consequência combinatória e geométrica rigorosa do teorema corrigido das 18 coalescências. Não é, por si só, uma contradição com a admissibilidade.

## 1. Universo de cruzamentos

Uma trajetória admissível com oito segmentos tem um cruzamento próprio para cada par não consecutivo. O número de pares é
\[
\binom82-7=21.
\]
Representamos o cruzamento entre \(S_i\) e \(S_j\), com \(i<j\), pelo vértice \(ij\).

## 2. Arestas de coalescência

A rigidez angular quase ótima produz quatro pares de direções consecutivas que coalescem: (1,2), (3,4), (5,6), (7,8). Para cada transversal que cruza ambos os membros do par, o cruzamento correspondente forma uma aresta:

- Par (1,2): \(14\!-!24,15\!-!25,16\!-!26,17\!-!27,18\!-!28\).
- Par (3,4): \(13\!-!14,36\!-!46,37\!-!47,38\!-!48\).
- Par (5,6): \(15\!-!16,25\!-!26,35\!-!36,58\!-!68\).
- Par (7,8): \(17\!-!18,27\!-!28,37\!-!38,47\!-!48,57\!-!58\).

Total: 18 arestas.

## 3. Componentes conexas

O grafo tem exatamente seis componentes:

\[
\begin{aligned}
C_1&=\{13,14,24\},\\
C_2&=\{15,16,25,26\},\\
C_3&=\{17,18,27,28\},\\
C_4&=\{35,36,46\},\\
C_5&=\{37,38,47,48\},\\
C_6&=\{57,58,68\}.
\end{aligned}
\]

As componentes são disjuntas e cobrem os 21 vértices. Cada uma é uma árvore: respectivamente, têm 3, 4, 4, 3, 4 e 3 vértices, com uma aresta a menos que o número de vértices. Assim, o grafo inteiro é uma floresta com seis árvores.

## 4. Consequência geométrica

Seja \(X_{ij}^{(n)}=S_i^{(n)}\cap S_j^{(n)}\) o cruzamento próprio finito. Cada aresta do grafo corresponde a uma das 18 distâncias que tendem a zero pela estimativa quantitativa do teorema anterior.

Como cada componente é conexa e finita, para quaisquer dois vértices \(v,w\) na mesma componente existe um caminho de arestas. Pela desigualdade triangular,
\[
|X_v^{(n)}-X_w^{(n)}|
\le\sum_{e\in\operatorname{path}(v,w)}\ell_e^{(n)}
\longrightarrow0.
\]
Portanto, em cada componente, todos os cruzamentos associados tornam-se mutuamente próximos.

A normalização \(P_0^{(n)}=0\), \(\max_i|S_i^{(n)}|=1\) limita todos os vértices e, consequentemente, todos os cruzamentos que pertencem aos segmentos. Assim, toda subsequência possui uma subsequência convergente dos vértices e dos 21 cruzamentos. Em qualquer limite subsequencial, os cruzamentos de cada \(C_r\) coincidem num ponto \(R_r\).

Logo, qualquer limite subsequencial de uma sequência quase ótima tem no máximo seis pontos-limite distintos para os 21 cruzamentos obrigatórios:
\[
\boxed{\text{21 cruzamentos finitos}\quad\longrightarrow\quad
\text{seis grupos de concentração}.}
\]

Não se afirma que os seis pontos \(R_1,\ldots,R_6\) sejam distintos. Componentes diferentes também podem convergir ao mesmo ponto.

## 5. Alcance lógico

1. A distinção dos 21 cruzamentos em cada trajetória finita não impede sua concentração em seis grupos no limite.
2. A ausência de concorrência tripla vale em cada trajetória finita, mas pode falhar no limite.
3. Se dois grupos diferentes tiverem o mesmo ponto-limite, isso produz concentração adicional; não é automaticamente uma contradição.
4. O grafo é uma floresta, portanto não há ciclo de estimativas de distância que, sozinho, force uma igualdade adicional dentro de uma componente.
5. O resultado não prova a existência de uma sequência quase ótima. Ele descreve uma condição necessária caso tal sequência exista.

## 6. Próxima redução

A tarefa seguinte é associar a cada cruzamento sua posição paramétrica nos dois segmentos incidentes. As seis componentes fornecem seis variáveis de localização-limite. Devemos impor simultaneamente:
- ordem dos cruzamentos ao longo de cada segmento;
- orientação dos vetores dos quatro pares rígidos;
- sinais estritos dos parâmetros de interioridade;
- não coincidência dos 21 cruzamentos em cada configuração finita.

O objetivo é obter um sistema de desigualdades assintóticas incompatível, ou identificar escalas de perturbação que possam produzir uma família admissível quase ótima.
