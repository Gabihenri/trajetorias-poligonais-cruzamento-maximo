# Sistema conjunto de desigualdades em c — M=7

## Objetivo

Este arquivo organiza em um único sistema as 25 desigualdades das cinco cadeias e as dez condições de sinal dos determinantes externos. A variável \(c\) aparece linearmente em 15 dessas expressões: nove termos das cadeias e seis determinantes externos.

## Regra de conversão

Para cada desigualdade estrita
\[
A c+B>0,
\]
há três possibilidades:
- \(A>0\): \(c>-B/A\), limite inferior;
- \(A<0\): \(c<-B/A\), limite superior;
- \(A=0\): a condição reduz-se a \(B>0\), independente de \(c\).

Para os termos externos, a assinatura é especificada por dez sinais \(\sigma_{ijk}\in\{-1,+1\}\), impondo-se \(\sigma_{ijk}E_{ijk}>0\).

## Contagem estrutural

- 25 termos orientados nas cinco cadeias;
- 2 limites inferiores e 7 superiores provenientes das cadeias;
- 4 determinantes externos independentes de \(c\);
- 6 determinantes externos dependentes de \(c\);
- total de 15 limites possíveis em \(c\), após escolher a assinatura dos seis externos dependentes.

O script [intersecao_intervalos_c.py](../verificadores/intersecao_intervalos_c.py) reconstrói as expressões a partir dos pontos, verifica as contagens e confirma os sinais dos coeficientes de \(c\) nos seis determinantes externos.

## Critério de existência de c

Para os parâmetros \(p,q,r,s,v,h,a,b\) fixados e uma assinatura externa fixada, sejam \(\mathcal L\) os limites inferiores e \(\mathcal U\) os superiores. A existência de \(c\) que satisfaça todas as desigualdades dependentes de \(c\) equivale a
\[
\max \mathcal L < \min \mathcal U,
\]
desde que todas as condições independentes de \(c\) também sejam satisfeitas.

Este é um critério necessário e suficiente para o subproblema unidimensional em \(c\). Não é uma classificação das assinaturas, pois os oito parâmetros restantes ainda precisam satisfazer simultaneamente suas desigualdades. Também não substitui a verificação de interioridade dos cruzamentos nos segmentos finitos.

## Status de validação

As identidades foram verificadas simbolicamente nesta sessão por reconstrução direta. O novo script foi salvo no GitHub; sua execução independente ainda precisa ser registrada. Nenhuma enumeração de assinaturas foi executada ou certificada nesta etapa.
