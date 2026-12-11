# Ramo S2 — testemunha exata para os cruzamentos S2 x S4,...,S8

## Objetivo

Verificar os dois testes de separação necessários para que S2 cruze propriamente cada um de S4,...,S8:
1. P1 e P2 em lados opostos da reta-suporte Sj;
2. Pj-1 e Pj em lados opostos da reta-suporte S2.

Foi encontrada uma família racional explícita que satisfaz ambos os testes para os cinco segmentos.

## Família

Para epsilon>0, defina:
\[
\begin{aligned}
P_1&=(0,0),&P_2&=(\varepsilon,0),\\
P_3&=(1,1),&
P_4&=\varepsilon(3/10,-2/10),\\
P_5&=(0,1),&
P_6&=\varepsilon(6/10,-2/10),\\
P_7&=(-1,1)+\varepsilon(1/4,0),\\
P_8&=(1,-1)+\varepsilon(1/4,0).
\end{aligned}
\]
Esta escolha tem o esqueleto-limite do ramo S2: S2 colapsa em Q, S3/S4 tendem ao suporte de inclinação +1, S5/S6 ao vertical e S7/S8 ao suporte de inclinação -1.

## Dois produtos determinantes

Defina
\[
A_j=\det(P_j-P_{j-1},P_1-P_{j-1})
\det(P_j-P_{j-1},P_2-P_{j-1}),
\]
e
\[
B_j=\det(P_2-P_1,P_{j-1}-P_1)
\det(P_2-P_1,P_j-P_1).
\]
Então Sj e S2 se cruzam propriamente se, e somente se, \(A_j<0\) e \(B_j<0\), desde que os segmentos sejam não degenerados.

O cálculo exato dá:

| j | A_j | B_j |
|---|---|---|
| 4 | \(-\varepsilon^2(2\varepsilon+5)/20\) | \(-\varepsilon^3/5\) |
| 5 | \(-3\varepsilon^2(2\varepsilon+7)/100\) | \(-\varepsilon^3/5\) |
| 6 | \(-3\varepsilon^2(\varepsilon+2)/25\) | \(-\varepsilon^3/5\) |
| 7 | \(-3\varepsilon^2(\varepsilon+4)(\varepsilon+8)/400\) | \(-\varepsilon^3/5\) |
| 8 | \(-3\varepsilon^2/4\) | \(-\varepsilon^2\) |

Todos são estritamente negativos para todo epsilon>0. Portanto, para essa família, S2 cruza propriamente S4,S5,S6,S7,S8.

## Escopo e limitações

Este é um certificado exato para as cinco incidências de S2 com S4,...,S8. Não é uma trajetória admissível completa:
- não verifica os cruzamentos obrigatórios de S1 com S3,...,S8;
- não verifica os cruzamentos restantes de S3,...,S8;
- não verifica que os 21 pontos de cruzamento sejam distintos;
- não verifica a ausência de concorrências triplas;
- não verifica todas as restrições de não sobreposição.

A construção mostra que o par de testes recíprocos de cruzamento de S2 com os cinco segmentos não é, isoladamente, uma obstrução. Note também que o segundo produto começa em ordem epsilon^3 para j=4,...,7; por isso a primeira ordem linear, sozinha, não captura essa condição.

## Classificação

- Família algébrica explícita: **construída**.
- Cinco cruzamentos próprios S2 x Sj: **provados exatamente**.
- Trajetória completa admissível de oito segmentos: **não demonstrada**.
