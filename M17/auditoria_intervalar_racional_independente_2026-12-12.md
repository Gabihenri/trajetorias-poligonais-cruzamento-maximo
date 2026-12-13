# M17 — reprodução independente por intervalos racionais

Data: 12/12/2026. Branch: `integracao/quarto-publicacoes`.

## Resultado

A construção alternativa de 17 suportes foi reavaliada por implementação independente com aritmética racional intervalar. Todas as decisões de sinal foram feitas com `Fraction`; ponto flutuante foi usado apenas para apresentar margens após os sinais já estarem certificados.

- 680/680 determinantes de triplas de suportes excluem zero.
- 210/210 condições de ordenação interior têm produto dos fatores de posição estritamente negativo.
- 62/62 comparações dos extremos finitos são estritamente positivas, incluindo as posições dos vértices e os cruzamentos nos dois suportes extremos.
- Margem inferior mínima dos determinantes: aproximadamente 0.018178100634281345.
- Margem inferior mínima das ordenações: aproximadamente 11.822381633237121.
- Margem inferior mínima das comparações extremas: aproximadamente 4.152391199673826.

Os intervalos trigonométricos usam Machin para pi (80 termos para arctan(1/5), 20 para arctan(1/239)) e séries de Taylor alternadas, com redução dos argumentos a [0, pi/2]. Para cosseno, o resto alternado é aplicado após a cauda ser decrescente; para seno, os termos já são decrescentes no intervalo. Monotonicidade trigonométrica fornece os extremos dos intervalos.

## Conclusão

A testemunha de M17 é admissível. Suas direções são theta_i=(i-1)pi/18, portanto a menor separação projetiva entre segmentos não consecutivos é pi/9. Com a cota geral A17<=sin(pi/9), conclui-se A17=sin(pi/9), máximo atingido.

## Artefato de reprodução

Novo verificador independente, apenas biblioteca padrão:
`M17/verificadores/verificar_M17_intervalar_independente.py`.

Comando:
`python M17/verificadores/verificar_M17_intervalar_independente.py`.

A execução matemática independente desta auditoria foi realizada no ambiente Python desta sessão. O novo arquivo foi versionado para reprodução limpa posterior; não se afirma que a chamada direta do arquivo remoto tenha sido executada nesta sessão. O verificador SymPy original continua separado e sua execução anterior excedeu o limite de tempo.

## Escopo

Este certificado valida a construção angular M17. Não resolve M18 nem substitui a auditoria bibliográfica de novidade do funcional.
