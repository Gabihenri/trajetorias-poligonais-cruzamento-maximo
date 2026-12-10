# Certificados racionais de Gordan — M=7, inclinações fixas

Data: 2026-12-10  
Branch: integracao/quarto-publicacoes

## Resultado da extração

Na subfamília t=(0,1,2,3,4,5,6), a enumeração considera os 196 padrões do fecho simétrico de F138 e as duas orientações internas. Dos 392 sistemas:
- 69 são numericamente viáveis;
- 323 foram classificados pelo HiGHS como inviáveis;
- em 116 desses casos, o vetor dual retornado pelo solver foi racionalizado e validado exatamente;
- 207 casos continuam sem certificado racional obtido.

Para cada certificado aceito, as 50 desigualdades são escritas como A z > 0. O certificado satisfaz exatamente:
A^T lambda = 0, lambda >= 0, sum(lambda)=1.
Pelo teorema de alternativas de Gordan, isso exclui a existência de z com A z > 0.

## Escopo lógico

Os certificados provam inviabilidade somente para o par formado pela assinatura, orientação interna e inclinações fixas t_i=i-1. Não provam inviabilidade para outras inclinações crescentes. Os 207 casos restantes não são classificados como impossíveis: neles, a rotina não obteve certificado racional exato.

## Reprodução

O script M7/verificadores/extrair_certificados_gordan_fixos.py enumera os 392 sistemas, extrai os vetores duais do HiGHS, racionaliza com denominador limitado e aceita apenas os que passam na verificação exata com Fraction. Ele imprime cada certificado em forma esparsa e um resumo final. A execução que originou os números deste relatório foi feita nesta sessão; o script foi publicado, mas ainda não foi executado em GitHub Actions.
