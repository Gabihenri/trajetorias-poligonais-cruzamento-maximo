# M21 — candidata numérica a partir da configuração M20

Data: 12/12/2026. Branch: `integracao/quarto-publicacoes`.

## Classificação

**Candidata numérica; admissibilidade ainda não certificada.** Não registrar como teorema nem atualizar a conclusão de M21.

## Dados da construção candidata

21 suportes com direções `theta_i=(i-1)pi/21`, i=1,...,21. Offsets racionais:

`(0,-2.0002173,0.31148301,-1.9927603,0.29839817,-2.02791376,0.29105912,-1.99968357,0.3026742,-2.00485254,0.33445253,-1.99229475,0.51963967,-1.9566011,0.9074325,-1.11969173,1.85908737,-0.07660003,1.98449975,0.5,2)`.

Os primeiros 20 offsets são os da candidata M20; o offset 21 foi escolhido como 2. Vértices internos são as interseções de suportes consecutivos. Extremos finitos: parâmetro -20 no primeiro suporte e +15 no último.

## Diagnóstico numérico

Cálculo em ponto flutuante:
- 19 suportes internos; 342 cruzamentos não consecutivos;
- 684/684 desigualdades escalares de ordenação estritamente positivas;
- 1.330 determinantes de triplas avaliados, nenhum numericamente nulo;
- módulo mínimo observado dos determinantes: aproximadamente 0.0018067441995844868;
- menor margem de ordenação: aproximadamente 5.690686297918634;
- 40/40 desigualdades dos extremos positivas;
- menor margem dos extremos: aproximadamente 1.7308670004214015.

## Conclusão permitida

A configuração é uma candidata promissora. Os resultados acima são exclusivamente numéricos e não certificam os sinais exatos. A cota superior conhecida continua sendo `A21<=sin(pi/11)`. Só será possível concluir igualdade se um certificado intervalar racional provar todos os 1.330 determinantes, 684 desigualdades de ordenação e 40 desigualdades dos extremos.

## Tentativa de certificação

Uma implementação direta com `Fraction` e Taylor intervalar foi iniciada, mas excedeu o limite de execução antes de produzir resultado. Nenhum sucesso de certificação deve ser inferido dessa tentativa.
