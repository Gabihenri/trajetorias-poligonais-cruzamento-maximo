# M=8 — perfil local dos cruzamentos nos oito segmentos

**Classificação:** consequência combinatória rigorosa do grafo de seis componentes. Não fixa a ordem dos pontos ao longo dos segmentos e não implica que componentes diferentes tenham limites distintos.

## 1. Componentes globais

Usamos a partição dos 21 cruzamentos não consecutivos:
\[
\begin{aligned}
C_1&=\{13,14,24\},&
C_2&=\{15,16,25,26\},&
C_3&=\{17,18,27,28\},\\
C_4&=\{35,36,46\},&
C_5&=\{37,38,47,48\},&
C_6&=\{57,58,68\}.
\end{aligned}
\]
Dentro de cada componente, todos os cruzamentos se tornam mutuamente próximos em qualquer sequência quase ótima normalizada.

## 2. Perfil de cada segmento

A tabela abaixo lista, para cada segmento \(S_i\), todos os cruzamentos obrigatórios incidentes nele, agrupados pela componente do grafo.

| Segmento | Componente 1 | Componente 2 | Componente 3 | Cruzamentos |
|---|---|---|---|---:|
| \(S_1\) | \(C_1:\{13,14\}\) | \(C_2:\{15,16\}\) | \(C_3:\{17,18\}\) | 6 |
| \(S_2\) | \(C_1:\{24\}\) | \(C_2:\{25,26\}\) | \(C_3:\{27,28\}\) | 5 |
| \(S_3\) | \(C_1:\{13\}\) | \(C_4:\{35,36\}\) | \(C_5:\{37,38\}\) | 5 |
| \(S_4\) | \(C_1:\{14,24\}\) | \(C_4:\{46\}\) | \(C_5:\{47,48\}\) | 5 |
| \(S_5\) | \(C_2:\{15,25\}\) | \(C_4:\{35,36\}\) | \(C_6:\{57,58\}\) | 5 |
| \(S_6\) | \(C_2:\{16,26\}\) | \(C_4:\{36,46\}\) | \(C_6:\{68\}\) | 5 |
| \(S_7\) | \(C_3:\{17,27\}\) | \(C_5:\{37,47\}\) | \(C_6:\{57\}\) | 5 |
| \(S_8\) | \(C_3:\{18,28\}\) | \(C_5:\{38,48\}\) | \(C_6:\{58,68\}\) | 6 |

Cada segmento encontra cruzamentos pertencentes a exatamente três componentes. Em cada componente, os cruzamentos incidentes naquele segmento têm distância tendendo a zero. Portanto, em qualquer limite subsequencial, os cruzamentos de cada segmento se concentram em no máximo três pontos.

## 3. O que isso diz sobre a ordem ao longo do segmento

Em cada trajetória finita, os cruzamentos próprios de um mesmo segmento são pontos interiores distintos. Logo, depois de escolher uma orientação do segmento, seus parâmetros de cruzamento formam uma ordem estrita.

A tabela induz uma partição dessa lista estrita em três blocos de coalescência. Por exemplo, em \(S_1\), os seis parâmetros se dividem nos trios de pares
\[
\{13,14\}\to C_1,\qquad
\{15,16\}\to C_2,\qquad
\{17,18\}\to C_3.
\]
A ordem dos três blocos não foi determinada por este argumento. Ela pode variar entre trajetórias da sequência; para uma subsequência, pode-se fixar uma das seis ordens possíveis. Mesmo após isso, dois blocos diferentes podem ter o mesmo ponto-limite, de modo que não se pode concluir que os três pontos-limite sejam distintos.

O mesmo raciocínio vale para os outros sete segmentos. A extração de uma subsequência que fixe simultaneamente as ordens em todos os segmentos é possível, pois há apenas finitas combinações de ordens.

## 4. Consequência de compactação

Após normalizar \(P_0=0\) e \(\max_i|S_i|=1\), os vértices pertencem a um conjunto limitado. Os parâmetros de cruzamento pertencem a \([0,1]\), e os pontos de cruzamento são combinações convexas dos extremos do segmento. Portanto, de qualquer sequência normalizada pode-se extrair uma subsequência na qual todos os vértices e todos os 21 pontos de cruzamento convergem.

Nessa subsequência:
- cada componente \(C_r\) converge a um único ponto \(R_r\);
- cada segmento contém, no limite, os pontos associados às três componentes listadas em sua linha da tabela;
- a ordem estrita finita dos cruzamentos pode degenerar em igualdade no limite;
- não há, por enquanto, uma ordem universal dos seis pontos \(R_r\) que seja independente da sequência.

## 5. Limite do resultado e tarefa seguinte

Não se demonstrou que as três posições-limite de cada segmento sejam distintas. Não se demonstrou que sua ordem seja a mesma em todos os segmentos. Também não se provou que as ordens escolhidas em oito segmentos sejam simultaneamente incompatíveis.

O próximo passo correto é estudar os parâmetros orientados de cruzamento. Para cada segmento \(S_i\), ordenar os índices \(j\) pelos parâmetros \(\lambda_{ij}\in(0,1)\), e traduzir cada comparação \(\lambda_{ij}<\lambda_{ik}\) em sinais de determinantes. Depois, verificar se as seis ordens de blocos por segmento podem ser realizadas simultaneamente com as 21 condições de cruzamento próprio e as condições de não concorrência tripla.
