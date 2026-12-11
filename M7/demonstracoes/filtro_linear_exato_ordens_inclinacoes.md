# M=7 — auditoria da tentativa de reduzir interioridade por ordem de inclinações

## Conclusão da auditoria

A proposta anterior de substituir as inclinações reais pelos postos inteiros de sua ordem **não é uma redução equivalente**. Ela preserva os sinais de (t_i-t_j), mas não preserva os valores dos denominadores que aparecem nas abscissas de interseção
\[
x_{ij}=\frac{z_i-z_j}{t_i-t_j}.
\]
As comparações de interioridade dependem das magnitudes dessas diferenças, não apenas de seus sinais. Portanto, duas configurações com a mesma ordem de inclinações podem ter diferentes sistemas lineares em (z), e a viabilidade no representante (t_i=\operatorname{rank}(i)) não classifica toda a célula de ordem.

**Resultado da auditoria:** a enumeração de 2.520 ordens × 32 orientações usando postos inteiros é apenas um teste de sistemas para representantes igualmente espaçados. Não elimina ordens globais, não prova inviabilidade de nenhuma célula inteira e não fornece classificação de M=7.

## O que permanece válido

1. Para inclinações reais fixadas e distintas, cada interseção na reta dual (L_i:y=t_i x-z_i) tem abscissa (x_{ij}=(z_i-z_j)/(t_i-t_j)).
2. Para cada segmento interno (i=2,\ldots,6), seus quatro cruzamentos não adjacentes devem estar entre as abscissas dos dois extremos (x_{i,i-1}) e (x_{i,i+1}).
3. Fixada a ordem dos dois extremos e os valores reais (t_i), cada cruzamento produz duas desigualdades estritas lineares em (z). São 40 desigualdades para os cinco segmentos internos.
4. A translação comum (z_i\mapsto z_i+c) não altera essas desigualdades.

## Formulação correta

A interioridade é uma condição linear em (z) **parametrizada pelos valores reais de (t)**. Depois de normalizar (t_1=0,t_3=1), ainda restam cinco parâmetros reais (sujeitos à ordem escolhida), e não se pode substituí-los pelos postos inteiros.

Uma abordagem válida deve manter esses parâmetros. Opções:
- estudar a viabilidade semialgébrica conjunta em ((t,z)), com denominadores removidos cuidadosamente segundo os sinais conhecidos em cada célula de ordem;
- derivar critérios de eliminação que sejam uniformes em todos os valores de (t) dentro da célula;
- usar amostragem racional apenas para encontrar testemunhas, nunca para provar inviabilidade de toda uma célula.

Para uma célula de ordem fixada, após multiplicar cada comparação por denominadores com sinal controlado, as condições tornam-se polinomiais bilineares ou de grau superior em ((t,z)). Não são, em geral, um LP constante por célula.

## Sobre o gerador versionado

O arquivo `verificadores/gerar_sistemas_interioridade_ordem.py` constrói corretamente as matrizes racionais para a escolha artificial (t_i=\operatorname{rank}(i)). Ele deve ser interpretado somente como:
- teste estrutural da contagem de 32 orientações;
- exemplo de construção das desigualdades para um vetor específico de inclinações.

Ele **não** deve ser usado para classificar ordens de inclinação nem para produzir certificados globais de inviabilidade. O teste de 80.640 combinações realizado em 2026-12-11 apenas confirmou essa geração combinatória para representantes igualmente espaçados.

## Próximas etapas matemáticas válidas

1. Derivar e documentar as 40 desigualdades com (t_1=0,t_3=1) e os demais (t_i) como variáveis reais.
2. Remover denominadores com atenção aos sinais da célula de ordem, produzindo um sistema semialgébrico exato.
3. Investigar se identidades projetivas, convexidade ou desigualdades de ordenação reduzem esse sistema semialgébrico.
4. Separar testemunhas racionais (prova de existência local) de certificados de impossibilidade uniforme (prova de exclusão de célula).
5. Só depois integrar os 35 determinantes de não concorrência e certificar admissibilidade.

## Errata — 2026-12-11

A versão anterior deste documento afirmava que a ordem dos (t_i) bastava para construir um LP equivalente, usando os postos inteiros como valores de (t_i). Essa afirmação era falsa: os denominadores (t_i-t_j) entram quantitativamente nas comparações (x_{ij}-x_{ik}). A versão foi substituída por esta auditoria para preservar o histórico e impedir que os resultados da enumeração sejam interpretados como prova global.
