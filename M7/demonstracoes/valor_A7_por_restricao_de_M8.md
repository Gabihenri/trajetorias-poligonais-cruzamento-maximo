# M=7 — determinação do supremo por restrição da família M=8

## Teorema

\[\boxed{A_7=\frac{\sqrt2}{2}.}\]
Esta demonstração determina o supremo. Ela **não** decide se o supremo é atingido.

## 1. Cota superior

Considere os quatro segmentos ímpares S_1,S_3,S_5,S_7. Todo par deles é não consecutivo e, portanto, suas direções distintas módulo pi entram na definição do funcional. Seja alpha=a(P) e seja delta em [0,pi/2] a distância angular projetiva mínima entre quaisquer duas dessas quatro direções. Então delta >= arcsin(alpha).

Ordenando as quatro direções no círculo projetivo de comprimento pi, os quatro intervalos cíclicos entre direções consecutivas somam pi. O menor deles é no máximo pi/4. Logo arcsin(alpha) <= delta <= pi/4, e a(P) <= sin(pi/4)=sqrt(2)/2. Tomando o supremo, A_7 <= sqrt(2)/2.

## 2. Cota inferior herdada da família M=8

Use a família admissível de oito segmentos certificada em M8/construcao_limite_A8_raiz2_sobre_2_nao_atingido.md e pelo verificador M8/verificadores/verificar_familia_limite_A8.py.

Para cada epsilon suficientemente pequeno e positivo, considere a trajetória truncada P_0(epsilon),...,P_7(epsilon), que contém os sete primeiros segmentos da trajetória M=8.

A admissibilidade é hereditária por remoção de um segmento: todos os pares não consecutivos restantes já eram pares não consecutivos na trajetória de oito segmentos; cruzamentos próprios, distinção dos pontos, não concorrência tripla, não degenerescência e ausência de sobreposição colinear permanecem válidos.

O conjunto de pares usado no mínimo de a(P7) é subconjunto do conjunto de pares usado em a(P8). Portanto a(P7(epsilon)) >= a(P8(epsilon)). Como a(P8(epsilon)) tende a sqrt(2)/2, segue que A_7 >= sqrt(2)/2. Formalmente, para todo eta>0, há epsilon admissível com a(P7(epsilon))>sqrt(2)/2-eta.

## 3. Conclusão

As cotas superior e inferior coincidem: A_7=sqrt(2)/2.

## 4. Atingibilidade — questão separada

A construção por truncamento fornece uma sequência de trajetórias de sete segmentos cujo funcional tende ao supremo. Ela não fornece, por si só, uma trajetória com valor exatamente sqrt(2)/2.

Para haver igualdade em uma trajetória, os quatro segmentos ímpares precisam ter direções igualmente espaçadas no círculo projetivo, com intervalos de pi/4. Ainda é necessário verificar se essa rigidez direcional pode coexistir com todas as condições de cruzamento, distinção de cruzamentos e não concorrência tripla.

**Status:** valor do supremo provado; atingibilidade não decidida nesta demonstração.

## 5. Dependências e reprodutibilidade

A parte M=7 é consequência matemática da prova de cota superior e da família M=8 certificada. O verificador M=8 testa a família de oito segmentos; a truncagem não exige novo cálculo numérico, pois é uma propriedade hereditária das condições de admissibilidade. Recomenda-se acrescentar ao CI um teste explícito da truncagem como verificação de consistência do repositório.
