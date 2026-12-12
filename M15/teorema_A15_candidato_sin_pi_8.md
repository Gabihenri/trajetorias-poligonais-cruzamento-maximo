# Teorema M15 — valor exato

## Enunciado

Para trajetórias poligonais admissíveis com 15 segmentos, no sentido das definições gerais da pesquisa,
[
\boxed{A_{15}=\sin(\pi/8),\qquad\text{o máximo é atingido}.}
]

## Cota superior

A cota geral para (M=15), com (n=\lceil15/2\rceil=8), é
[
A_{15}\leq\sin(\pi/8).
]
Ela decorre da aplicação do princípio de espaçamento angular no círculo projetivo às oito direções dos segmentos de índice ímpar.

## Construção

Considere 15 retas-suporte
[
L_i:-\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=(i-1)\pi/16.
]
Os offsets racionais, na ordem (i=1,\ldots,15), são
[
\begin{aligned}
c_1&=0,\\
c_2&=31447069/100000000,\\
c_3&=1850711/50000000,\\
c_4&=33996653/100000000,\\
c_5&=5001189/100000000,\\
c_6&=33996653/100000000,\\
c_7&=311237/10000000,\\
c_8&=31447069/100000000,\\
c_9&=0,\\
c_{10}&=87161/312500,\\
c_{11}&=-3862091/100000000,\\
c_{12}&=4774261/20000000,\\
c_{13}&=-1577187/20000000,\\
c_{14}&=9421499/50000000,\\
c_{15}&=-1338041/10000000.
\end{aligned}
\]

Defina (P_i=L_i\cap L_{i+1}) para (i=1,\ldots,14). Escolha (P_0\in L_1) e (P_{15}\in L_{15}) suficientemente afastados, nas semirretas que contêm todos os cruzamentos com suportes não consecutivos.

O padrão de ordenação das 13 retas internas é ((0,1,0,1,0,1,0,1,0,1,0,1,0)), com lado extremo esquerdo 1 e direito 0.

## Certificação exata da admissibilidade

O programa `M15/verificadores/verificar_M15_completo.py`, executável apenas com a biblioteca padrão do Python, verifica por intervalos racionais:

1. **338/338 desigualdades estritas** de ordenação. Cada limite inferior racional é maior que (67/100). Essas condições colocam cada cruzamento não consecutivo no interior do segmento correspondente; nos dois suportes extremos, garantem que todos os cruzamentos ficam em uma semirreta que pode ser incluída escolhendo os extremos suficientemente distantes.
2. **455/455 determinantes de triplas não nulos**, com intervalos racionais que excluem zero. Logo, não há concorrência tripla. As direções são distintas módulo (\pi), então os suportes não são paralelos nem coincidentes. Consequentemente, todos os cruzamentos são distintos e nenhum ocorre em vértice da trajetória.

A contagem das desigualdades é (13\cdot24+13+13=338), e a dos determinantes é (\binom{15}{3}=455). O verificador usa a fórmula de Machin para limitar (\pi), séries alternadas de Taylor para seno e cosseno e operações com `fractions.Fraction`; não decide sinais por arredondamento decimal.

Com isso, todos os pares de segmentos não consecutivos cruzam propriamente, em pontos distintos, sem concorrência de três ou mais segmentos e sem sobreposição colinear. A trajetória construída é admissível.

## Atingimento da cota

As direções são igualmente espaçadas por (\pi/16). Para pares não consecutivos, a separação angular projetiva mínima é (2(\pi/16)=\pi/8). Portanto,
[
a(P)=\sin(\pi/8).
]
Junto da cota superior, conclui-se
[
\boxed{A_{15}=\sin(\pi/8),\quad\text{máximo atingido}.}
]

## Limites do resultado

O teorema estabelece o valor e o atingimento para (M=15). Não afirma unicidade da construção nem classifica todas as trajetórias extremizantes. A auditoria bibliográfica sobre a novidade do problema e do resultado deve ser tratada separadamente.
