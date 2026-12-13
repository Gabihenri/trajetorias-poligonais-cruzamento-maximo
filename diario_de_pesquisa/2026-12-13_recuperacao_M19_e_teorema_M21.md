# Diário científico — recuperação M19 e novo resultado M21

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## M19 — recuperação e reprodução independente

Foram recuperados os arquivos existentes:
- M19/teorema_A19_sin_pi_10.md
- M19/verificadores/verificar_M19_intervalos_racionais.py

O verificador foi reimplementado independentemente nesta sessão com a
mesma aritmética intervalar racional e as mesmas fórmulas. Resultado:
- 969/969 determinantes de triplas excluem zero;
- 272/272 ordenações interiores são estritas;
- os dois extremos, com parâmetros -10 e 10, foram certificados;
- margem inferior mínima dos determinantes: 0.010801714359816554;
- margem inferior mínima das ordenações: 153.38046229655984.

Isso confirma independentemente os cálculos publicados e sustenta
A19=sin(pi/10), máximo atingido. A implementação equivalente foi
executada; não se afirma que o arquivo original remoto tenha sido
executado diretamente.

## M21 — nova construção

Foi resolvido um sistema linear estrito de ordenação para 21 suportes
com direções theta_i=(i-1)pi/22. Após uma perturbação racional dos offsets,
foi obtida a lista explícita registrada em
M21/teorema_A21_sin_pi_11.md.

A reprodução independente equivalente, executada localmente em Python 3.13.5
com aritmética Fraction, aprovou:
- 1.330/1.330 determinantes de triplas;
- 684/684 desigualdades de ordenação interior;
- 76/76 desigualdades dos extremos;
- margens inferiores positivas, conforme a tabela do teorema.

Os extremos livres são t=-11 e t=11. A construção atinge a separação
angular pi/11. A cota superior pelo subconjunto dos 11 segmentos ímpares
é sin(pi/11). Portanto A21=sin(pi/11), com máximo atingido.

Saída da reprodução local: PASS; margens inferiores 0.0142497992057608
(determinantes), 15.3062173840899 (ordenações) e 0.308965837074767
(extremos). A execução foi da implementação independente equivalente;
a execução direta do blob GitHub recém-publicado ainda deve ser registrada
em checkout limpo, junto com o hash do arquivo efetivamente executado.

## Próxima etapa

1. Reexecutar diretamente o arquivo M21 em checkout limpo e registrar
   ambiente, comando, saída e hash.
2. Atualizar a tabela operacional para refletir M8 e os resultados
   M10–M21, preservando os históricos.
3. Prosseguir para M22 com direções igualmente espaçadas e buscar
   certificação completa, sem presumir que a construção M21 se transfira
   automaticamente.
4. Manter a auditoria bibliográfica da novidade como tarefa separada.
