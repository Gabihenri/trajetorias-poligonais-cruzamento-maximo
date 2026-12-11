# Ramo S2 colapsado — condições de primeira ordem com retas móveis

## Correção metodológica

Para S2 cruzar propriamente Sj, não basta comparar P1 e P2 com a reta-limite de Sj. A própria reta Sj se desloca com epsilon. O teste correto usa o determinante orientado da reta móvel em cada extremo de S2.

Assuma uma expansão regular de primeira ordem:
\[
P_1^\varepsilon=\varepsilon U_1+o(\varepsilon),\quad
P_2^\varepsilon=\varepsilon U_2+o(\varepsilon),
\]
e, para os vértices que colapsam a Q,
\[
P_i^\varepsilon=\varepsilon U_i+o(\varepsilon).
\]
Use o esqueleto normalizado:
\[
P_3^*=(\beta,\beta),\quad
P_5^*=(0,\gamma),\quad
P_7^*=(\delta,-\delta),\quad
P_8^*=(\eta,-\eta),
\]
com \(\beta,\gamma,\delta\ne0\), \(\eta\ne\delta\) para S8 não degenerado.

## Determinante correto

Para cada \(j\), defina
\[
F_j^\varepsilon(X)=
\det(P_j^\varepsilon-P_{j-1}^\varepsilon,
X-P_{j-1}^\varepsilon).
\]
A interseção própria de S2 com Sj exige exatamente
\[
F_j^\varepsilon(P_1^\varepsilon)
F_j^\varepsilon(P_2^\varepsilon)<0.
\]
Se as expansões de primeira ordem existem, escreva
\[
F_j^\varepsilon(P_k^\varepsilon)
=\varepsilon L_{jk}+o(\varepsilon).
\]
Uma condição necessária é \(L_{j1}L_{j2}\le0\); se ambos os coeficientes forem não nulos, a desigualdade é estrita. Quando um coeficiente zera, a primeira ordem não decide e é preciso avançar de ordem.

## Expansões explícitas para j=4,...,8

Escreva \(U_i=(x_i,y_i)\) e \(k_i=x_i+y_i\). Com a orientação acima, os coeficientes lineares são:

\[
\begin{aligned}
L_{4k}&=\beta[(x_k-y_k)-(x_4-y_4)],\\
L_{5k}&=\gamma(x_4-x_k),\\
L_{6k}&=\gamma(x_k-x_6),\\
L_{7k}&=\delta[(x_k+y_k)-(x_6+y_6)],\\
L_{8k}&=(\eta-\delta)(x_k+y_k)+\delta k_8-\eta k_7,
\end{aligned}
\]
para \(k=1,2\).

Assim, o teste de primeira ordem para S2 atravessar todos os cinco segmentos é:
\[
L_{41}L_{42}\le0,\quad
L_{51}L_{52}\le0,\quad
L_{61}L_{62}\le0,\quad
L_{71}L_{72}\le0,\quad
L_{81}L_{82}\le0.
\]
Para cada par com ambos os coeficientes não nulos, o produto deve ser estritamente negativo.

## Consequência importante

As três desigualdades simplificadas obtidas ao tratar as retas-limite como fixas não são um certificado válido em geral. Os termos \(x_4-y_4\), \(x_4\), \(x_6\), \(x_6+y_6\), \(k_7\) e \(k_8\) são deslocamentos de reta e não podem ser omitidos.

## Estado

- Critério determinantal exato para cada cruzamento: **provado**.
- Expansões lineares acima: **válidas sob a hipótese de expansão regular indicada**.
- Incompatibilidade do sistema: **não estabelecida**.
- Existência de perturbação completa: **em aberto**.

O próximo passo correto é resolver ou certificar a viabilidade simultânea dessas cinco desigualdades, acopladas às condições de cruzamento de S1 e às demais incidências. Zeros nos coeficientes exigem análise de ordem superior, não descarte.
