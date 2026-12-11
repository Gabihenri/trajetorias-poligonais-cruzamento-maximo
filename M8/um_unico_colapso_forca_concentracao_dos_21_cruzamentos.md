# M=8 — consequência universal de um único segmento colapsado

## Proposição

Considere uma sequência quase ótima normalizada, com
\[
a(P^{(n)})\to\sqrt2/2,
\]
e suponha que exatamente um dos oito segmentos, digamos \(S_k^{(n)}\), tenha comprimento tendendo a zero, enquanto os outros sete tenham limites vetoriais não nulos.

Então todas as oito retas-suporte-limite passam pelo ponto
\[
Q=P_{k-1}^*=P_k^*,
\]
e os 21 pontos de cruzamento obrigatórios convergem para esse mesmo ponto:
\[
\boxed{X_{ij}^{(n)}\to Q\quad
(1\le i<j\le8,\ j-i\ge2).}
\]

## Prova

Como \(S_k\) colapsa, seus extremos convergem a \(Q\). Para todo segmento \(S_j\) não consecutivo a \(S_k\), o cruzamento obrigatório \(X_{kj}^{(n)}\) pertence a \(S_k^{(n)}\). Logo
\[
X_{kj}^{(n)}\to Q.
\]
Como \(S_j^{(n)}\) converge a um segmento não degenerado, seu ponto-limite pertence à reta-suporte-limite de \(S_j\). Portanto essa reta passa por \(Q\).

Os dois segmentos adjacentes a \(S_k\), quando existem, também têm \(Q\) como extremo comum no limite; como seus vetores-limite são não nulos, suas retas-suporte passam por \(Q\). Assim, todas as oito retas-suporte-limite passam por \(Q\).

Pela rigidez angular para \(M=8\), as direções-limite são as quatro classes
\[
0,\quad \pi/4,\quad \pi/2,\quad 3\pi/4\pmod\pi,
\]
cada uma repetida em um par consecutivo. Portanto, retas-suporte-limite de classes distintas são não paralelas e se intersectam unicamente em \(Q\).

Todo par não consecutivo pertence a classes de direção distintas: dentro de cada par de direções iguais, os segmentos são consecutivos e não entram na lista de cruzamentos obrigatórios. Para cada par não consecutivo \((i,j)\), os segmentos-limite são não degenerados e suas retas-suporte-limite distintas se encontram em \(Q\). Como os cruzamentos finitos convergem, por compactação, a um ponto pertencente às duas retas, esse limite só pode ser \(Q\).

Conclui-se que os 21 cruzamentos convergem a \(Q\).

## Consequência e limite

O resultado mostra que um único colapso já força uma concentração total dos 21 cruzamentos no mesmo ponto-limite, embora apenas três grupos \(R_1,\ldots,R_6\) sejam identificados diretamente pelo grafo de coalescências.

Não há contradição imediata: admissibilidade exige que os cruzamentos sejam distintos em cada trajetória finita, mas permite que distâncias entre eles tendam a zero ao longo de uma sequência.

A proposição depende de:
1. exatamente um segmento colapsar;
2. os outros sete terem limites vetoriais não nulos;
3. a rigidez angular de igualdade já demonstrada;
4. a existência dos 21 cruzamentos próprios em cada trajetória.

Ela não elimina o ramo de colapso simples. O próximo passo é estudar as escalas relativas dos 21 cruzamentos que se concentram em \(Q\), em particular os sinais dos determinantes orientados após a normalização por uma escala comum.
