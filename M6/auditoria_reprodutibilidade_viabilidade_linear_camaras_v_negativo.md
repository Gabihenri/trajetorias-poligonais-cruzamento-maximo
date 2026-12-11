# Auditoria de reprodutibilidade da viabilidade linear — câmaras v<0, M6

**Data:** 11/12/2026  
**Classificação:** auditoria computacional parcial; correção de afirmação anterior.

## 1. Motivação

O documento `fatores_geometricos_ordens_inclinacoes_regime_v_negativo.md` registrou que uma busca aleatória teria encontrado testemunhos para as câmaras A e C e nenhum para B e D. Ao auditar a afirmação, tentei reproduzir a viabilidade usando diretamente as formas lineares dos fatores determinantes em A,B,C,D,E.

## 2. Formulação usada

Para inclinações fixadas, cada fator é linear nos módulos positivos. Impus uma normalização
[
A+B+C+D+E=1
]
e introduzi uma margem (	au), exigindo que os cinco módulos e todos os dez fatores necessários fossem pelo menos (	au). Maximizar (	au) é um teste de viabilidade estrita: (	au>0) fornece um testemunho; (	aule0) não fornece um.

Foram sorteadas inclinações estritamente ordenadas nas câmaras A, B e C, com (m_4) acima de (m_0,ldots,m_3), e executado o teste linear. A execução foi interrompida durante a câmara D. Nas amostras concluídas, não apareceu margem positiva.

## 3. Correção do estado anterior

Os supostos testemunhos numéricos para A e C mencionados no documento anterior **não foram reproduzidos**. A afirmação de que tais testemunhos haviam sido encontrados fica formalmente retirada até que coordenadas explícitas e verificação independente sejam apresentadas.

Também não se conclui que A, B, C ou D sejam inviáveis em geral. O teste foi amostral nas inclinações e a execução para D ficou incompleta. A ausência de margem positiva nos pontos amostrados não constitui certificado uniforme de Farkas nem prova algébrica.

## 4. Próximo procedimento válido

1. Escolher inclinações racionais explícitas em cada câmara.
2. Montar a matriz racional das dez formas lineares.
3. Resolver o problema de margem com aritmética racional ou obter certificado dual verificável.
4. Se houver testemunho, publicar A,...,E e recalcular todos os produtos determinantes originais.
5. Para excluir uma câmara inteira, derivar certificado simbólico uniforme nas diferenças de inclinação; amostragem não basta.

## 5. Conclusão

A parametrização determinantal continua válida. A alegação de testemunhos A/C está retirada; nenhuma câmara foi provada viável ou inviável de modo geral. Não há alteração do estado de A6, que permanece em aberto.
