# M=8 — coalescência universal nos quatro pares consecutivos rígidos

**Classificação:** teorema necessário para toda sequência quase ótima, após normalização pelo maior segmento. Corrige a versão anterior, que afirmava indevidamente coalescência para os sete pares consecutivos. Não implica, isoladamente, contradição nem determina \(A_8\).

## Enunciado correto

Seja \((P^{(n)})\) uma sequência admissível de trajetórias com oito segmentos e
\[
a(P^{(n)})\longrightarrow\frac{\sqrt2}{2}.
\]
Normalize cada trajetória por semelhança euclidiana de modo que
\[
P_0^{(n)}=0,\qquad \max_i|S_i^{(n)}|=1.
\]
A rigidez angular estabelecida para M8 implica, após escolher representantes angulares coerentes,
\[
(\theta_1,\ldots,\theta_8)
\longrightarrow
(\theta,\theta,\theta+\pi/4,\theta+\pi/4,
\theta+\pi/2,\theta+\pi/2,\theta+3\pi/4,\theta+3\pi/4)
\pmod\pi.
\]
Assim, apenas os quatro pares consecutivos
\[
(S_1,S_2),\ (S_3,S_4),\ (S_5,S_6),\ (S_7,S_8)
\]
têm distância angular projetiva tendendo a zero.

Fixe um desses pares, \((S_k,S_{k+1})\), com \(k\in\{1,3,5,7\}\), e um índice \(j\) que cruza obrigatoriamente ambos:
\[
|j-k|\ge2,\qquad |j-(k+1)|\ge2.
\]
Sejam \(X_{j,k}^{(n)}=S_j^{(n)}\cap S_k^{(n)}\) e \(X_{j,k+1}^{(n)}=S_j^{(n)}\cap S_{k+1}^{(n)}\) os cruzamentos próprios. Então
\[
\boxed{
|X_{j,k}^{(n)}-X_{j,k+1}^{(n)}|
\le
\frac{8\sin\delta_k^{(n)}}{a(P^{(n)})^2}
\longrightarrow0,
}
\]
onde \(\delta_k^{(n)}=d_\pi(\theta_k^{(n)},\theta_{k+1}^{(n)})\).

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
Os denominadores não se anulam porque \(S_j\) cruza propriamente ambos os segmentos. Além disso, ambos os pares são não consecutivos, portanto
\[
|[w_j,u_k]|\ge a(P^{(n)}),\qquad
|[w_j,u_{k+1}]|\ge a(P^{(n)}).
\]
A normalização implica que a distância entre quaisquer dois vértices é no máximo 8, pois existe um caminho poligonal com no máximo oito arestas, cada uma de comprimento no máximo 1. Logo
\[
|[P_k-A_j,w_j]|\le |P_k-A_j|\le8.
\]
Como \(|[u_k,u_{k+1}]|=\sin\delta_k^{(n)}\), obtemos
\[
|t_k-t_{k+1}|
\le
\frac{8\sin\delta_k^{(n)}}{a(P^{(n)})^2}.
\]
Como \(|w_j|=1\), essa diferença é exatamente a distância entre os dois pontos de cruzamento. Para \(k\in\{1,3,5,7\}\), a rigidez angular fornece \(\delta_k^{(n)}\to0\), e \(a(P^{(n)})\to\sqrt2/2>0\). Isso conclui a prova.

## Inventário exato das incidências

| Par rígido | Índices \(j\) que cruzam ambos | Quantidade |
|---|---|---:|
| (1,2) | 4, 5, 6, 7, 8 | 5 |
| (3,4) | 1, 6, 7, 8 | 4 |
| (5,6) | 1, 2, 3, 8 | 4 |
| (7,8) | 1, 2, 3, 4, 5 | 5 |
| **Total** | | **18** |

As 18 são comparações entre pares de cruzamentos. Não se afirma que sejam 18 pontos distintos de coalescência, nem que todos os limites coincidam.

## Por que os outros três pares não entram

Para \((S_2,S_3)\), \((S_4,S_5)\) e \((S_6,S_7)\), o padrão rígido tem distância angular projetiva tendendo a \(\pi/4\). Logo o numerador \(|[u_k,u_{k+1}]|\) tende a \(\sin(\pi/4)=\sqrt2/2\), e a estimativa não tende a zero. Não há base para declarar coalescência nesses pares.

## Alcance lógico

- As 18 coalescências são necessárias para qualquer sequência quase ótima.
- Não se conclui que os cruzamentos finitos coincidam; apenas suas distâncias tendem a zero.
- Não se conclui que os 18 limites sejam o mesmo ponto.
- O resultado não prova que exista uma sequência quase ótima: ainda falta uma construção que atinja o limite inferior correspondente.
- Também não prova um limite superior estrito menor que \(\sqrt2/2\).

## Próxima etapa

Cruzar as 18 incidências com os cruzamentos obrigatórios entre segmentos de direções-limite distintas. A análise deve manter separados os quatro pares rígidos e não atribuir coalescência aos três pares intermediários.
