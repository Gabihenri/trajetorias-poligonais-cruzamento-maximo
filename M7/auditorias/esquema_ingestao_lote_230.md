# Esquema de ingestão e auditoria — lote Gordan 230 (M=7)

Este documento define o formato de entrada para o verificador
`M7/verificadores/verificar_gordan_variaveis_gaps_230.py`. Ele **não afirma que
o arquivo bruto tenha sido recuperado**. O CSV permanece ausente até que a
fonte original seja localizada.

## Arquivo esperado

Caminho reservado:

`M7/dados/certificados_gordan_variaveis_gaps_230.csv`

Colunas obrigatórias:

| Campo | Conteúdo |
|---|---|
| `signature` | 10 sinais `+` ou `-`, na ordem de `KEYS` registrada no relatório técnico |
| `bits` | 5 bits `0` ou `1`, na convenção histórica de orientação |
| `support_rows` | índices de 1 a 50, separados por espaço, em ordem crescente |
| `mu_rational_json` | array JSON com exatamente 50 racionais, como strings (`"0"`, `"1/4"`, `"2/7"`) |

O vetor `mu` precisa satisfazer exatamente:

- todas as entradas não negativas;
- soma das 50 entradas igual a 1;
- suporte igual, posição a posição, ao campo `support_rows`;
- identidade polinomial `mu^T B(d) = 0` nas sete coordenadas, com as 50 linhas e escalas positivas reconstruídas pelo verificador.

Não arredondar pesos, não converter para ponto flutuante e não alterar a ordem das linhas. Preservar o arquivo original recebido separadamente antes de qualquer normalização de formato.

## Auditoria executável

Depois de recuperar o CSV e salvá-lo no caminho acima:

```bash
python M7/verificadores/verificar_gordan_variaveis_gaps_230.py
```

O script verifica 230 chaves únicas, a distribuição declarada de suportes (213 de tamanho 4 e 17 de tamanho 6), as identidades polinomiais exatas e a inclusão das 72 chaves antigas. A comparação usa as chaves `(signature, bits)`; não basta comparar contagens.

## Saídas esperadas — não presumir

Somente se todos os testes passarem e as 72 chaves antigas estiverem contidas no lote novo, o script informa 158 chaves adicionais. Se houver chaves antigas ausentes, a inclusão não será confirmada.

Os 93 sistemas que não constam entre os certificados continuam sem classificação por este método. Ausência de certificado não significa viabilidade.

## Proveniência obrigatória ao recuperar

Registrar junto ao CSV:

1. nome e origem exatos do arquivo original;
2. hash SHA-256 do original e do CSV normalizado;
3. data de recuperação;
4. versão do Python e SymPy;
5. comando executado e saída integral;
6. confirmação de que o arquivo original foi preservado sem edição.

O verificador é uma ferramenta de auditoria de dados fornecidos, não um gerador nem um substituto para o lote perdido.
