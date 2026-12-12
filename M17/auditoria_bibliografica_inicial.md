# M17 — auditoria bibliográfica inicial do problema angular

Data da busca: 12/12/2026.

## Pergunta auditada

Foi procurado trabalho anterior que estude diretamente o seguinte funcional para uma trajetória poligonal aberta de M segmentos:

[
a(P)=min_{j-igeq 2}|sin(	heta_i-	heta_j)|,
]

sob a condição de que todo par de segmentos não consecutivos se cruze propriamente, com pontos de cruzamento distintos e sem concorrência tripla, e o problema de otimizar (A_M=sup_P a(P)).

## Trabalhos próximos encontrados

1. **J. L. Álvarez-Rebollar et al., “Crossing and intersecting families of geometric graphs on point sets” (2024).** Estuda famílias mutuamente cruzantes de grafos geométricos, caminhos, ciclos e outros objetos em conjuntos de pontos em posição geral. A noção de cruzamento é combinatória/geométrica; o resumo e a introdução consultados não formulam o funcional angular mínimo baseado em (|sin(	heta_i-	heta_j)|).  
   DOI: https://doi.org/10.1007/s00373-023-02734-9  
   Página: https://link.springer.com/article/10.1007/s00373-023-02734-9

2. **O. Aichholzer, J. Kynčl, M. Scheucher, B. Vogtenhuber e P. Valtr, “On crossing-families in planar point sets” (2022).** Investiga famílias de segmentos mutuamente cruzantes determinados por conjuntos de pontos em posição geral, com foco em tamanho e estrutura das famílias. Não foi identificada no resumo consultado a otimização angular de trajetórias abertas.  
   DOI: https://doi.org/10.1016/j.comgeo.2022.101899  
   Página: https://www.sciencedirect.com/science/article/pii/S0925772122000426

3. **J. Pach, N. Rubin e G. Tardos, “Planar point sets determine many pairwise crossing segments” (2021).** Prova resultados construtivos sobre a existência de muitos segmentos mutuamente cruzantes determinados por conjuntos de pontos. O foco é cardinalidade de famílias cruzantes, não o funcional angular da trajetória.  
   DOI: https://doi.org/10.1016/j.aim.2021.107779  
   Página: https://www.sciencedirect.com/science/article/pii/S0001870821002188

4. **B. Aronov et al., “Crossing Families” (1994).** Trabalho clássico sobre famílias de segmentos cujos pares se intersectam internamente, com limites de existência em conjuntos de pontos. É antecedente conceitual para a condição de cruzamento, mas não foi identificado como estudo do ótimo angular aqui definido.  
   PDF: https://cims.nyu.edu/~pach/publications/crossv.pdf

## Conclusão provisória da auditoria

A busca inicial encontrou literatura substancial sobre famílias de segmentos e grafos geométricos mutuamente cruzantes. Nos resumos, introduções e páginas consultadas, não foi localizado o mesmo problema de otimização do menor seno da diferença angular em uma trajetória poligonal aberta com todos os pares não consecutivos cruzando propriamente.

Isso **não prova ineditismo**. A busca ainda não é sistemática o bastante para sustentar uma afirmação de novidade: faltam consultas em bases bibliográficas especializadas, busca por variantes terminológicas e leitura integral de trabalhos potencialmente próximos. A formulação segura para apresentação é: “problema de otimização angular investigado nesta pesquisa; relação com a literatura de crossing families em análise”, sem declarar que o problema é inédito.

## Distinção de escopo

Os artigos citados estudam principalmente existência, tamanho ou estrutura de famílias cruzantes em point sets. O presente problema fixa a ordem de segmentos de uma trajetória e otimiza uma quantidade angular mínima entre pares não consecutivos. A proximidade do tema não implica equivalência dos problemas.

