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


## Demonstração geral para todo M

Foi acrescentada a demonstração [demonstracao_geral_existencia_M_todo.md](demonstracao_geral_existencia_M_todo.md). Ela prova que, para todo M≥3, existe uma trajetória com coordenadas inteiras que realiza todos os Q(M) cruzamentos próprios em pontos distintos.

A prova separa três ingredientes:
1. a permutação dos índices pares e ímpares, que garante a alternância das extremidades de quaisquer duas arestas não consecutivas;
2. a convexidade estrita dos pontos sobre um gráfico, que transforma alternância em cruzamento próprio;
3. uma escolha racional genérica que exclui colinearidades triplas e concorrências de três retas-suporte, assegurando a distinção dos cruzamentos.

A busca computacional M3–M30 fornece exemplos reproduzíveis; a prova geral não depende desses 28 exemplos. Uma fórmula explícita simples para as coordenadas inteiras e limites quantitativos para seu tamanho continuam em aberto. Este resultado é exclusivamente combinatório e não resolve A_M.


### Verificação computacional auxiliar do lema

O script `verificar_lema_alternancia.py` testa a alternância dos extremos para todos os pares de arestas não consecutivas até um M configurável:

```bash
python verificar_lema_alternancia.py --max-M 500
```

A verificação finita é uma checagem auxiliar. A validade para todo M decorre do lema e dos quatro casos de paridade demonstrados no documento de prova.
