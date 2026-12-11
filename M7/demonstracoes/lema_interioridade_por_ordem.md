# Lema de interioridade dos cruzamentos em coordenadas duais — M=7

## 1. Configuração

Considere sete retas duais distintas
\[
L_i:\ y=t_i x-z_i,\qquad i=1,\ldots,7,
\]
com inclinações distintas \(t_i\). Para \(i\ne j\), denote por
\[
x_{ij}=\frac{z_i-z_j}{t_i-t_j}
\]
a abscissa da interseção \(L_i\cap L_j\).

A trajetória primal é formada pelos segmentos das retas \(L_i\), na ordem \(i=1,\ldots,7\). Para um segmento interno \(i\in\{2,3,4,5,6\}\), seus extremos são as interseções com \(L_{i-1}\) e \(L_{i+1}\). Um cruzamento com \(L_j\), \(j\notin\{i-1,i,i+1\}\), ocorre no interior desse segmento exatamente quando
\[
\min(x_{i,i-1},x_{i,i+1})<x_{ij}<
\max(x_{i,i-1},x_{i,i+1}).
\]

As retas extremas \(L_1,L_7\) não impõem condições análogas entre duas interseções consecutivas: os extremos livres \(P_0,P_7\) podem ser escolhidos depois, suficientemente além de todos os cruzamentos finitos relevantes.

## 2. Determinante orientado

Defina, para índices distintos,
\[
D_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
\]
Uma subtração direta fornece a identidade
\[
x_{ij}-x_{ik}
=\frac{D_{ijk}}{(t_i-t_j)(t_i-t_k)}.
\]

Em particular, para \(k=i-1\) e \(k=i+1\),
\[
(x_{ij}-x_{i,i-1})(x_{ij}-x_{i,i+1})
=
\frac{D_{ij,i-1}D_{ij,i+1}}
{(t_i-t_j)^2(t_i-t_{i-1})(t_i-t_{i+1})}.
\]

Como \(t_i\ne t_j\), o fator quadrático do denominador é positivo. Portanto, a condição estrita de interioridade é equivalente a
\[
\boxed{
D_{ij,i-1}D_{ij,i+1}
(t_i-t_{i-1})(t_i-t_{i+1})<0.
}
\tag{I_{ij}}
\]

Essa é uma equivalência algébrica exata, não uma condição apenas necessária.

## 3. Aplicação às 2.520 ordens

Fixando a orientação \(t_1<t_3\) e usando a transformação afim comum das inclinações para impor \(t_1=0,t_3=1\), cada ordem estrita restante determina os sinais de
\[
(t_i-t_{i-1})(t_i-t_{i+1}).
\]
Logo, para cada ordem, as vinte condições \(I_{ij}\), com
\[
i=2,\ldots,6,\qquad
j\in\{1,\ldots,7\}\setminus\{i-1,i,i+1\},
\]
podem ser escritas como vinte condições de sinal sobre produtos de determinantes orientados.

Há exatamente cinco escolhas de \(i\) e quatro escolhas de \(j\) para cada \(i\): vinte condições no total.

A redução é útil porque separa:
1. **dados combinatórios da ordem:** os sinais de \((t_i-t_{i-1})(t_i-t_{i+1})\);
2. **dados geométricos restantes:** os sinais e magnitudes dos determinantes \(D_{ijk}\), que dependem também das alturas \(z_i\).

A ordem, sozinha, não decide a viabilidade. Ela apenas fixa o fator de sinal que aparece em cada desigualdade.

## 4. Cuidado com a interpretação

As vinte desigualdades acima garantem que, para cada segmento interno, todos os cruzamentos com retas não adjacentes estejam estritamente entre seus dois vértices consecutivos. Isso trata a interioridade no segmento que contém o cruzamento.

Para concluir a admissibilidade completa, ainda é necessário verificar:
- que os cruzamentos são próprios e não degenerados;
- que nenhum par de retas relevantes coincide;
- que não há concorrência de três ou mais retas;
- que os extremos livres dos segmentos \(1\) e \(7\) podem ser escolhidos simultaneamente para conter todos os cruzamentos exigidos;
- que a classificação cobre todas as ordens após a normalização.

As desigualdades estritas de interioridade, por si sós, não substituem essas verificações.

## 5. Consequência metodológica

O primeiro filtro para uma ordem \(\pi\) não deve ser uma amostra numérica arbitrária de inclinações. Deve ser a lista exata dos cinco sinais
\[
\operatorname{sgn}\big((t_i-t_{i-1})(t_i-t_{i+1})\big),
\quad i=2,\ldots,6,
\]
seguida da imposição das vinte desigualdades \(I_{ij}\).

Uma futura enumeração pode agrupar ordens que produzam o mesmo vetor desses cinco sinais. Esse agrupamento é apenas um pré-filtro: ordens no mesmo grupo ainda podem diferir nas magnitudes relativas das inclinações e, portanto, na viabilidade das desigualdades completas.

**Status:** identidade algébrica demonstrada. Nenhuma das 2.520 ordens foi eliminada nesta etapa; não há ainda resultado de contagem de ordens geometricamente realizáveis.
