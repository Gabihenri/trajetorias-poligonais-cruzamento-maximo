# M=8 — obstrução de câmara regular de primeira ordem neste esqueleto

**Classificação:** lema algébrico rigoroso para o ramo linearizado especificado. Não exclui sequências quase ótimas que caiam em fronteiras de primeira ordem ou tenham outros esqueletos-limite.

## 1. Variáveis reduzidas

Na parametrização da expansão completa, definimos
\[A=a+q,\quad R=r-a,\quad Z=2a+q-r=A-R,\quad U=A-c,\quad W=c-R.\]
A identidade fundamental é \(\boxed{U+W=Z}\).

## 2. Condições necessárias de cruzamento

Para cruzamento próprio, os extremos de cada segmento devem estar em lados opostos da reta-suporte do outro: \(\Delta_1\Delta_2<0\) e \(\Delta_3\Delta_4<0\).

Dos pares (1,5) e (1,6), cujos determinantes começam em ordem zero, a primeira ordem exige
\[Ac<0,\tag{15}\qquad cR<0.\tag{16}\]
Logo A e R têm o mesmo sinal, e c tem sinal oposto.

Dos pares (4,6) e (5,8), a primeira ordem exige
\[UZ<0,\tag{46}\qquad ZW<0.\tag{58}\]
Se Z não é zero, U e W têm ambos sinal oposto ao de Z. Portanto U+W também teria sinal oposto ao de Z. Entretanto,
\[U+W=(A-c)+(c-R)=A-R=Z,\]
contradição.

Assim, **não existe câmara regular de primeira ordem** que satisfaça simultaneamente as condições necessárias dos quatro pares (1,5), (1,6), (4,6) e (5,8).

## 3. Alcance exato

O resultado exclui perturbações lineares genéricas nas quais todos os quatro produtos sejam decididos estritamente na primeira ordem. Não exclui o ramo-limite inteiro: uma sequência admissível pode estar numa fronteira onde algum coeficiente crítico se anule e a decisão dependa da segunda ordem ou de escala não linear.

Os casos críticos incluem Z=0, U=0 ou W=0, bem como interseções dessas condições. As condições (15) e (16), quando estritas, continuam impondo que A e R tenham o mesmo sinal e c o sinal oposto.

## 4. Limites e próxima tarefa

Este lema vale somente para o esqueleto e a parametrização da expansão completa dos 84 determinantes. Não exclui outros esqueletos-limite, padrões de colapso ou escalas de aproximação. Não prova A_8<sqrt(2)/2.

A próxima etapa é classificar Z=0, U=0, W=0 e suas interseções, expandindo os determinantes críticos até a primeira ordem não nula.
