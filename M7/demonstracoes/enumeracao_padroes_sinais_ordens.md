# Enumeração combinatória dos fatores de sinal — M=7

## Resultado exato

Enumerando as permutações dos índices 1,...,7 e mantendo t_1<t_3, obtêm-se exatamente 7!/2 = 2.520 ordens normalizadas.

Para as cinco retas internas, os fatores cujo sinal depende apenas da ordem são
(t_i-t_{i-1})(t_i-t_{i+1}), i=2,...,6. Embora existam 2.520 ordens, esses cinco fatores produzem somente **32 vetores de sinais**.

Incluindo os fatores de denominador das cinco condições na primeira reta extrema e das cinco condições na última reta extrema, o padrão combinado (interno, extremo esquerdo, extremo direito), com comprimentos 5, 5 e 5, produz **768 padrões combinados distintos**, com multiplicidades cuja soma é 2.520.

## Interpretação

A redução de 2.520 ordens para 32 vetores é válida apenas para os cinco fatores internos. Ela não é suficiente para agrupar todas as condições de interioridade, pois as retas extremas acrescentam dez fatores de sinal. Para o sistema completo de fatores de denominador, o agrupamento obtido nesta etapa tem 768 padrões.

Mesmo os 768 padrões não são classes de viabilidade: eles não incluem os sinais dos determinantes D_ijk, nem resolvem as desigualdades simultâneas nas alturas z_i. São classes combinatórias de coeficientes de sinal, úteis para organizar a etapa semialgébrica seguinte.

## Reprodutibilidade

O script M7/verificadores/enumerar_padroes_sinais_ordens.py enumera todas as permutações, aplica t_1<t_3, verifica as contagens e gera M7/dados/padroes_sinais_ordens_M7.csv.

A rotina usa apenas a biblioteca padrão do Python. As asserções confirmam 2.520 ordens, 32 vetores internos distintos, 768 padrões completos distintos e soma das multiplicidades igual a 2.520.

## Limite lógico

Nenhuma ordem foi declarada geometricamente impossível ou realizável por esse cálculo. O resultado é uma compressão combinatória exata dos fatores de sinal dependentes da ordem, não uma classificação de admissibilidade nem uma prova sobre A_7.
