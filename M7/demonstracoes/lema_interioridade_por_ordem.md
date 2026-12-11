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

As retas extremas \(L_1,L_7\) têm um único vértice prescrito, respectivamente \(P_1=L_1\cap L_2\) e \(P_6=L_6\cap L_7\). Seus extremos livres não eliminam todas as condições: os cruzamentos exigidos em cada reta extrema precisam estar no mesmo semieixo a partir do vértice prescrito. Isso será formalizado na Seção 4.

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

## 4. Condições adicionais nas duas retas extremas

Na reta extrema \(L_1\), os cruzamentos requeridos com \(L_j\), \(j=3,4,5,6,7\), devem todos ficar no mesmo lado de \(P_1=L_1\cap L_2\). Como o outro extremo \(P_0\) é livre, isso é também suficiente para escolher um segmento \(S_1\) que contenha todos esses pontos: basta colocar \(P_0\) além do mais distante deles, no semieixo oposto a partir de \(P_1\).

Algebricamente, deve existir um sinal \(\varepsilon_1\in\{-1,+1\}\) tal que
\[
\varepsilon_1(x_{1j}-x_{12})>0
\quad(j=3,4,5,6,7).
\]
Analogamente, na reta \(L_7\), deve existir \(\varepsilon_7\in\{-1,+1\}\) tal que
\[
\varepsilon_7(x_{7j}-x_{76})>0
\quad(j=1,2,3,4,5).
\]
Essas são dez desigualdades adicionais, agrupadas em dois sinais comuns. Como
\[
x_{ij}-x_{ik}=\frac{D_{ijk}}{(t_i-t_j)(t_i-t_k)},
\]
elas também podem ser expressas exatamente por sinais de determinantes e diferenças de inclinações.

Portanto, a redução completa da interioridade exige vinte condições para as cinco retas internas **e** as dez condições de semieixo para as duas retas extremas. A contagem de trinta condições é uma contagem de incidências ordenadas (cada cruzamento é verificado em cada reta que o contém), não de trinta cruzamentos distintos.

## 5. Cuidado com a interpretação

As vinte desigualdades internas e as dez condições de semieixo extremas garantem a interioridade de todos os cruzamentos nos sete segmentos, depois de escolher os extremos livres. Isso trata a interioridade no segmento que contém o cruzamento.

Para concluir a admissibilidade completa, ainda é necessário verificar:
- que os cruzamentos são próprios e não degenerados;
- que nenhum par de retas relevantes coincide;
- que não há concorrência de três ou mais retas;
- que os extremos livres dos segmentos \(1\) e \(7\) podem ser escolhidos simultaneamente para conter todos os cruzamentos exigidos;
- que a classificação cobre todas as ordens após a normalização.

As desigualdades estritas de interioridade, por si sós, não substituem essas verificações.

## 6. Consequência metodológica

O primeiro filtro para uma ordem \(\pi\) não deve ser uma amostra numérica arbitrária de inclinações. Deve ser a lista exata dos cinco sinais
\[
\operatorname{sgn}\big((t_i-t_{i-1})(t_i-t_{i+1})\big),
\quad i=2,\ldots,6,
\]
seguida da imposição das vinte desigualdades \(I_{ij}\).

Uma futura enumeração pode agrupar ordens que produzam o mesmo vetor desses cinco sinais. Esse agrupamento é apenas um pré-filtro: ordens no mesmo grupo ainda podem diferir nas magnitudes relativas das inclinações e, portanto, na viabilidade das desigualdades completas.

**Status:** identidade algébrica demonstrada e condições das retas extremas explicitadas. Nenhuma das 2.520 ordens foi eliminada nesta etapa; não há ainda resultado de contagem de ordens geometricamente realizáveis.

## 7. Decomposição em câmaras de sinais e sistemas lineares

A equivalência da Seção 2 permite uma redução útil para a etapa de viabilidade. Fixe uma ordem estrita das inclinações (t_1,ldots,t_7). Os sinais dos fatores (t_i-t_j) ficam então determinados. Cada diferença
[
x_{ij}-x_{ik}=rac{D_{ijk}}{(t_i-t_j)(t_i-t_k)}
]
tem sinal igual ao sinal de (D_{ijk}), multiplicado por um fator conhecido pela ordem.

Para cada condição interna (I_{ij}), a exigência de que o produto das duas diferenças seja negativo equivale à disjunção de duas alternativas:
[
egin{cases}
x_{ij}-x_{i,i-1}>0,\
x_{ij}-x_{i,i+1}<0,
end{cases}
qquad	ext{ou}qquad
egin{cases}
x_{ij}-x_{i,i-1}<0,\
x_{ij}-x_{i,i+1}>0.
end{cases}
]
Depois de fixar uma alternativa para cada par interno, e os dois sinais comuns das retas extremas, todas as condições tornam-se desigualdades estritas lineares nas alturas (z_1,ldots,z_7), pois cada (D_{ijk}) é linear em (z).

Assim, para uma ordem fixa, a viabilidade geométrica pode ser decomposta em câmaras de sinais. Cada câmara é um sistema homogêneo da forma
[
A(t)z>0.
]
Para inclinações racionais fixadas, o teorema de Gordan fornece uma dicotomia exata: ou existe (z) que satisfaz estritamente o sistema, ou existe um vetor não nulo (lambdage0) com
[
lambda^{mathsf T}A(t)=0.
]
Esse vetor é um certificado de inviabilidade daquela câmara para aquelas inclinações.

**Limite desta redução:** um certificado em uma escolha de inclinações não elimina automaticamente a mesma câmara para todos os valores dos gaps. Para uma conclusão uniforme, é necessário provar que o certificado permanece não negativo em todo o domínio dos gaps considerado, ou cobrir esse domínio por regiões certificadas. Também é necessário cobrir todas as câmaras de sinais e todas as ordens normalizadas. Os lotes de certificados já registrados não satisfazem, por si sós, essa cobertura global.

## 8. Consequência para a estratégia de classificação

A classificação não deve identificar os 768 padrões dos fatores de denominador com 768 casos geométricos. Eles apenas determinam os sinais conhecidos que convertem as desigualdades de interioridade em alternativas sobre os determinantes. O objeto de classificação efetivo é o conjunto de câmaras de sinais dos determinantes compatíveis com:
1. uma das 2.520 ordens normalizadas;
2. as vinte condições internas de cruzamento;
3. os dois grupos de cinco condições nas retas extremas;
4. as condições de não concorrência e não degeneração.

O uso dos certificados de Gordan é adequado depois de fixada uma câmara. A pendência central passa a ser demonstrar uma cobertura sem lacunas das câmaras relevantes, com certificados uniformes nos gaps quando estes não estiverem fixados.

