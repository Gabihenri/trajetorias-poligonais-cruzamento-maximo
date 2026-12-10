# Família de 67 testemunhas racionais com inclinações unitárias — M=7

Data: 2026-12-10  
Branch: `integracao/quarto-publicacoes`

## Resultado

Foi construída uma tabela de **67 assinaturas externas distintas** com testemunhas racionais, todas usando as mesmas inclinações duais
[
t=(0,1,2,3,4,5,6).
]
A tabela contém as 63 assinaturas do conjunto anterior e, além delas, as duas novas assinaturas
`-----+--++` e `-+++++++++`, juntamente com suas imagens pela simetria global:
`+++-------` e `+++++++++-`.

Portanto, a tabela não acrescenta novas órbitas em relação às 38 já cobertas; ela fornece uma família uniforme de realizações com inclinações fixadas e registra explicitamente os representantes simétricos. A comparação direta dos arquivos confirmou:
- 63 assinaturas em comum com `63_assinaturas_racionais.csv`;
- 4 assinaturas da tabela que não aparecem literalmente no CSV anterior;
- 67 assinaturas distintas no novo arquivo;
- 38 órbitas pela involução global;
- fechamento da tabela sob a involução.

## Verificação matemática

Cada linha especifica:
- uma assinatura de dez sinais, na ordem `(135,136,137,146,147,157,246,247,257,357)`;
- a orientação interna de cinco bits;
- sete coordenadas duais racionais (z_i).

O script `M7/verificadores/verificar_67_testemunhas_t_crescente.py` verifica com `fractions.Fraction`, sem aritmética de ponto flutuante:
1. as 40 desigualdades estritas de interioridade;
2. os 35 determinantes (E_{ijk}), todos não nulos;
3. os dez sinais externos, que devem reproduzir a assinatura da linha.

A verificação exata equivalente foi executada nesta sessão sobre as 67 linhas. O CSV foi relido após a gravação no GitHub e conferido quanto à quantidade, unicidade e fechamento por simetria. O script Python foi publicado para reprodução, mas não foi executado no GitHub Actions nesta etapa.

## Consequência e limite

As 67 linhas representam 38 órbitas, as mesmas 38 órbitas cobertas pelo conjunto anterior de 65 assinaturas (63 originais mais duas novas). Assim, **não se deve anunciar aumento da cobertura de órbitas**. O avanço é uma representação uniforme com inclinações unitárias fixas e testemunhas racionais explícitas para todos os padrões listados.

O resultado não classifica as 65 órbitas restantes do fecho de F138. Também não fornece certificados de inviabilidade para elas. A família de inclinações fixas é uma subclasse da busca geométrica geral; ausência de uma assinatura nesta tabela não implica impossibilidade para outras inclinações.
