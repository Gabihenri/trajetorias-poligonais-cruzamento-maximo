# Construções de cruzamento máximo — M=3 a M=30

## Resultado auditado

O arquivo `construcao_geral_resultados_M3_M30.csv` registra uma construção inteira para cada M consecutivo de 3 a 30. Em todos os 28 casos, o número de cruzamentos próprios entre pares não consecutivos coincide com

\[
Q(M)=\frac{(M-1)(M-2)}2.
\]

Os cruzamentos são todos distintos. Portanto, cada construção atinge o limite combinatório de pares não consecutivos para o respectivo M. O maior caso registrado é M=30, com 406 cruzamentos distintos.

## Reprodução independente

Execute:

```bash
python verificar_construcoes.py
```

O verificador regenera deterministicamente os 28 casos a partir do gerador, recalcula as interseções com `fractions.Fraction`, verifica a interioridade estrita e a distinção dos pontos, e confere todos os metadados do CSV.

Saída auditada:

```
AUDITORIA M3-M30 APROVADA
28 casos regenerados deterministicamente.
Todos os pares não consecutivos cruzam propriamente.
Todos os pontos de cruzamento são distintos (Fraction exato).
Contagens verificadas: Q(M)=(M-1)(M-2)/2, de M=3 a M=30.
```

## Parâmetros e proveniência

- D=1000 em todos os casos.
- Semente-base: 20261206; a semente efetiva de cada M é base + M.
- Uma tentativa por caso (`search_trials=1`).
- O gerador usa pontos perturbados de uma parábola e permuta os índices dos vértices na ordem pares seguida da ordem ímpares.
- O verificador confirma o resultado computacionalmente; a justificativa estrutural geral da construção deve ser apresentada separadamente como prova matemática, não inferida apenas da tabela.

## Limite do resultado

Este diretório trata exclusivamente da **contagem combinatória de cruzamentos**. Não calcula nem certifica o funcional angular a(P), os supremos A_M, nem a fórmula geral angular. Coordenadas grandes também não são evidência de otimalidade angular.
