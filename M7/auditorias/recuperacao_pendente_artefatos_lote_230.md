# Recuperação pendente — lote de 230 certificados de Gordan (M=7)

Data da auditoria: 10/12/2026.

## O que foi recuperado

O registro técnico existente `M7/auditorias/certificados_gordan_variaveis_gaps_lote_230.md` descreve o lote de 230 candidatos racionalizados e suas identidades polinomiais verificadas simbolicamente. O resultado comunicado é: 230 certificados válidos; 213 com suporte 4; 17 com suporte 6; 93 dos 323 sistemas não certificados por esse procedimento.

O lote anterior de 72 está integralmente no repositório:
- `M7/certificados_gordan_universais_gaps_72.csv`;
- `M7/verificadores/verificar_gordan_universais_gaps_72.py`;
- `M7/auditorias/certificados_gordan_universais_gaps_72.md`.

O CSV antigo tem as colunas `signature,bits,support_rows`; contém 72 chaves assinatura–orientação, cada uma com suporte e pesos iguais (1/4). O verificador antigo reconstrói as 50 linhas, aplica escalas polinomiais positivas e confere 504 identidades exatas.

## O que não foi localizado

A busca na Biblioteca e na branch `integracao/quarto-publicacoes` não encontrou o conteúdo bruto do lote 230 nem o arquivo ZIP anteriormente mencionado como `auditoria_M7_M7.zip`. Especificamente, ainda não foram recuperados:

1. CSV/JSON integral dos 230 vetores duais racionais, com as chaves (assinatura, bits), pesos e suportes;
2. script gerador ou exportador do lote;
3. verificador independente específico dos 230;
4. relatório de execução e hashes dos arquivos de entrada/saída;
5. o ZIP original mencionado em registros anteriores.

O repositório contém o relatório descritivo do lote, mas isso não substitui os dados brutos nem permite reconstituir os pesos ausentes.

## Comparação 230 versus 72

A comparação formal não pode ser executada sem o CSV/JSON do lote 230. O CSV de 72 foi inspecionado e sua chave é `(signature,bits)). Quando o lote bruto for recuperado, a comparação deve:
- validar unicidade das 230 chaves;
- verificar se todas as 72 chaves antigas pertencem ao conjunto de 230;
- calcular a diferença de conjuntos nos dois sentidos;
- comparar pesos e suportes, não apenas as chaves;
- reexecutar as 230 identidades polinomiais em ambiente independente.

Até essa execução, a alegação de que o lote 230 contém os 72 anteriores e, portanto, acrescenta 158 casos permanece **não auditada**.

## Limites epistemológicos preservados

- Os 93 casos restantes não estão classificados como viáveis.
- A ausência do arquivo bruto não invalida o relatório histórico, mas impede a reprodução independente do lote.
- Não gerar certificados substitutos a partir do resumo, nem preencher pesos por inferência.
- Preservar intactos o CSV e o verificador anteriores de 72 certificados.

## Próximo passo técnico

Recuperar o arquivo original de dados/ZIP da conversa ou do ambiente em que a execução foi realizada. Depois, incorporar os arquivos sem sobrescrever os artefatos de 72, calcular hashes e executar o comparador e o verificador independente.


## Atualização de recuperação — 10/12/2026, etapa seguinte

Foi feita nova varredura da Biblioteca persistente, incluindo listagem recursiva de arquivos e busca por nomes/conteúdo associados a M7, certificados, Gordan, auditoria e gaps. Foram recuperados outros artefatos de otimização M7/M8, mas **nenhum deles é o lote de 230 certificados de Gordan com gaps variáveis**.

Em particular, o arquivo `relatorio_otimizacao_M7_M8.json` (5.908 bytes) contém duas trajetórias inteiras de busca local, uma para M7 e outra para M8. Essas trajetórias foram auditadas separadamente com interseções calculadas em `fractions.Fraction`:
- M7: os 15 pares não consecutivos cruzam propriamente e os 15 pontos são distintos;
- M8: os 21 pares não consecutivos cruzam propriamente e os 21 pontos são distintos.

Esse resultado combinatório foi documentado em `M7_M8_cruzamentos_maximos/` com verificador independente. **Não é certificado de Gordan, não trata gaps variáveis e não substitui o lote de 230.** A separação explícita foi registrada para impedir mistura de artefatos com nomes/escopos próximos.

O arquivo bruto de 230 continua não localizado. A comparação formal com as 72 chaves permanece bloqueada; a contagem de 158 adicionais continua não confirmada. Não houve reconstrução inferida de pesos nem geração de certificados substitutos.


## Preparação de auditoria — 11/12/2026

Sem alterar os 72 certificados já publicados e sem fabricar dados ausentes, foi
preparada a infraestrutura para receber o arquivo original:

- `M7/verificadores/verificar_gordan_variaveis_gaps_230.py`: verificador exato
  que reconstrói as 50 linhas, valida os vetores racionais e as identidades
  polinomiais, confere a distribuição dos suportes e compara as chaves com o
  lote antigo de 72;
- `M7/auditorias/esquema_ingestao_lote_230.md`: esquema explícito do CSV,
  convenção de preservação da fonte e protocolo de proveniência.

O verificador espera `M7/dados/certificados_gordan_variaveis_gaps_230.csv`,
com as colunas `signature,bits,support_rows,mu_rational_json`. Esse arquivo
**ainda não foi recuperado**. Portanto, o verificador não foi adicionado ao CI
e nenhuma contagem de 230/158 foi revalidada nesta etapa. A infraestrutura está
preparada, mas a auditoria matemática dos 230 continua bloqueada até a chegada
dos pesos racionais originais.
