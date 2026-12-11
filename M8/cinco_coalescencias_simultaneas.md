# M=8 — cinco coalescências simultâneas: versão sem hipóteses auxiliares

**Classificação:** teorema necessário para toda sequência quase ótima, após normalização pelo maior segmento. Não prova inexistência nem existência de tal sequência.

## Enunciado

Seja \((P^{(n)})\) qualquer sequência de trajetórias admissíveis com oito segmentos tal que
\[
a(P^{(n)})\longrightarrow \frac{\sqrt2}{2}.
\]
Para cada \(n\), aplique uma semelhança euclidiana que translada \(P_0^{(n)}\) à origem e normaliza
\[
\max_{1\le i\le8}|S_i^{(n)}|=1.
\]
Sejam \(X_{j,1}^{(n)}=S_j^{(n)}\cap S_1^{(n)}\) e \(X_{j,2}^{(n)}=S_j^{(n)}\cap S_2^{(n)}\), para \(j=4,5,6,7,8\). Esses dez pontos existem e são cruzamentos próprios pela admissibilidade.

Então
\[
\boxed{\max_{4\le j\le8}
\left|X_{j,1}^{(n)}-X_{j,2}^{(n)}\right|\longrightarrow0.}
\]
Em particular, as cinco distâncias de coalescência tendem simultaneamente a zero. Não é necessário supor separadamente limitação dos vértices, dos comprimentos ou afastamento angular uniforme dos transversais.

## Prova

Escreva \(u_1^{(n)},u_2^{(n)}\) para vetores unitários nas direções de \(S_1^{(n)},S_2^{(n)}\). Para cada \(j\in\{4,\ldots,8\}\), escolha \(A_j^{(n)}=P_{j-1}^{(n)}\) e um vetor unitário \(w_j^{(n)}\) na direção de \(S_j^{(n)}\). A reta-suporte de \(S_j^{(n)}\) é parametrizada por
\[
X_j^{(n)}(t)=A_j^{(n)}+t w_j^{(n)}.
\]

Sejam \(t_{j,1}^{(n)}\) e \(t_{j,2}^{(n)}\) os parâmetros das interseções dessa reta com as retas-suporte de \(S_1^{(n)}\) e \(S_2^{(n)}\), respectivamente. Como \(P_2^{(n)}-P_1^{(n)}\) é paralelo a \(u_2^{(n)}\), a identidade determinantal para as duas retas dá
\[
|t_{j,1}^{(n)}-t_{j,2}^{(n)}|
=
\frac{
|[u_1^{(n)},u_2^{(n)}]|,
|[P_1^{(n)}-A_j^{(n)},w_j^{(n)}]|
}{
|[w_j^{(n)},u_1^{(n)}]|,
|[w_j^{(n)},u_2^{(n)}]|
}.
\]
Aqui \([x,y]\) denota o determinante dos vetores planares \(x,y\). A fórmula é válida porque os denominadores não se anulam: os pares \((1,j)\) e \((2,j)\) são não consecutivos.

Pela normalização, cada segmento tem comprimento no máximo 1. Logo
\[
|P_1^{(n)}-A_j^{(n)}|
\le |S_2^{(n)}|+\cdots+|S_{j-1}^{(n)}|
\le 7,
\]
e, portanto, o segundo fator do numerador é no máximo 7.

Defina
\[
\alpha_n=\arcsin(a(P^{(n)})).
\]
Para todo par não consecutivo, a distância angular projetiva é pelo menos \(\alpha_n\). Como \(j=4,\ldots,8\), ambos os pares \((1,j)\) e \((2,j)\) são não consecutivos. Assim,
\[
|[w_j^{(n)},u_i^{(n)}]|\ge\sin\alpha_n=a(P^{(n)}),
\qquad i=1,2.
\]
Além disso,
\[
|[u_1^{(n)},u_2^{(n)}]|
=\sin d_\pi(\theta_1^{(n)},\theta_2^{(n)}).
\]
Como \((1,2)\) é consecutivo, a rigidez angular do limite quase ótimo fornece
\[
d_\pi(\theta_1^{(n)},\theta_2^{(n)})\longrightarrow0.
\]
Consequentemente,
\[
|t_{j,1}^{(n)}-t_{j,2}^{(n)}|
\le
\frac{7\sin d_\pi(\theta_1^{(n)},\theta_2^{(n)})}
{a(P^{(n)})^2}
\longrightarrow0,
\]
pois \(a(P^{(n)})\to\sqrt2/2>0\).

Como \(w_j^{(n)}\) é unitário, a distância entre os dois pontos de interseção sobre a reta-suporte de \(S_j^{(n)}\) é exatamente \(|t_{j,1}^{(n)}-t_{j,2}^{(n)}|\). Ambos os pontos pertencem ao interior de \(S_j^{(n)}\). A estimativa é uniforme nos cinco índices \(j\), provando a conclusão simultânea.

## Consequências e alcance lógico

1. Em qualquer sequência quase ótima, depois da normalização indicada, cada transversal \(S_4,\ldots,S_8\) contém dois cruzamentos próprios distintos cuja distância tende a zero.
2. A conclusão não exige escolher subsequência convergente. Ela vale para a sequência normalizada inteira.
3. Pela compactação dos vértices sob essa normalização, toda subsequência possui uma subsequência convergente. Em qualquer limite subsequencial, os dois pontos de cruzamento de cada transversal têm o mesmo ponto-limite.
4. Isso não prova que os cinco pontos de coalescência sejam iguais entre si; cada transversal pode ter seu próprio ponto-limite.
5. Não há contradição automática com a admissibilidade finita: pontos distintos podem aproximar-se sem coincidir, e concorrências múltiplas podem surgir apenas no limite.

## Diferença em relação à versão anterior

A versão anterior assumia limitação das configurações, dos comprimentos relevantes e afastamento angular uniforme dos transversais. A normalização pelo maior segmento implica a limitação de todos os vértices, enquanto a própria condição quase ótima garante
\[
|[w_j^{(n)},u_i^{(n)}]|\ge a(P^{(n)})\to\sqrt2/2.
\]
Portanto essas hipóteses auxiliares são dispensáveis.

## Próximo problema

Usar a coalescência simultânea, agora incondicional para sequências quase ótimas, junto com as condições de ordem dos parâmetros \(t_{j,1}^{(n)},t_{j,2}^{(n)}\) e os cruzamentos entre \(S_4,\ldots,S_8\). O objetivo é obter uma incompatibilidade quantitativa uniforme ou construir uma família que satisfaça todas as desigualdades estritas.
