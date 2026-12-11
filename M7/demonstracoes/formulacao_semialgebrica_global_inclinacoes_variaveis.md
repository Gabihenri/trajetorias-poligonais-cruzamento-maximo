# M=7 — formulação semialgébrica global com inclinações variáveis

## Objetivo e correção de escopo

A ordem das sete inclinações, isoladamente, não determina as condições de interioridade: os valores das diferenças t_i-t_j também aparecem nas abscissas de interseção. Portanto, não é válido substituir as inclinações por suas posições inteiras e tratar o LP resultante como filtro exaustivo da ordem.

Este documento substitui essa discretização por uma formulação exata que mantém as inclinações como variáveis reais. A formulação é uma redução semialgébrica; ainda não é uma decisão computacional das 2.520 células.

## 1. Normalização

Escreva as retas suporte na forma
\[
L_i: y=t_i x-z_i,\qquad i=1,\ldots,7.
\]
Como todos os pares de retas suporte se intersectam em pontos finitos, as inclinações são distintas. Uma transformação afim horizontal comum permite, após escolher a orientação, impor
\[
t_1=0,\qquad t_3=1,\qquad t_1<t_3.
\]
Subtraindo uma constante comum de todos os z_i, podemos ainda impor z_1=0. Restam seis variáveis z_2,...,z_7 e cinco inclinações livres t_2,t_4,t_5,t_6,t_7, sujeitos à ordem estrita correspondente.

Cada uma das 2.520 permutações pi com pi^{-1}(1)<pi^{-1}(3) define uma célula aberta de ordem:
\[
t_{\pi_1}<t_{\pi_2}<\cdots<t_{\pi_7},
\quad t_1=0,\quad t_3=1.
\]
A condição t_1<t_3 já está incorporada.

## 2. Abscissas e determinantes

A interseção de L_i e L_j tem abscissa
\[
x_{ij}=\frac{z_i-z_j}{t_i-t_j}.
\]
Defina
\[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
\]
Uma expansão direta dá
\[
x_{ij}-x_{ik}
=\frac{E_{ijk}}{(t_i-t_j)(t_i-t_k)}.
\]
O denominador nunca é zero. Dentro de uma célula de ordem pi, seu sinal é conhecido e constante.

## 3. As 40 desigualdades exatas de interioridade

Para cada segmento interno i=2,...,6, seus quatro cruzamentos com retas L_j, j not equal i-1,i,i+1, precisam ficar estritamente entre os vértices L_{i-1} intersect L_i e L_i intersect L_{i+1}.

Escolha uma das duas orientações:
- b_i=0: x_{i,i-1}<x_{i,i+1};
- b_i=1: x_{i,i+1}<x_{i,i-1}.

Para cada j não adjacente, as duas desigualdades são:

Se b_i=0:
\[
x_{ij}-x_{i,i-1}>0,\qquad x_{i,i+1}-x_{ij}>0.
\]
Se b_i=1:
\[
x_{ij}-x_{i,i+1}>0,\qquad x_{i,i-1}-x_{ij}>0.
\]

Substituindo a identidade de E e multiplicando cada desigualdade pelo quadrado positivo dos denominadores, obtém-se uma desigualdade polinomial estrita cujo sinal é determinado pela ordem pi. Equivalentemente, cada desigualdade é da forma
\[
\sigma(\pi,i,j,k) E_{ijk}>0,
\]
com sigma em {−1,+1} calculado a partir dos sinais de (t_i-t_j)(t_i-t_k). Há 5 segmentos internos × 4 retas não adjacentes × 2 extremos = 40 desigualdades.

Cada E_ijk é bilinear em (t,z). Portanto, para inclinações variáveis, o sistema é semialgébrico, não um LP linear global. Fixados os t_i, ele é linear em z; mas os coeficientes dependem continuamente dos t_i.

## 4. Não concorrência e admissibilidade

Para que os 15 pares de segmentos não consecutivos tenham pontos de cruzamento distintos, nenhuma tripla de retas suporte pode ser concorrente. Isso equivale a
\[
E_{ijk}\ne0\qquad(1\le i<j<k\le7),
\]
isto é, 35 condições de não nulidade. As 40 desigualdades estritas já excluem algumas dessas igualdades, mas não se deve presumir que excluam todas: as 35 devem ser verificadas explicitamente.

As inclinações distintas garantem que não há pares de suportes paralelos. Os segmentos internos são as partes de L_i entre as interseções com L_{i-1} e L_{i+1}. As condições acima colocam os quatro cruzamentos exigidos no interior de cada segmento interno. Os extremos livres de L_1 e L_7 podem ser escolhidos suficientemente além dos cruzamentos finitos necessários. Assim, depois de verificar as 35 não concorrências, a condição de interioridade dos segmentos internos fornece a realização dos 15 cruzamentos não consecutivos.

## 5. Formulação global por células

Para cada uma das 2.520 ordens pi e cada uma das 32 escolhas b=(b_2,...,b_6), considere:
1. as desigualdades lineares estritas que definem a célula de ordem dos t_i;
2. as 40 desigualdades bilineares orientadas de interioridade;
3. as 35 condições E_ijk != 0.

Para decidir a parte 3, pode-se particionar em assinaturas de sinais dos 35 determinantes, mas a partição completa não deve ser enumerada ingenuamente sem explorar implicações e simetrias. O problema de existência em cada célula é uma questão de viabilidade semialgébrica sobre os reais.

## 6. O que pode ser feito rigorosamente

- Usar eliminação de quantificadores sobre os reais (CAD ou método equivalente) em subproblemas reduzidos.
- Usar solver numérico apenas para encontrar candidatos; converter cada candidato em testemunha racional/algebraica e verificar exatamente.
- Para provar impossibilidade, obter certificados algébricos ou certificados de positividade apropriados; um status de solver numérico não é certificado.
- Explorar simetrias de reversão e transformações afins antes de enumerar as células, provando a ação e os estabilizadores.

## 7. Estado

**Concluído neste documento:** formulação exata das variáveis, normalizações, 2.520 células de ordem, 32 orientações por célula, 40 desigualdades bilineares de interioridade e 35 condições de não concorrência.

**Não concluído:** decisão da viabilidade global, redução efetiva por simetrias, classificação das células sobreviventes, prova global do valor de A_7 e atingibilidade.

A geração de matrizes com t_i iguais às posições inteiras de uma permutação é somente um experimento numa seção particular de cada célula. Ela não elimina nem representa todas as inclinações da célula e não pode ser usada como certificado de cobertura.
