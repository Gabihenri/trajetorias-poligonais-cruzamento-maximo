# M20 — candidata numérica por extensão de M19 (12/12/2026)

## Classificação

**Experimento numérico promissor; ainda não é teorema.** A certificação intervalar racional não foi concluída nesta etapa. Portanto, não atualizar o estado de M20 para igualdade provada.

## Construção candidata

Direções `theta_i=(i-1)pi/20`, i=0,...,19. Offsets racionais:

`(0,-2.0002173,0.31148301,-1.9927603,0.29839817,-2.02791376,0.29105912,-1.99968357,0.3026742,-2.00485254,0.33445253,-1.99229475,0.51963967,-1.9566011,0.9074325,-1.11969173,1.85908737,-0.07660003,1.98449975,0.5)`.

Os primeiros 19 offsets coincidem com a testemunha racional M19; o vigésimo foi escolhido como 0.5. Vértices internos são interseções de suportes consecutivos. Extremos finitos propostos: parâmetro -10 no primeiro suporte e +15 no último.

## Diagnóstico numérico realizado

Com cálculo em ponto flutuante:
- 306/306 cruzamentos não consecutivos nos 18 suportes internos ficaram entre os dois vértices adjacentes (612 desigualdades escalares);
- 1.140 determinantes de triplas foram avaliados; nenhum ficou numericamente próximo de zero;
- módulo mínimo observado dos determinantes: aproximadamente 0.0030672879572367084;
- menor margem de ordenação: aproximadamente 3.2257494815815093;
- menor margem dos extremos: aproximadamente 3.5780239076686637;
- todos os 19 cruzamentos no suporte inicial ficaram depois de -10;
- todos os 19 cruzamentos no suporte final ficaram antes de +15.

Esses números são diagnósticos em ponto flutuante, não certificados de sinal.

## Próximo passo obrigatório

Construir e executar um certificado intervalar racional eficiente para:
1. os 1.140 determinantes de triplas;
2. as 612 desigualdades de ordenação;
3. as 38 desigualdades dos extremos.

Só após todos os intervalos excluírem zero será legítimo concluir admissibilidade. Se a certificação passar, as direções igualmente espaçadas fornecem a separação mínima `pi/10`, e a cota geral `A20<=sin(pi/10)` poderá ser atingida. Até lá, manter `A20<=sin(pi/10)` como única conclusão provada.
