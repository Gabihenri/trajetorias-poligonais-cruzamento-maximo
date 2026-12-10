# Demonstração geral da existência de trajetórias com cruzamento máximo

**Estado:** prova matemática de existência, baseada em convexidade estrita e escolha genérica racional.  
**Escopo:** contagem combinatória de cruzamentos. Não trata o funcional angular (a(P)) nem (A_M).

## Teorema

Para todo inteiro (M\geq 3), existe uma trajetória poligonal de (M) segmentos, com vértices de coordenadas inteiras, tal que todo par de segmentos não consecutivos se cruza propriamente e todos os pontos de cruzamento são distintos. Consequentemente, a trajetória atinge o limite combinatório
\[
Q(M)=\binom{M-1}{2}=\frac{(M-1)(M-2)}2.
\]

## 1. Pontos em um gráfico estritamente convexo

Fixe (M\geq3). Considere (M+1) pontos
\[
C_k=(k,y_k),\qquad k=0,1,\ldots,M,
\]
onde os números (y_k) satisfazem
\[
y_{k+1}-2y_k+y_{k-1}>0
\qquad (1\leq k\leq M-1).
\]
A condição diz que as inclinações das cordas consecutivas são estritamente crescentes. Portanto, os pontos estão em posição estritamente convexa, na ordem crescente de suas abscissas.

Uma propriedade elementar da convexidade estrita é: para quaisquer índices
\[
a<b<c<d,
\]
os segmentos (C_aC_c) e (C_bC_d) se intersectam em um único ponto interior a ambos. De fato, os quatro pontos formam um quadrilátero estritamente convexo na ordem (C_a,C_b,C_d,C_c) ao longo do contorno; os segmentos (C_aC_c) e (C_bC_d) são suas diagonais. Equivalentemente, as extremidades dos dois segmentos alternam na ordem dos pontos.

## 2. Permutação dos vértices da trajetória

Defina
\[
E=\left\lfloor\frac M2\right\rfloor+1
\]
e associe o vértice (P_i) ao ponto (C_{r_i}), onde
\[
r_{2k}=k,\qquad r_{2k+1}=E+k
\]
sempre que os índices forem válidos. Assim, a sequência de índices dos pontos visitados é
\[
0,E,1,E+1,2,E+2,\ldots,
\]
truncada após (P_M). É exatamente a ordem “índices pares, depois índices ímpares” usada pelo gerador computacional.

As arestas da trajetória são, portanto, cordas de (C_0,\ldots,C_M).

### Lema de alternância

Se (0\leq i<j\leq M-1) e (j\geq i+2), as duas arestas (P_iP_{i+1}) e (P_jP_{j+1}) têm extremidades alternadas na ordem crescente dos índices dos pontos (C_k).

**Prova.** Há quatro tipos, conforme a paridade dos índices das arestas. Escrevendo
\[
e_{2a+1}=C_aC_{E+a},\qquad
e_{2a+2}=C_{a+1}C_{E+a},
\]
para os índices válidos:

- Duas arestas ímpares distintas, com (b>a): (a<b<E+a<E+b).
- Duas arestas pares distintas, com (b>a): (a+1<b+1<E+a<E+b).
- Uma aresta ímpar (e_{2a+1}) seguida de uma par (e_{2b+2}), não consecutivas: (b\geq a+1), e (a<b+1<E+a<E+b).
- Uma aresta par (e_{2a+2}) seguida de uma ímpar (e_{2b+1}), não consecutivas: (b\geq a+2), e (a+1<b<E+a<E+b).

As desigualdades usam apenas os limites dos índices válidos e (E=\lfloor M/2\rfloor+1). Em cada caso, a ordem é alternada. \(\square\)

Pelo lema e pela propriedade das diagonais de um quadrilátero estritamente convexo, todo par de arestas não consecutivas se cruza propriamente.

## 3. Escolha genérica para tornar distintos os cruzamentos

A convexidade estrita, por si só, garante os cruzamentos próprios, mas não exclui concorrências de três ou mais retas-suporte. Precisamos escolher as ordenadas (y_0,\ldots,y_M) evitando essas degenerescências.

Comece com (y_k=k^2+\varepsilon_k), onde cada \(\varepsilon_k\) varia em um intervalo aberto suficientemente pequeno em torno de zero. Como
\[
(k+1)^2-2k^2+(k-1)^2=2,
\]
se, por exemplo, \(|\varepsilon_k|<1/4\) para todo (k), então
\[
y_{k+1}-2y_k+y_{k-1}
=2+\varepsilon_{k+1}-2\varepsilon_k+\varepsilon_{k-1}>0.
\]
Logo, todo esse cubo aberto de parâmetros preserva a convexidade estrita.

Imponha agora as seguintes condições adicionais:

1. Nenhum trio de pontos (C_k) é colinear.
2. Nenhum trio de retas-suporte de três cordas cujos seis extremos sejam distintos é concorrente.

Cada violação é descrita pela anulação de um polinômio nos parâmetros \(\varepsilon_0,\ldots,\varepsilon_M\): determinantes de colinearidade no primeiro caso e determinantes de concorrência de três retas no segundo.

Esses polinômios não são identicamente nulos. Para a colinearidade, basta variar a ordenada de um dos três pontos, mantendo os outros dois fixos: como as abscissas são distintas, o determinante varia não trivialmente. Para três cordas com seis extremos distintos, fixe duas retas-suporte não coincidentes e varie a ordenada de um extremo da terceira corda, mantendo seu outro extremo fixo; a terceira reta pode ser deslocada e não precisa passar pela interseção das duas primeiras. Portanto, a condição de concorrência também não é uma identidade polinomial.

Há apenas um número finito de trios de pontos e de trios de cordas. Assim, o conjunto proibido é uma união finita de conjuntos de zeros de polinômios não nulos. Tal união não contém nenhum aberto. Seu complemento é denso e aberto no cubo de parâmetros. Como os racionais são densos, existe uma escolha racional de todos os \(\varepsilon_k\) que preserva a convexidade e evita simultaneamente todas as degenerescências listadas.

## 4. Por que os pontos de cruzamento são distintos

Suponha que dois pares distintos de arestas não consecutivas produzam o mesmo ponto de cruzamento. Então pelo menos três retas-suporte de arestas distintas passam por esse ponto.

- Se duas dessas arestas são adjacentes na trajetória, suas retas se encontram no vértice comum. A terceira reta passaria por esse vértice; isso faria três pontos (C_k) colineares, contrariando a condição 1.
- Se as três arestas são duas a duas disjuntas em seus extremos, suas seis extremidades são distintas e as três retas seriam concorrentes, contrariando a condição 2.

Logo, nenhum ponto é contado como cruzamento de dois pares diferentes de arestas. Todos os cruzamentos próprios são distintos.

## 5. Coordenadas inteiras

A escolha racional dos \(\varepsilon_k\) fornece pontos (C_k) com coordenadas racionais. Multiplicando todas as coordenadas por um mesmo denominador comum positivo, obtemos coordenadas inteiras. Essa homotetia preserva convexidade, incidência, interioridade e distinção dos cruzamentos.

Isso conclui a prova do teorema. \(\square\)

## 6. Contagem

Há (M) arestas. O número de pares não consecutivos é
\[
\binom M2-(M-1)
=\frac{M(M-1)}2-(M-1)
=\frac{(M-1)(M-2)}2.
\]
Como todos esses pares se cruzam propriamente e os pontos de cruzamento são distintos, a trajetória realiza exatamente (Q(M)) cruzamentos distintos, atingindo o limite combinatório.

## 7. Relação com os dados M=3 a M=30

O CSV e o verificador do diretório registram 28 realizações inteiras obtidas por busca computacional. Esses dados são exemplos finitos e verificações reproduzíveis; não são usados como premissa da prova acima.

O gerador atual escolhe perturbações inteiras aleatórias e pode rejeitar tentativas com degenerescências. A prova de existência usa escolha racional genérica em um aberto, não afirma que cada semente ou cada grade finita do gerador necessariamente encontre uma realização.

## 8. Limites do resultado

- O teorema prova existência de trajetórias inteiras para todo (M\geq3) que atingem o máximo **combinatório** de cruzamentos.
- Não fornece uma fórmula fechada simples para as coordenadas inteiras em função de (M).
- Não otimiza o funcional angular (a(P)) e não implica nenhuma fórmula para (A_M).
- A prova usa a possibilidade de escolha genérica racional; uma construção determinística explícita com limites de tamanho de coordenadas permanece como problema separado.
