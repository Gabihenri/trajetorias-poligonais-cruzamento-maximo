# Reprodução independente da classificação de Gordan — 392 sistemas

Data: 10/12/2026  
Inclinações: `t=(0,1,2,3,4,5,6)`

## Procedimento

Foi reconstruída em ambiente Python a formulação documentada em `M7/verificadores/extrair_e_verificar_certificados_gordan_fixos.py`, usando NumPy, SciPy/HiGHS e `fractions.Fraction`. A execução percorreu os 196 padrões do fecho simétrico de F138 e as duas orientações internas, totalizando 392 sistemas.

Para cada sistema `A z > 0`, a viabilidade primal foi normalizada como `A z >= 1`. Nos casos sem solução primal, foi resolvido o problema dual normalizado:
`A^T lambda = 0`, `sum(lambda)=1`, `lambda >= 0`.

Os vetores duais numéricos foram racionalizados com denominador limitado a (10^6), normalizados e aceitos somente depois da verificação exata com frações: não negatividade, soma unitária e as sete identidades de `A^T lambda=0`.

## Resultado reproduzido

- Padrões: **196**.
- Sistemas: **392**.
- Viáveis numericamente: **69**.
- Inviáveis numericamente: **323**.
- Certificados racionais exatos recuperados e verificados: **323**.
- Falhas na extração ou verificação exata: **0**.

A reprodução confirmou as contagens e a existência de certificado exato para cada um dos 323 sistemas classificados como inviáveis. Foi uma reimplementação independente da lógica do verificador, executada neste ambiente; não foi uma execução do GitHub Actions e não publicou o arquivo JSON de certificados.

## Interpretação

Pelo teorema de alternativas de Gordan, cada certificado exato exclui o sistema estrito correspondente. O alcance permanece limitado às inclinações fixas `t=(0,1,2,3,4,5,6)), aos 196 padrões enumerados e às duas orientações consideradas. Os 69 sistemas primais viáveis ainda são testemunhas numéricas nesta execução, não substituem a conferência geométrica racional das testemunhas já publicada. Nenhuma conclusão é estendida a inclinações variáveis.
