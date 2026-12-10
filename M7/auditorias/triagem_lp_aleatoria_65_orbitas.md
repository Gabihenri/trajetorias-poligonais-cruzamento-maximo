# Triagem LP aleatória das 65 órbitas restantes — M=7

Data: 2026-12-10  
Branch: `integracao/quarto-publicacoes`

## Escopo

Foi feita uma triagem exploratória adicional das 65 assinaturas que ainda não tinham testemunha documentada depois das duas novas construções racionais. Para cada assinatura foram testadas as duas orientações internas já conhecidas como viáveis:

- `(0,1,0,1,0)`;
- `(1,0,1,0,1)`.

As inclinações duais foram escolhidas em 30 amostras pseudoaleatórias estritamente crescentes, com extremos fixos (t_1=0), (t_7=10) e cinco valores internos uniformes em ((0,10)), ordenados crescentemente. A semente usada foi `20261210`.

Para cada combinação (assinatura, orientação, vetor de inclinações), foi resolvido um problema de viabilidade linear com margem comum (epsilon): maximizar (epsilon), sujeito às 40 desigualdades estritas de interioridade e às dez desigualdades de sinal correspondentes à assinatura. A normalização (z_1=0) remove a liberdade de translação vertical. Um candidato só seria considerado numericamente viável se o ótimo retornasse (epsilon>10^{-7}).

## Resultado observado

- 65 assinaturas-alvo;
- 2 orientações internas por assinatura;
- 30 vetores de inclinações por orientação;
- 3.900 problemas lineares resolvidos;
- nenhum problema retornou margem positiva acima do limiar (10^{-7}).

## Interpretação — limite importante

Este resultado é **somente uma triagem numérica negativa para a amostragem realizada**. Não prova que qualquer uma das 65 assinaturas seja inviável. Em particular:

1. os vetores de inclinações foram amostrados, não enumerados exaustivamente;
2. não foram produzidos certificados racionais de Gordan;
3. não foi provada inviabilidade para inclinações arbitrárias;
4. não se conclui que as órbitas sejam geometricamente impossíveis.

A busca também não altera as duas testemunhas novas nem a cobertura anterior: permanecem 65 assinaturas com testemunha documentada (63 antigas + 2 novas), cobrindo 38 órbitas. As 65 restantes continuam classificadas apenas como **sem testemunha documentada**.

## Implementação da triagem

O experimento foi executado em Python com NumPy e SciPy (HiGHS), usando a formulação linear já empregada na pesquisa: cada abscissa de interseção (x_{ij}=(z_i-z_j)/(t_i-t_j)) é linear em (z) quando (t) está fixado. Para cada segmento interno, as posições dos quatro cruzamentos não adjacentes foram impostas estritamente entre os dois vértices do segmento, totalizando 40 linhas.

Para cada triplo externo (i<j<k), foi imposta a desigualdade do sinal prescrito para
[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
]
A função objetivo maximiza uma margem comum, de modo que soluções apenas na fronteira não sejam contadas como viáveis.

O código exploratório foi executado nesta sessão; não foi adicionado como verificador permanente porque a amostragem aleatória não constitui certificado matemático e depende de SciPy/HiGHS. A reprodução exata da sequência pseudoaleatória pode depender das versões das bibliotecas numéricas.

## Próxima ação recomendada

Aumentar a busca de modo estruturado: identificar quais sinais/triplos e quais desigualdades de interioridade bloqueiam cada assinatura nas amostras, agrupar padrões por obstruções recorrentes e, para candidatos promissores, tentar produzir certificados racionais de Gordan. Alternativamente, variar sistematicamente a família de inclinações em vez de ampliar indiscriminadamente a amostragem aleatória.
