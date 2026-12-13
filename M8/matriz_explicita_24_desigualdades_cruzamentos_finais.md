# M8 — matriz explícita das 24 desigualdades dos cruzamentos finais

## 1. Convenção

Fixem-se (r_4,\ldots,r_8>0), com denominadores não nulos. Escreva
[
\Delta_{jk}=r_j-r_k,\qquad C_{jk}=r_jq_j-r_kq_k,
\qquad H_{jk}=C_{jk}/\Delta_{jk}.
]
Para um limite (T), defina a forma afim
[
\Phi_{jk,T}(q)=C_{jk}-T\Delta_{jk}.
]
Como (r) e (T) estão fixados, essa é uma forma afim em (q_4,\ldots,q_8). Se (T=H_m) com (m\in\{4,5,6,7,8\}), então (H_m) é linear em (q), logo (Phi) continua linear homogênea. Para (T=H_3), considerado fixo nesta redução, (Phi) é afim.

## 2. Conversão dos sinais

Se (Delta_{jk}>0):
[
H_{jk}>T\iff\Phi_{jk,T}>0,
\qquad
H_{jk}<T\iff\Phi_{jk,T}<0.
]
Se (Delta_{jk}<0), os sentidos se invertem:
[
H_{jk}>T\iff\Phi_{jk,T}<0,
\qquad
H_{jk}<T\iff\Phi_{jk,T}>0.
]
Portanto, depois de fixar o sinal de cada (Delta_{jk}), cada teste geométrico vira uma desigualdade linear estrita.

## 3. Lista exata das 24 comparações

Para (H_{jk}\in I_j\cap I_k), as quatro comparações de cada par são:

| Par | Limites inferiores | Limites superiores |
|---|---|---|
| (4,6) | (H_{jk}>H_3, H_{jk}>H_5) | (H_{jk}<H_4, H_{jk}<H_6) |
| (4,7) | (H_{jk}>H_3, H_{jk}>H_7) | (H_{jk}<H_4, H_{jk}<H_6) |
| (4,8) | (H_{jk}>H_3, H_{jk}>H_7) | (H_{jk}<H_4, H_{jk}<H_8) |
| (5,7) | (H_{jk}>H_5, H_{jk}>H_7) | (H_{jk}<H_4, H_{jk}<H_6) |
| (5,8) | (H_{jk}>H_5, H_{jk}>H_7) | (H_{jk}<H_4, H_{jk}<H_8) |
| (6,8) | (H_{jk}>H_5, H_{jk}>H_7) | (H_{jk}<H_6, H_{jk}<H_8) |

Em cada célula, substitui-se (H_{jk}>T) ou (H_{jk}<T) pela desigualdade correspondente em (Phi), usando o sinal conhecido de (Delta_{jk}). Isso gera exatamente 24 linhas.

## 4. Construção das alturas dos vértices

Para (m=4,5,6,7), defina
[
\Gamma_m=r_m-r_{m+1},\qquad
H_m=\frac{r_mq_m-r_{m+1}q_{m+1}}{\Gamma_m}.
]
Os sinais dos quatro (Gamma_m) também devem ser fixados em cada célula. Ao inserir (H_m) em (Phi), multiplique por (Gamma_m) e inverta a desigualdade se (Gamma_m<0). Não se deve tratar (H_m) como variável independente: isso introduziria graus de liberdade espúrios.

## 5. Contabilidade dos ramos

Há dez diferenças relevantes de direção:
- quatro adjacentes: (Gamma_4,Gamma_5,Gamma_6,Gamma_7);
- seis pares não consecutivos: (Delta_{46},Delta_{47},Delta_{48},Delta_{57},Delta_{58},Delta_{68}).

Uma célula de sinais fixa os sinais dessas dez diferenças, sujeito às relações de ordem entre os (r_j) e à positividade. Algumas combinações são impossíveis por transitividade e devem ser descartadas antes da geração do LP. Casos com diferença zero não pertencem a essas células e precisam de análise paralela separada.

## 6. O que entra no LP

Depois de expandir as formas e escolher os sinais:
- as 24 comparações acima;
- (q_j>0);
- as inclusões (q_j\in I_j);
- os ramos escolhidos para (q_j\ne q_k) e (r_jq_j\ne r_kq_k);

formam um sistema (Aq+b>0). Para cada ramo de distinção, resolver a folga comum (0\le\varepsilon\le1), (Aq+b\ge\varepsilon\mathbf1). Se o ótimo for positivo, o ramo linear é viável. Se não, procurar certificado racional de Gordan.

## 7. Escopo

Esta matriz cobre os seis cruzamentos finais, para direções fixas e (H_3) fixo. Não incorpora os cruzamentos de (S_3), a dependência de (H_3) dos parâmetros anteriores, nem todas as condições de admissibilidade da trajetória. Uma cobertura completa das células ainda é necessária para qualquer conclusão global sobre (M=8).
