# Análise de primeira ordem da configuração-limite — padrão {1,3,5}

**Data:** 10/12/2026  
**Classificação:** consequências necessárias demonstradas; nenhuma contradição obtida.

## 1. Hipóteses

Considere uma sequência admissível M6, normalizada por diâmetro, com
\[
a(P^{(n)})\to\sqrt3/2,
\qquad |S_1|,|S_3|,|S_5|\to0.
\]
As direções ímpares e pares convergem, após subsequência, a dois trios equiespaçados no círculo projetivo. Em particular, dentro de cada trio, as direções-limite são distintas e não paralelas.

## 2. Convergência de todos os cruzamentos ao mesmo ponto

Os cruzamentos X13, X15 e X35 convergem a um mesmo ponto C: X13 e X15 pertencem a S1, cuja extensão tende a zero; X13 e X35 pertencem a S3; e X15 e X35 pertencem a S5.

Os segmentos pares também se aproximam de C:
- S2 cruza S5, cujo diâmetro tende a zero em C;
- S4 cruza S1;
- S6 cruza S1.

Logo, cada um de S2,S4,S6 contém um ponto que converge a C.

Além disso, cada par de segmentos pares cruza propriamente: (S2,S4), (S2,S6) e (S4,S6). Escolha uma subsequência em que os extremos de todos os segmentos convergem. Como as direções-limite dos pares são distintas, a interseção das retas-suporte de cada par é contínua em relação aos extremos. Como cada uma das duas retas se aproxima de C, sua interseção também converge a C. Portanto os três cruzamentos pares-pares convergem a C.

Conclui-se que a distância de C a cada segmento tende a zero; para os segmentos pares, C pertence ao segmento-limite (possivelmente em sua extremidade). Para os ímpares, o segmento inteiro colapsa em C.

## 3. Restrições de primeira ordem sobre os parâmetros

Parametrize cada segmento por
\[
P_i(t)=A_i+t(B_i-A_i),\qquad 0\le t\le1.
\]
Para cada par não consecutivo, o parâmetro do cruzamento em cada segmento está estritamente em (0,1). Na subsequência convergente, os parâmetros dos cruzamentos de cada segmento par têm limites em [0,1], e todos os pontos-limite correspondentes são C.

Assim:
- se C é ponto interior do segmento-limite par, todos os parâmetros-limite de seus cruzamentos convergem ao mesmo valor interior;
- se C é extremidade, todos esses parâmetros convergem a 0 ou a 1, e os cruzamentos finitos precisam aproximar-se pelo lado interior correspondente.

Nos segmentos ímpares, os dois cruzamentos com os outros segmentos ímpares são distintos e interiores em cada trajetória finita, mas ambos convergem a C. A distância entre esses dois pontos é limitada pelo comprimento do segmento ímpar e, portanto, tende a zero.

## 4. Por que isso ainda não é contradição

A concorrência dos seis segmentos ocorre somente na configuração-limite. A admissibilidade exige pontos de cruzamento distintos em cada trajetória finita, mas não exige que os limites desses pontos permaneçam distintos.

Também não há contradição automática pelo fato de os dois cruzamentos ímpares colapsarem dentro de cada segmento curto: um segmento de comprimento positivo pode conter dois pontos distintos arbitrariamente próximos, ambos estritamente interiores.

Portanto, argumentos de compactação de ordem zero já foram esgotados para esse padrão. Uma obstrução adicional precisa comparar as taxas de aproximação e os sinais orientados dos determinantes que definem a posição relativa dos cruzamentos.

## 5. Próximo alvo técnico

Fixar coordenadas locais com C como origem e direções-limite dos ímpares em 0, π/3, 2π/3 (módulo π). Escrever as retas-suporte como pequenas perturbações dessas direções e expressar os seis pontos de interseção por determinantes. As condições de interioridade dos parâmetros devem então ser convertidas em desigualdades estritas de primeira ordem. O objetivo é testar a compatibilidade simultânea dessas desigualdades, não presumir que sejam incompatíveis.

## 6. Estado

Resultado necessário sob as hipóteses acima. Não prova inexistência de sequências quase ótimas, não determina A6 e não altera o limite A6≤√3/2.
