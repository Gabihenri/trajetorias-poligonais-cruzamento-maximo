# M=7 — primeiros certificados duais para orientações de interioridade

Data: 2026-12-10

## Base teórica

Para uma ordem fixa das inclinações e uma escolha de orientação dos cinco segmentos internos, a interioridade é um sistema homogêneo estrito
\[
Az>0,
\]
com 40 linhas e 7 variáveis. Pelo teorema de alternativas de Gordan, exatamente uma das alternativas é verdadeira:

1. existe \(z\) com \(Az>0\); ou
2. existe \(\lambda\geq0\), \(\lambda\ne0\), com \(A^T\lambda=0\).

A segunda alternativa é um certificado de impossibilidade: multiplicando as 40 desigualdades pelos pesos não negativos e somando, obteríamos \(0>0\).

Podemos normalizar \(\sum_i\lambda_i=1\). Assim, a busca de certificado é um problema de viabilidade linear em \(\lambda\).

## Experimento exploratório nas 14 ordens com testemunha

Foram examinadas as 32 orientações em cada uma das 14 ordens que já possuem testemunha racional. Com HiGHS, o sistema dual normalizado encontrou solução em 30 das 32 orientações para cada uma das 14 ordens (420 pares ordem/orientação no total).

Pela alternativa de Gordan, as outras duas orientações de cada ordem são as candidatas à viabilidade primal estrita. Este resultado é uma saída numérica do solucionador, não um certificado exato para os 420 casos.

## Um certificado racional exato

Para a ordem crescente \((1,2,3,4,5,6,7)\) e orientação \((0,0,0,0,0)\), as linhas de \(A\) seguem a ordem usada no verificador: para \(i=2,\ldots,6\), para cada \(j\notin\{i-1,i,i+1\}\), primeiro \(x_{ij}-x_{i\ell}\), depois \(x_{iu}-x_{ij}\).

Um certificado dual tem suporte nas linhas indexadas a partir de zero
\[
(7,8,15,17,25,39)
\]
com pesos correspondentes
\[
\left(\frac{20}{87},\frac{16}{87},\frac{16}{87},
\frac{5}{29},\frac{4}{29},\frac{8}{87}\right).
\]
Todos os pesos são positivos e sua soma é 1. A multiplicação foi conferida com aritmética racional exata:
\[
A^T\lambda=0.
\]
Logo, essa orientação específica é rigorosamente impossível.

## Limites e próximos passos

- Há um certificado racional exato demonstrado neste documento, para uma orientação de uma das 14 ordens.
- A busca numérica encontrou candidatos duais para 419 outros pares entre as 14 ordens, mas eles ainda precisam ser racionalizados e verificados exatamente.
- Nada aqui certifica as 2.506 ordens restantes.
- A cobertura global exige tratar as 2.520 ordens e as 32 orientações de cada uma, ou reduzir rigorosamente o trabalho por simetrias demonstradas.
- A tentativa de varrer todos os 80.640 pares com chamadas individuais a HiGHS foi interrompida por limite de execução; não há resultado global dessa varredura.

Portanto, o resultado atual é um primeiro certificado exato e uma rota computacional promissora, não uma classificação exaustiva.
