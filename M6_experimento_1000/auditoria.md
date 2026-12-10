# M=6 — auditoria do experimento de 1.000 trajetórias

A auditoria foi executada sobre o CSV fornecido nesta conversa. O conjunto contém 1.000 trajetórias de seis segmentos, com vértices inteiros e interseções armazenadas como frações racionais.

## Resultado

- 1.000/1.000 linhas passaram na recontagem independente.
- Para cada trajetória, foram recalculados todos os 10 pares não consecutivos.
- As interseções foram recalculadas com `fractions.Fraction`, comparadas par a par com o CSV e verificadas quanto à distinção.
- Frequências: 0:132, 1:232, 2:224, 3:182, 4:107, 5:58, 6:44, 7:11, 8:6, 9:3, 10:1.
- Média: 2,37.
- Tentativa 912: 10/10 cruzamentos próprios e 10 pontos distintos.

## Arquivo-fonte e integridade

- `resultados_M6_1000_trajetorias.csv`
- 328.330 bytes
- SHA-256: `7cb63684989253c337503ccf341bd9ab28c3dd3529c6297207132b03a8e0ade2`

O CSV permanece preservado na Biblioteca de arquivos e foi auditado nesta execução; o binário/CSV integral ainda não foi incorporado a este diretório Git. Para reprodução, disponibilize o arquivo com o nome acima ao lado de `verificar_M6.py`.

## Limite

O resultado atinge o limite combinatório Q(6)=10 para uma trajetória. Não determina A6: o funcional angular não foi calculado ou otimizado por este experimento.
