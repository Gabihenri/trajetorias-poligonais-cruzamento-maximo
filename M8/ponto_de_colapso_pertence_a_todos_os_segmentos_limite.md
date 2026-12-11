# Fortalecimento do ramo com um único segmento colapsado em M=8

## Hipóteses

Considere uma sequência de trajetórias admissíveis com oito segmentos
\[
S_i^{(n)}=[P_{i-1}^{(n)},P_i^{(n)}],\qquad i=1,\ldots,8,
\]
que converge vértice a vértice para uma configuração-limite. Suponha:

1. exatamente um segmento, digamos \(S_k^{(n)}\), tem vetor-limite nulo;
2. os outros sete segmentos têm vetores-limite não nulos;
3. estamos no regime angular rígido de aproximação ao limite \(a(P^{(n)})\to\sqrt2/2\), no qual as classes direcionais são
   \[
   (S_1,S_2),\ (S_3,S_4),\ (S_5,S_6),\ (S_7,S_8),
   \]
   com as duas direções de classes distintas ortogonais ou separadas por \(\pi/4\) módulo \(\pi\), conforme a normalização rígida anterior.

Seja \(Q\) o limite do segmento colapsado, isto é,
\[
P_{k-1}^*=P_k^*=Q.
\]

O resultado anterior do ramo estabelece que todos os 21 cruzamentos próprios convergem para \(Q\).

## Proposição — o ponto de colapso pertence a todos os segmentos-limite

Sob as hipóteses acima,
\[
\boxed{Q\in S_i^*\quad\text{para todo }i=1,\ldots,8.}
\]

### Demonstração

Fixe um índice \(i\). Como há oito segmentos e o único par consecutivo a \(S_i\) (quando existente) não cruza propriamente, existem vários índices \(j\) não consecutivos a \(i\); em particular, escolha um deles. Para cada \(n\), o cruzamento próprio
\[
X_{ij}^{(n)}\in S_i^{(n)}\cap S_j^{(n)}
\]
está definido e, pelo resultado de concentração já demonstrado, satisfaz
\[
X_{ij}^{(n)}\longrightarrow Q.
\]

Os extremos de \(S_i^{(n)}\) convergem aos extremos de \(S_i^*\). Portanto os segmentos fechados convergem na distância de Hausdorff. Como \(X_{ij}^{(n)}\in S_i^{(n)}\) e \(X_{ij}^{(n)}\to Q\), necessariamente \(Q\in S_i^*\).

O índice \(i\) foi arbitrário. Logo a inclusão vale para os oito segmentos. \(\square\)

## Corolário — sobreposição limite em cada par consecutivo

Para cada par consecutivo \((S_{2r-1}^*,S_{2r}^*)\), com \(r=1,2,3,4\), seja
\[
R_r=P_{2r-1}^*
\]
o vértice compartilhado. Os dois segmentos-limite são colineares, pois pertencem à mesma classe direcional rígida, e ambos contêm \(Q\).

Consequentemente, ocorre exatamente uma das alternativas:

- **vértice compartilhado no ponto de concentração:** \(R_r=Q\);
- **sobreposição não trivial no limite:** \(R_r\ne Q\), e então ambos contêm todo o segmento \([Q,R_r]\).

De fato, se \(R_r\ne Q\), a convexidade dos segmentos e as inclusões \(Q,R_r\in S_{2r-1}^*\cap S_{2r}^*\) implicam
\[
[Q,R_r]\subseteq S_{2r-1}^*\cap S_{2r}^*,
\]
um segmento de comprimento positivo.

Assim, cada par consecutivo da configuração-limite ou se encontra em \(Q\), ou se sobrepõem ao longo de um trecho comum não degenerado. A segunda possibilidade não contradiz a admissibilidade das trajetórias finitas: a condição de não sobreposição não é necessariamente preservada no limite.

## Consequência para a investigação

O ramo de um único colapso fica reduzido a uma geometria limite muito rígida: os oito segmentos contêm o mesmo ponto \(Q\), e os quatro pares consecutivos têm sobreposição limite ou vértice comum em \(Q\).

Isso ainda **não** prova impossibilidade. Para excluir o ramo, será necessário demonstrar que nenhuma perturbação finita admissível pode realizar simultaneamente os 21 cruzamentos próprios com todos eles convergindo a \(Q\), ou obter uma contradição quantitativa adicional nas condições de primeira ordem/ordens superiores.

## Classificação lógica

- Inclusão \(Q\in S_i^*\) para todo \(i\): **provada**, dadas as hipóteses.
- Dicotomia para cada par consecutivo: **provada**.
- Impossibilidade do ramo de um único colapso: **não demonstrada**.
- Existência de perturbação admissível desse esqueleto: **não demonstrada**.

