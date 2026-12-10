# M=6 — revalidação independente do CSV de 1.000 trajetórias

Data: 10/12/2026  
Arquivo recuperado: `resultados_M6_1000_trajetorias(2)(1)(1).csv`  
Tamanho: 328.330 bytes  
SHA-256: `7cb63684989253c337503ccf341bd9ab28c3dd3529c6297207132b03a8e0ade2`

## 1. Identidade com o artefato histórico

O arquivo recém-recuperado tem o mesmo tamanho e o mesmo SHA-256 já registrados em `M6/README.md` para `resultados_M6_1000_trajetorias.csv`. Portanto, trata-se de uma cópia byte a byte do artefato histórico, não de uma nova amostra aleatória nem de um experimento independente.

## 2. Verificação estrutural

Foram lidas exatamente 1.000 linhas de dados, com as colunas `trial`, `pair_crossings`, `distinct_points`, `vertices` e `intersections`.

A revalidação independente percorreu os 1.000 registros e, para cada interseção declarada:

1. reconstruiu os dois segmentos a partir dos sete vértices;
2. recalculou os parâmetros de interseção usando aritmética racional exata (`fractions.Fraction`);
3. exigiu ambos os parâmetros estritamente em `(0,1)`;
4. comparou as coordenadas racionais recalculadas com as coordenadas armazenadas no CSV;
5. verificou que os pares eram não consecutivos e não repetidos;
6. verificou que os pontos de cruzamento eram distintos dentro de cada trajetória;
7. conferiu que o número de registros de interseção coincidia com `pair_crossings` e `distinct_points`.

**Resultado:** 1.000/1.000 trajetórias passaram em todos os testes. Foram validadas 2.370 interseções próprias no conjunto completo, todas com coordenadas exatas coincidentes com as armazenadas.

## 3. Distribuição revalidada

| Cruzamentos próprios | Trajetórias |
|---:|---:|
| 0 | 132 |
| 1 | 232 |
| 2 | 224 |
| 3 | 182 |
| 4 | 107 |
| 5 | 58 |
| 6 | 44 |
| 7 | 11 |
| 8 | 6 |
| 9 | 3 |
| 10 | 1 |
| **Total** | **1.000** |

- Média: 2,37 cruzamentos por trajetória.
- Máximo observado: 10, que é o limite combinatório para seis segmentos.
- Única trajetória com 10 cruzamentos: tentativa 912.
- Vértices da tentativa 912:
  `[[-902,111],[937,-416],[-653,582],[-152,-424],[-343,990],[-929,-387],[-207,757]]`.

## 4. Interpretação e limites

Esta auditoria confirma a integridade geométrica e aritmética exata dos dados registrados no CSV. Não transforma a busca aleatória em prova de otimalidade angular e não determina (A_6).

A trajetória da tentativa 912 maximiza a quantidade de cruzamentos, mas seu valor angular mínimo registrado é aproximadamente 0,6421138102830419. Ela não deve ser confundida com o candidato angular separado, reportado com (a(P)\approx0,86598), cuja precisão original ainda está pendente.

## 5. Próxima etapa

O CSV continua precisando ser incorporado como arquivo bruto ao repositório. Este relatório registra a revalidação e o hash, mas não substitui o artefato de 328.330 bytes. A próxima ação sobre (A_6) deve priorizar a recuperação das coordenadas integrais do candidato 0,86598, sem reiniciar a busca aleatória de 1.000 trajetórias.

## 6. Classificação epistemológica

- Integridade do CSV e correspondência dos cruzamentos: **resultado computacional revalidado por aritmética racional exata**.
- Existência de uma trajetória M6 com os dez cruzamentos: **testemunha computacional exata**.
- Valor ótimo (A_6): **em aberto**.
- Candidato angular 0,86598: **registro histórico ainda não certificado**.
