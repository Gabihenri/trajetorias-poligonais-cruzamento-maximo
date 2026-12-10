# Construções de cruzamento máximo — M7 e M8

## Escopo

Foram recuperadas duas trajetórias inteiras em `relatorio_otimizacao_M7_M8.json`, geradas por busca/otimização computacional. Um verificador independente foi escrito com aritmética racional exata para testar cada par de segmentos não consecutivos.

## Resultado da verificação

- **M=7:** 8 vértices, 15 pares não consecutivos, todos com cruzamento próprio e 15 pontos distintos. O limite combinatório `(M-1)(M-2)/2 = 15` é atingido.
- **M=8:** 9 vértices, 21 pares não consecutivos, todos com cruzamento próprio e 21 pontos distintos. O limite combinatório `(M-1)(M-2)/2 = 21` é atingido.

O teste usa coordenadas inteiras e calcula parâmetros de interseção e pontos em `fractions.Fraction`; não depende de arredondamento em ponto flutuante.

## Classificação epistemológica

- A existência dessas duas trajetórias é **certificada exatamente** pelo verificador.
- A afirmação de máximo número de cruzamentos segue do limite trivial de um cruzamento por par não consecutivo, combinado com a construção que atinge todos os pares.
- Isso é um resultado sobre **quantidade de cruzamentos**, não sobre o funcional angular `a(P)) ou os valores `A_7` e `A_8`.
- Não constitui classificação angular global nem prova da fórmula geral para `A_M`.

## Reprodução

Execute:

```bash
python M7_M8_cruzamentos_maximos/verificar_construcoes.py
```

Saída esperada:

```text
M=7: 15 pares não consecutivos cruzam propriamente; 15 pontos distintos; verificação racional exata APROVADA.
M=8: 21 pares não consecutivos cruzam propriamente; 21 pontos distintos; verificação racional exata APROVADA.
```

## Proveniência

Dados recuperados do arquivo da Biblioteca `relatorio_otimizacao_M7_M8.json` (5.908 bytes), cuja cópia foi materializada para auditoria. O relatório original contém ainda registros explícitos de pontos de interseção racionais. O verificador aqui incorporou apenas as coordenadas inteiras das duas trajetórias, para permitir reprodução autônoma.

**Limitação:** o algoritmo original de busca local não é uma prova sobre o funcional angular. A verificação independente certifica somente as propriedades combinatórias e geométricas declaradas acima.
