# Diário de pesquisa — consolidação dos artefatos recuperados

Data: 10/12/2026  
Branch: `integracao/quarto-publicacoes`

## M6 — experimento aleatório de 1.000 trajetórias

Foram conferidas duas cópias do CSV. Ambas têm SHA-256 idêntico:
`7cb63684989253c337503ccf341bd9ab28c3dd3529c6297207132b03a8e0ade2`.

O CSV tem 328.330 bytes, cabeçalho `trial,pair_crossings,distinct_points,vertices,intersections`, 1.000 registros de dados e cinco campos em todos os registros. O CSV ainda não está armazenado no Git; o hash e a estrutura foram documentados em `M6/README.md`.

## M7 — seção simétrica de direções fixas

O ZIP recuperado tem 8.372 bytes e SHA-256:
`311a11f64c3ea7c708565c66ece8b820badca8f44a9d77266df544e8eb38783d`.

O teste estrutural do ZIP não encontrou membro corrompido. O pacote contém:
- `certificados_M7.json` (232.449 bytes);
- `verificar_M7.py` (2.096 bytes);
- `LEIA-ME.txt` (652 bytes).

O verificador original foi executado no diretório de extração, com o JSON no mesmo diretório. Saída:
```text
AUDITORIA EXATA APROVADA
63 testemunhas racionais verificadas
961 certificados de Gordan verificados
1024 assinaturas classificadas sem lacunas
```

O verificador foi versionado no Git, mas o JSON bruto permanece pendente de incorporação; portanto, um clone limpo ainda não consegue reproduzir o teste. O README de M7 explicita essa limitação.

## Decisão de proveniência

Não converter os dados brutos em texto resumido nem declarar preservação completa enquanto os arquivos originais não estiverem no Git. Manter a seção simétrica de M7 separada do lote de 230 certificados com gaps variáveis.

## Próxima etapa

Transferir os dois arquivos originais para os caminhos documentados no repositório, verificar novamente os hashes após o upload e executar o verificador a partir de um clone limpo.
