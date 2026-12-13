# M8 — classificacao combinatoria dos conjuntos sobreviventes

## 1. Grafo-limite correto

Seja (I_+\subseteq\{1,\ldots,8\}) o conjunto dos segmentos com vetor-limite nao nulo, apos normalizar (max_i\|v_i^{(n)}\|=1).

Defina o grafo (G(I_+)):
- vertices: os indices de (I_+);
- arestas: pares ({i,j}\subset I_+) com (|i-j|\ge2).

No padrao angular candidato de M8, os grupos paralelos sao exatamente os pares consecutivos ({1,2},{3,4},{5,6},{7,8}). Portanto, todo par nao consecutivo pertence a grupos angulares distintos. O grafo tem, no universo completo, exatamente os 21 pares nao consecutivos:
[
\begin{aligned}
&(1,3),(1,4),(1,5),(1,6),(1,7),(1,8),\\
&(2,4),(2,5),(2,6),(2,7),(2,8),\\
&(3,5),(3,6),(3,7),(3,8),\\
&(4,6),(4,7),(4,8),\\
&(5,7),(5,8),(6,8).
\end{aligned}
]
Pelo lema de incidencia fechada, cada aresta de (G(I_+)) exige intersecao dos dois segmentos-limite correspondentes.

## 2. Formula para o numero de arestas

Se (k=|I_+|) e (a(I_+)) e o numero de pares adjacentes consecutivos que estao simultaneamente em (I_+), entao:
[
|E(G(I_+))|=\binom{k}{2}-a(I_+).
]
Justificativa: entre os (inom{k}{2}) pares de indices sobreviventes, exatamente os (a(I_+)) pares consecutivos nao sao exigidos a cruzar. Todos os demais sao pares nao consecutivos.

Esta formula fornece uma verificacao simples e independente para qualquer enumeracao computacional.

## 3. Reducao por reversao da trajetoria

A reversao (i\mapsto9-i) preserva a condicao (|i-j|\ge2), logo preserva o tipo combinatorio do grafo. Enumerando os subconjuntos nao vazios modulo essa involucao, obtemos 135 classes, em vez de 255 subconjuntos.

Distribuicao por cardinalidade:

| (k=|I_+|) | Classes modulo reversao |
|---:|---:|
| 1 | 4 |
| 2 | 16 |
| 3 | 28 |
| 4 | 38 |
| 5 | 28 |
| 6 | 16 |
| 7 | 4 |
| 8 | 1 |
| **Total** | **135** |

A contagem segue da acao da involucao: existem 16 subconjuntos fixos entre os 256 subconjuntos totais (cada par espelhado de indices e escolhido em conjunto ou omitido em conjunto). Assim, o numero de orbitas incluindo o vazio e ((256+16)/2=136); excluindo o vazio, 135.

## 4. Distribuicao de arestas por cardinalidade

A enumeracao exata das 135 classes fornece:

| (k) | Numero de classes por numero de arestas |
|---:|---|
| 1 | 4 classes com 0 |
| 2 | 4 com 0; 12 com 1 |
| 3 | 3 com 1; 15 com 2; 10 com 3 |
| 4 | 3 com 3; 16 com 4; 16 com 5; 3 com 6 |
| 5 | 2 com 6; 12 com 7; 12 com 8; 2 com 9 |
| 6 | 2 com 10; 8 com 11; 6 com 12 |
| 7 | 1 com 15; 3 com 16 |
| 8 | 1 com 21 |

Esses numeros sao classes modulo reversao, nao subconjuntos rotulados.

## 5. Interpretacao e limite logico

A enumeracao nao e uma classificacao geometrica de viabilidade. Ela apenas identifica quantas incidencias fechadas sao obrigatorias em cada estrato (I_+).

Em particular:
- (k=1): o lema nao impoe incidencia entre segmentos sobreviventes;
- (k=2): pode haver zero ou uma incidencia obrigatoria;
- (k\ge3): o numero de incidencias aumenta, mas multiplas intersecoes podem colapsar no mesmo ponto;
- (k=8): todas as 21 incidencias fechadas sao necessarias no limite.

Nao se pode concluir que uma classe e impossivel apenas porque seu grafo tem muitas arestas. E necessario incorporar a geometria dos quatro grupos de direcoes e a ordem dos pontos de intersecao nos segmentos.

## 6. Proximo passo matematico

Priorizar os estratos (k\ge4), onde existem varias incidencias simultaneas. Para cada classe, construir o sistema de incidencias fechadas com parametros (s_{ij},t_{ij}\in[0,1]), preservando a identidade de vertices compartilhados. A seguir, separar:
1. intersecoes interiores no limite;
2. intersecoes em extremidades;
3. coincidencias de tres ou mais incidencias no mesmo ponto.

Os estratos (k\le3) permanecem como casos de degeneracao severa e nao podem ser descartados por esta contagem.
