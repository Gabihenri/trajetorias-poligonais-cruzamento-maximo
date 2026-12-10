# Classificacao das dependencias constantes entre os dez determinantes externos — M=7

Data: 10/12/2026  
Branch: `integracao/quarto-publicacoes`

## Resultado exato

Considere as dez linhas externas correspondentes, nesta ordem, a
`KEYS=(135,136,137,146,147,157,246,247,257,357)`. Cada linha e o vetor
de coeficientes de uma forma linear em (z_1,\ldots,z_7), cujos
coeficientes dependem linearmente das inclinacoes (t_1,\ldots,t_7).

Expandindo os coeficientes das sete coordenadas em relacao as sete
variaveis (t_l), obtemos uma matriz racional (C\in\mathbb Q^{49\times10}).
O calculo exato fornece

\[
\operatorname{rank}(C)=9,\qquad \dim\ker C=1,
\]
com gerador
\[
v=(-1,0,1,0,0,-1,0,0,0,1)^T.
\]

Portanto, toda dependencia linear com pesos constantes entre as dez
linhas externas, identicamente em todas as inclinacoes, e multiplo
escalar de
\[
-E_{135}+E_{137}-E_{157}+E_{357}=0.
\]

## Consequencia para certificados externos constantes

Para uma combinacao nao negativa das linhas externas ja multiplicadas
pelos sinais da assinatura, os quatro sinais nas posicoes
((135,137,157,357)) precisam ser proporcionais a
((-1,+1,-1,+1)), ou ao seu oposto. Os outros seis sinais nao sao
restringidos por esta dependencia.

No fecho simetrico de F138 ha 36 assinaturas que satisfazem essa
condicao. Como existem duas orientacoes internas, isso corresponde a
72 pares assinatura–orientacao: exatamente os 72 certificados universais
publicados anteriormente.

Assim, a busca por dependencias constantes que usem **somente as dez
linhas externas** esta esgotada: nao ha uma segunda relacao linear
independente que produza novos certificados desse tipo.

## Limite logico

Este resultado nao classifica os demais 251 pares. Em particular, nao
exclui:
- certificados que combinem linhas externas e linhas de interioridade;
- certificados com pesos racionais ou polinomiais dependentes dos gaps;
- outras escalas positivas das linhas que produzam identidades nao
  capturadas por uma dependencia constante entre as linhas externas.

Logo, a conclusao e uma classificacao completa de um mecanismo restrito
de certificados, nao uma prova de viabilidade ou inviabilidade dos
demais sistemas.

## Reproducao

```bash
python M7/verificadores/classificar_dependencias_constantes_determinantes.py
```

A verificacao usa apenas aritmetica racional exata do SymPy. O script
confere o posto, o nucleo e a identidade de dependencia.
