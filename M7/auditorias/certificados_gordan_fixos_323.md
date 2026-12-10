# Certificados racionais de Gordan — M=7, inclinações fixas

Data: 2026-12-10  
Branch: `integracao/quarto-publicacoes`

## Resultado consolidado

Para `t=(0,1,2,3,4,5,6)`, foram considerados os 196 padrões do fecho simétrico de F138 e as duas orientações internas, totalizando 392 sistemas.

Nova extração:
- 69 sistemas numericamente viáveis pelo HiGHS;
- 323 sistemas classificados numericamente como inviáveis;
- 323 certificados racionais exatos obtidos e verificados com `Fraction`.

A contagem anterior de 116 era o resultado de uma extração exploratória de vetores duais. A nova execução, com a mesma estratégia de racionalização, encontrou certificados para todos os 323 sistemas classificados como inviáveis. O número de certificados recuperados pode depender da solução dual devolvida pelo solver; por isso, a validação decisiva é sempre a verificação exata de cada vetor, não a saída numérica isolada.

## Certificado

Cada sistema tem a forma `A z > 0`, com 50 desigualdades e 7 variáveis. Para cada certificado racional:
- `lambda >= 0`;
- `sum(lambda) = 1`;
- `A^T lambda = 0`.

Pelo teorema de alternativas de Gordan, isso prova que o sistema estrito não tem solução. Os vetores são esparsos: cada certificado usa de 3 a 6 das 50 linhas.

## Reprodução e persistência

O script `M7/verificadores/extrair_e_verificar_certificados_gordan_fixos.py` reenumera os 392 sistemas, extrai os duais, racionaliza, verifica exatamente e grava `M7/certificados_gordan_fixos_323.json`. O JSON contém os vetores esparsos como índices de linha e frações inteiras.

A execução local desta sessão confirmou 323 certificados exatos. O script foi publicado para reprodução, mas ainda não foi executado em GitHub Actions.

## Limites lógicos

Cada certificado exclui apenas o sistema correspondente à assinatura, orientação interna e inclinações fixas `t_i=i-1`. Não prova inviabilidade para outras inclinações crescentes.

Os 69 sistemas restantes foram classificados como viáveis numericamente nesta execução; isso não constitui, por si só, prova geométrica de realizabilidade. Nenhum merge para `main` foi realizado.
