# 69 testemunhas racionais para os pares assinatura–orientação

Data: 2026-12-10  
Branch: `integracao/quarto-publicacoes`

## Resultado

A triagem LP conjunta anterior encontrou 69 pares numericamente viáveis entre os 392 sistemas, correspondentes a 67 assinaturas externas distintas. Duas assinaturas extremas, `++++++++++` e `----------`, aparecem nas duas orientações internas.

A tabela anterior de 67 testemunhas continha uma testemunha por assinatura, não uma linha por par assinatura–orientação. Esta atualização completa a tabela para os 69 pares: preserva as 67 linhas originais e acrescenta duas testemunhas por simetria vertical `z -> -z`. Essa transformação inverte os dez sinais externos e complementa os cinco bits de orientação interna.

## Verificação exata

O script `M7/verificadores/expandir_69_testemunhas_pares.py`:
1. lê as 67 testemunhas racionais existentes;
2. constrói as duas testemunhas adicionais;
3. verifica para cada uma das 69 linhas as 40 desigualdades estritas;
4. verifica os 35 determinantes não nulos e os dez sinais da assinatura;
5. verifica que os 69 pares assinatura–orientação são distintos;
6. grava `M7/69_testemunhas_pares_t_crescente.csv`.

A validação usa `fractions.Fraction`, sem arredondamento numérico.

## Escopo

As 69 testemunhas realizam exatamente os 69 pares considerados viáveis na triagem, para inclinações fixas `t_i=i-1`. Isso não classifica os outros 323 pares para inclinações crescentes arbitrárias, nem demonstra que a lista de assinaturas é exaustiva fora desta subfamília.
