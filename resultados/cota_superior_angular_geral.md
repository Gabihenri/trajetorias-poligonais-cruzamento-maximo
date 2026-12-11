# Cota angular superior geral para M segmentos

## Teorema

Para todo inteiro (M\geq3), seja (n=\lceil M/2\rceil). Para a classe de trajetórias admissíveis definida no projeto,
\[
\boxed{A_M\leq\sin\left(\frac{\pi}{n}\right)
=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right).}
\]

## Demonstração

Considere os (n) segmentos de índices ímpares
\[
S_1,S_3,S_5,\ldots,S_{2n-1},
\]
com a interpretação de que o último índice é (M) quando (M) é ímpar. Quaisquer dois desses segmentos têm índices cuja diferença é pelo menos dois. Logo, cada par é não consecutivo e sua separação angular participa do mínimo que define (a(P)).

As direções não orientadas desses segmentos são pontos do círculo projetivo (\mathbb R/\pi\mathbb Z), de comprimento angular total (\pi). Ordenando os (n) pontos ciclicamente, os (n) gaps consecutivos somam (\pi). Portanto, algum gap tem comprimento (\delta\leq\pi/n).

A distância angular projetiva mínima entre algum par dessas direções é no máximo (\delta). Como distância projetiva pertence a ([0,\pi/2]), e (n\geq2), temos (\pi/n\leq\pi/2); pela monotonicidade de seno nesse intervalo, o seno absoluto desse par é no máximo (\sin(\pi/n)). Esse par é um dos pares considerados em (a(P)), de modo que
\[
a(P)\leq\sin(\pi/n).
\]
A desigualdade vale para toda trajetória admissível. Tomando o supremo,
\[
A_M\leq\sin(\pi/n).
\]
\(\square\)

## O que o teorema não afirma

A cota é necessária, não suficiente. Ela não demonstra que existe trajetória admissível que a atinja ou que se aproxime dela para todo (M). Em particular, não prova a conjectura
\[
A_M=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right).
\]
Para fechar essa igualdade, ainda é preciso construir trajetórias admissíveis com funcional arbitrariamente próximo da cota (ou igual a ela) em cada caso.

## Relação com casos já estudados

A cota reproduz os limites superiores usados nos casos particulares:
- (M=8): (A_8\leq\sin(\pi/4)=\sqrt2/2).
- (M=9,10): (A_M\leq\sin(\pi/5)).
- (M=11,12): (A_M\leq\sin(\pi/6)=1/2).

Os resultados de atingibilidade ou não atingibilidade nesses casos dependem das construções e obstruções específicas, não apenas deste teorema.

## Próxima questão matemática

Determinar para quais (M) a cota é afiada. A estratégia natural é separar:
1. construção geométrica que realize ou aproxime as direções igualmente espaçadas;
2. verificação de todos os cruzamentos próprios, interioridade, distinção dos pontos e ausência de concorrência tripla;
3. análise de igualdade para decidir se o supremo é máximo.
