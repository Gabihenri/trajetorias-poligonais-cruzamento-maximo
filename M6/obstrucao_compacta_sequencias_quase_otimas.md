# M=6 — obstrução compacta à não degeneração de sequências quase ótimas

Data: 10/12/2026  
Dependências: `estabilidade_angular_perto_raiz3_2.md` e `colapso_relativo_pontos_cruzamento.md`.

## Teorema (obstrução por compactação)

Não existe uma sequência de trajetórias admissíveis de seis segmentos \(P^{(n)}\), normalizadas por
\[
\operatorname{diam}\{P^{(n)}_0,\ldots,P^{(n)}_6\}=1,
\]
que satisfaça simultaneamente:

1. \(a(P^{(n)})\to\sqrt3/2\);
2. existe \(\delta>0\) tal que todos os seis comprimentos de segmentos são pelo menos \(\delta\);
3. existe \(\eta>0\) tal que, para cada um dos pares consecutivos \((S_1,S_2),(S_3,S_4),(S_5,S_6)\), os dois cruzamentos com a transversal escolhida na demonstração anterior têm parâmetros de segmento em \([\eta,1-\eta]\) nos dois segmentos do par e na transversal.

A condição 3 significa que os cruzamentos selecionados permanecem uniformemente no interior dos três segmentos envolvidos, não se aproximando de suas extremidades.

## Demonstração

Como os vértices estão em um conjunto limitado e fechado após a normalização, existe uma subsequência ao longo da qual os sete vértices convergem. A condição 2 garante que os segmentos-limite continuam não degenerados.

Considere, por exemplo, \((S_3,S_4)\), cuja transversal é \(S_1\). Denote por \(X_n=S_1^{(n)}\cap S_3^{(n)}\) e \(Y_n=S_1^{(n)}\cap S_4^{(n)}\) os cruzamentos próprios.

A estimativa de colapso normalizada implica
\[
|X_n-Y_n|\to0.
\]
Pela condição 3, os parâmetros dos dois pontos nos segmentos correspondentes pertencem ao compacto \([\eta,1-\eta]\). Extraindo outra subsequência, esses parâmetros convergem. Como os vértices convergem, os pontos \(X_n,Y_n\) convergem para um mesmo ponto \(X\), que pertence ao interior dos segmentos-limite \(S_3^*\) e \(S_4^*\).

Pela estabilidade angular, as direções de \(S_3^{(n)}\) e \(S_4^{(n)}\) tornam-se paralelas. Como ambos os segmentos compartilham o vértice \(P_3^{(n)}\), seus segmentos-limite estão na mesma reta que passa por \(P_3^*\). Como ambos contêm \(X\) em seus interiores, os interiores dos segmentos-limite se sobrepõem em uma vizinhança de \(X\).

Isso contradiz a condição de não sobreposição colinear da admissibilidade, que também deve excluir a sobreposição dos segmentos consecutivos. Logo as três condições não podem valer simultaneamente. \(\square\)

## Consequência lógica

Toda sequência admissível com \(a(P^{(n)})\to\sqrt3/2\), se existir, precisa perder pelo menos uma das uniformidades:

- algum comprimento de segmento tende a zero ao longo de uma subsequência; ou
- algum cruzamento selecionado se aproxima de uma extremidade de um dos segmentos envolvidos.

Esta é uma disjunção necessária; não identifica qual mecanismo ocorre, nem prova que uma sequência quase ótima exista.

## Limites do resultado

- O teorema não demonstra \(A_6<\sqrt3/2\): uma sequência maximizante pode degenerar.
- Não fornece taxa para o comprimento mínimo ou para a distância dos cruzamentos às extremidades.
- A prova depende de a proibição de sobreposição colinear incluir pares consecutivos. Essa hipótese precisa coincidir com a definição formal adotada no projeto.
- Se a admissibilidade apenas proibir sobreposição entre pares não consecutivos, o argumento não estabelece contradição e deverá ser reformulado.

**Classificação:** teorema condicional demonstrado por compactação, com hipóteses explícitas.


## Corolário quantitativo em forma de mínimo

Para cada trajetória \(P^{(n)}\), denote por
\[
\ell_n=\min_{1\leq i\leq6}|S_i^{(n)}|
\]
o menor comprimento de segmento. Seja \(\mu_n\) o menor, entre todos os cruzamentos selecionados na condição 3 (para os três pares consecutivos), dos parâmetros normalizados de posição e de suas distâncias a 1:
\[
\mu_n=\min\{t,1-t:\ t\text{ é um parâmetro de um cruzamento selecionado em um dos segmentos envolvidos}\}.
\]
Defina
\[
\rho_n=\min\{\ell_n,\mu_n\}.
\]
Se \(a(P^{(n)})\to\sqrt3/2\), então necessariamente
\[
\boxed{\liminf_{n\to\infty}\rho_n=0.}
\]

**Prova.** Se o liminf fosse positivo, existiria \(c>0\) e uma subsequência na qual \(\ell_n\geq c\) e \(\mu_n\geq c\). Isso forneceria exatamente as uniformidades das condições 2 e 3 do teorema, contradizendo a obstrução compacta. Portanto, o liminf é zero. Extraindo uma subsequência, \(\rho_n\to0\). \(\square\)

**Leitura correta:** ao longo de alguma subsequência, o menor comprimento ou a menor margem de extremidade dos cruzamentos selecionados tende a zero. O corolário não determina qual dos dois mecanismos ocorre, nem afirma que todos os segmentos ou todos os cruzamentos degeneram.
