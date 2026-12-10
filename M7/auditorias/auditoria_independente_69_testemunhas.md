# Auditoria independente das 69 testemunhas — 10/12/2026

## Escopo

Foi feita uma segunda validação aritmética independente do conteúdo publicado em `M7/69_testemunhas_pares_t_crescente.csv`. A validação leu os 69 registros do CSV no branch `integracao/quarto-publicacoes` e reconstruiu os cálculos com aritmética racional exata (inteiros e frações), sem usar os campos de margem declarados no próprio CSV como evidência.

## Verificações executadas

Para cada um dos 69 pares assinatura–orientação:

1. Foram reconstruídas as 40 desigualdades estritas de interioridade a partir de `t=(0,1,2,3,4,5,6)` e dos cinco bits internos.
2. Foi verificado exatamente que as 40 expressões são positivas.
3. Foram calculados os 35 determinantes `E_ijk`, para todos os trios de índices.
4. Foi verificado que nenhum dos 35 determinantes é zero.
5. Foram recalculados os dez sinais externos e comparados com a assinatura declarada.
6. Foi verificada a unicidade dos 69 pares (assinatura, bits).

## Resultado

- Registros lidos: **69**.
- Pares distintos: **69**.
- Pares com as 40 desigualdades estritas positivas: **69/69**.
- Pares com os 35 determinantes não nulos: **69/69**.
- Pares com os dez sinais externos conferidos: **69/69**.
- Menor margem entre as 40 desigualdades: **1**.
- Menor valor absoluto entre os 35 determinantes: **1**.

A validação foi executada por uma implementação independente em JavaScript com `BigInt` e frações reduzidas, diretamente sobre o conteúdo recuperado do GitHub. Portanto, este resultado confirma o CSV publicado, mas **não equivale à execução do script Python** `M7/verificadores/expandir_69_testemunhas_pares.py`. A execução desse script permanece uma verificação de reprodutibilidade separada.

## Alcance lógico

As 69 linhas certificam 69 pares assinatura–orientação para as inclinações fixas indicadas. Elas não provam que outras assinaturas sejam impossíveis, nem estendem a classificação para inclinações variáveis. A classificação de inviabilidade por Gordan continua restrita a `t=(0,1,2,3,4,5,6)` e aos sistemas efetivamente cobertos pelos certificados racionais correspondentes.
