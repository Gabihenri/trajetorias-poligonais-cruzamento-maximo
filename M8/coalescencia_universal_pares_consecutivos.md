# M=8 — coalescência universal induzida por todos os pares consecutivos

**Classificação:** teorema necessário para toda sequência quase ótima, após normalização pelo maior segmento. Generaliza as cinco coalescências do par \((S_1,S_2)\). Não implica, isoladamente, contradição nem determina \(A_8\).

## Enunciado

Seja \((P^{(n)})\) uma sequência admissível de trajetórias com oito segmentos e
\[
a(P^{(n)})\longrightarrow\frac{\sqrt2}{2}.
\]
Normalize cada trajetória por semelhança euclidiana de modo que
\[
P_0^{(n)}=0,\qquad \max_i|S_i^{(n)}|=1.
\]
Fixe um par consecutivo \((S_k,S_{k+1})\), com \(1\le k\le7\), e um índice \(j\) que cruza obrigatoriamente ambos:
\[
|j-k|\ge2,\qquad |j-(k+1)|\ge2.
\]
Denote por \(X_{j,k}^{(n)}=S_j^{(n)}\cap S_k^{(n)}\) e \(X_{j,k+1}^{(n)}=S_j^{(n)}\cap S_{k+1}^{(n)}\) os cruzamentos próprios. Então
\[
\boxed{
|X_{j,k}^{(n)}-X_{j,k+1}^{(n)}|
\le
\frac{8\sin\delta_k^{(n)}}{a(P^{(n)})^2}
\longrightarrow0,
}
\]
onde \(\delta_k^{(n)}=d_\pi(\theta_k^{(n)},\theta_{k+1}^{(n)})\). A rigidez angular quase ótima dá \(\delta_k^{(n)}\to0\) para cada par consecutivo.

## Prova

Sejam \(u_k,u_{k+1}\) vetores unitários nas direções dos dois segmentos consecutivos, orientados segundo a trajetória. Eles compartilham o vértice \(P_k\). Parametrize a reta-suporte de \(S_j\) por
\[
X(t)=A_j+t w_j,
\]
com \(A_j=P_{j-1}\) e \(|w_j|=1\). Sejam \(t_k,t_{k+1}\) os parâmetros de suas interseções com as retas-suporte de \(S_k,S_{k+1}\).

A identidade determinantal para duas retas concorrentes nos suportes que passam por \(P_k\) fornece
\[
|t_k-t_{k+1}|=
\frac{
|[u_k,u_{k+1}]|\,|[P_k-A_j,w_j]|
}{
|[w_j,u_k]|\,|[w_j,u_{k+1}]|
}.
\]
Os denominadores são não nulos porque \(S_j\) cruza propriamente ambos os segmentos. Além disso, os dois pares são não consecutivos, portanto
\[
|[w_j,u_k]|\ge a(P^{(n)}),\qquad
|[w_j,u_{k+1}]|\ge a(P^{(n)}).
\]
A normalização implica que a distância entre quaisquer dois vértices é no máximo o comprimento de um caminho poligonal com no máximo oito arestas unitárias:
\[
|P_k-A_j|\le8.
\]
Logo
\[
|t_k-t_{k+1}|
\le
\frac{8\sin\delta_k^{(n)}}{a(P^{(n)})^2}.
\]
Como \(|w_j|=1\), essa diferença é exatamente a distância entre os dois pontos de cruzamento. Finalmente, a rigidez angular no limite \(a(P^{(n)})\to\sqrt2/2\) força a distância projetiva entre direções consecutivas a tender a zero. Isso prova o resultado.

## Inventário exato para oito segmentos

Para cada par consecutivo \((k,k+1)\), os índices \(j\) que cruzam ambos são:

| Par consecutivo | Índices transversais \(j\) | Quantidade |
|---|---|---:|
| (1,2) | 4, 5, 6, 7, 8 | 5 |
| (2,3) | 5, 6, 7, 8 | 4 |
| (3,4) | 1, 6, 7, 8 | 4 |
| (4,5) | 1, 2, 7, 8 | 4 |
| (5,6) | 1, 2, 3, 8 | 4 |
| (6,7) | 1, 2, 3, 4 | 4 |
| (7,8) | 1, 2, 3, 4, 5 | 5 |
| **Total** |  | **30** |

Portanto toda sequência quase ótima produz **30 coalescências de pares de cruzamentos**, uma para cada incidência transversal listada. As contagens são por incidência; cruzamentos individuais podem aparecer em mais de uma comparação.

## O que ainda não se pode concluir

- Não se conclui que os 30 pares colapsem em um único ponto.
- Não se conclui que qualquer cruzamento finito coincida com outro: as distâncias apenas tendem a zero.
- A admissibilidade não impõe separação mínima uniforme entre cruzamentos distintos.
- Não se pode inferir concorrência tripla na trajetória finita a partir de concorrência no limite.
- O resultado não prova que o supremo seja \(\sqrt2/2\), pois ainda falta construir sequência quase ótima; tampouco prova um limite superior estrito menor.

## Próxima etapa

Construir o grafo de incidências das 30 coalescências e combiná-lo com os cruzamentos entre os segmentos transversais. O alvo é encontrar uma desigualdade de ordem/segmento que seja incompatível com todas as condições de interioridade, ou identificar um padrão de escalas que permita uma construção quase ótima.
