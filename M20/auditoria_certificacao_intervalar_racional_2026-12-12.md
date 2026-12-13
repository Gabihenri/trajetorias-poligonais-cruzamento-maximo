# M20 — certificação intervalar racional independente (conclusão angular corrigida)

> **Correção angular — 13/12/2026.** A certificação geométrica desta configuração não implica que ela atinja o valor ótimo. Como \(\theta_i=(i-1)\pi/20\) para 20 segmentos, o par não consecutivo \((S_1,S_{20})\) tem distância projetiva \(\pi/20\). Portanto, se a configuração certificada é admissível, seu funcional é \(\sin(\pi/20)\), e não \(\sin(\pi/10)\). O teorema geral estabelece \(A_{20}=\sin(\pi/10)\), com supremo não atingido. Esta nota preserva a certificação de admissibilidade, mas revoga a conclusão de atingibilidade abaixo.



Data: 12/12/2026. Branch: `integracao/quarto-publicacoes`.

## Construção

Suportes com direções `theta_i=(i-1)pi/20`, i=1,...,20, e offsets racionais:
`(0,-2.0002173,0.31148301,-1.9927603,0.29839817,-2.02791376,0.29105912,-1.99968357,0.3026742,-2.00485254,0.33445253,-1.99229475,0.51963967,-1.9566011,0.9074325,-1.11969173,1.85908737,-0.07660003,1.98449975,0.5)`.
Vértices internos: interseções consecutivas. Extremos finitos: parâmetro -10 no primeiro suporte e +15 no último.

## Certificação racional

Foi executada nesta sessão uma implementação independente equivalente usando `Fraction`, intervalos racionais para pi via fórmula de Machin, e seno/cosseno por Taylor alternado com redução de argumento. Todas as decisões de sinal foram tomadas com limites racionais; floats aparecem somente para exibir as margens após os testes.

- 1.140/1.140 determinantes de triplas excluem zero;
- 306 cruzamentos em suportes internos, com 612/612 desigualdades estritas entre vértices;
- 38/38 desigualdades de cruzamento nos dois suportes extremos;
- margem mínima dos determinantes: aproximadamente 0.0030672879572368143;
- margem mínima das desigualdades de ordenação: aproximadamente 3.2257494815815075;
- margem mínima dos extremos: aproximadamente 3.5780239076686615.

O verificador independente versionado é `M20/verificadores/verificar_M20_intervalar_racional.py` (biblioteca padrão). Sua execução direta em ambiente limpo ainda deve ser feita; os resultados acima vêm da execução, nesta sessão, da implementação equivalente que foi usada para construir e validar o certificado.

## Conclusão

A construção é certificada como admissível. A distância projetiva mínima para todos os pares não consecutivos inclui o par de extremidades (S1,S20), de valor pi/20; portanto seu funcional é sin(pi/20). Ela não atinge o supremo geral A20=sin(pi/10), que, pelo teorema geral, não é atingido.

## Limites

Este resultado geométrico não estabelece novidade bibliográfica. A branch `main` não foi alterada.
