# M=7 — interioridade como condição de sinais dos determinantes

## Lema fundamental

Considere as retas duais
\[
L_i:y=t_i x-z_i,
\qquad
x_{ij}=\frac{z_i-z_j}{t_i-t_j},
\]
com inclinações distintas. Para três índices distintos, pela definição
\[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i),
\]
temos a identidade exata
\[
\boxed{
x_{ij}-x_{ik}
=\frac{E_{ijk}}{(t_i-t_j)(t_i-t_k)}.
}
\]

### Prova

Colocando as diferenças sobre o mesmo denominador:
\[
\begin{aligned}
x_{ij}-x_{ik}
&=\frac{z_i-z_j}{t_i-t_j}
 -\frac{z_i-z_k}{t_i-t_k}\\
&=\frac{(z_i-z_j)(t_i-t_k)
 -(z_i-z_k)(t_i-t_j)}
 {(t_i-t_j)(t_i-t_k)}.
\end{aligned}
\]
O numerador é exatamente \(E_{ijk}\), após distribuir os sinais na definição. Portanto a identidade vale.

## Critério necessário e suficiente de interioridade

O cruzamento de \(L_i\) com \(L_j\), para \(j\notin\{i-1,i,i+1\}\), está estritamente entre os vértices \(L_i\cap L_{i-1}\) e \(L_i\cap L_{i+1}\) se, e somente se,
\[
(x_{ij}-x_{i,i-1})(x_{ij}-x_{i,i+1})<0.
\]
Aplicando a identidade anterior duas vezes:
\[
\boxed{
E_{i,i-1,j}E_{i,i+1,j}
(t_i-t_{i-1})(t_i-t_{i+1})<0.
}
\]
O fator \((t_i-t_j)^2\), omitido nessa forma, é estritamente positivo. Logo a desigualdade é equivalente à condição de interioridade, sem aproximações.

## Consequência para a normalização ordenada já estudada

Na classe
\[
0=t_1<t_2=p<t_3=1<t_4=q<t_5=r<t_6=s<t_7=v,
\]
para todo \(i=2,\ldots,6\), temos
\[
(t_i-t_{i-1})(t_i-t_{i+1})<0.
\]
Consequentemente, as 20 condições de interioridade equivalem a
\[
\boxed{E_{i,i-1,j}E_{i,i+1,j}>0}
\]
para os cinco índices internos e os quatro índices não adjacentes a cada um.

Isto é: para cada segmento interno, os determinantes que comparam o cruzamento com as duas extremidades devem ter sinais compatíveis. A conclusão não depende de coordenadas numéricas nem de arredondamento.

## Relação com as cinco cadeias orientadas

Os 25 termos das cinco cadeias documentadas são precisamente os 25 determinantes cujos triplos contêm pelo menos um par de índices consecutivos. Os outros dez determinantes são os triplos sem índices consecutivos.

Na ordem crescente \(t_1<\cdots<t_7\), os sinais alternados escolhidos nas cinco cadeias são os sinais necessários para satisfazer simultaneamente os 20 produtos acima. Assim, nesta classe de ordem, a positividade dos 25 termos orientados das cadeias codifica a interioridade dos cinco segmentos internos.

A afirmação é específica à ordem crescente por índice. Para outra permutação das inclinações, o fator
\((t_i-t_{i-1})(t_i-t_{i+1})\) pode mudar de sinal, e os sinais orientados exigidos devem ser recalculados. Não se pode transportar as cinco cadeias sem alteração para as outras classes de ordem.

## Consequência metodológica

A verificação de 1.260 desigualdades racionais nas 63 testemunhas continua sendo uma auditoria útil de exemplos. Mas, para a classe ordenada, a interioridade pode ser tratada simbolicamente pelos sinais dos 25 determinantes, sem repetir os 20 testes de posição para cada nova testemunha.

Isso não elimina a necessidade de estudar:
- as 2.520 ordens globais das inclinações;
- os dez determinantes externos, que impedem concorrências triplas;
- a viabilidade simultânea das desigualdades semialgébricas;
- a construção dos extremos livres dos dois segmentos externos.

## Verificação simbólica independente

A identidade foi conferida por expansão algébrica em SymPy no verificador associado. O teste também confirma a equivalência entre o produto das diferenças de abscissas e a expressão determinantal, sem impor uma ordem específica aos parâmetros. A especialização para a ordem crescente usa somente os sinais dos dois fatores de inclinação.

**Classificação:** lema algébrico provado diretamente; equivalência de interioridade provada sob inclinações distintas; simplificação para produto positivo provada sob \(t_1<\cdots<t_7\). Não é uma prova de exaustividade global de M=7.
