# Experimento M6 — 1.000 trajetórias (recuperação do arquivo original)

## Proveniência e recuperação

Os três artefatos foram localizados na Biblioteca do ChatGPT, com data de criação em 06/12/2026. O código e o relatório JSON foram recuperados e versionados neste diretório. O CSV bruto completo foi localizado e materializado para auditoria local, mas sua cópia integral para o Git ainda está pendente: a leitura textual intermediária do serviço de arquivos devolveu conteúdo incompleto (666 linhas), enquanto o arquivo bruto materializado contém 1.001 linhas e 328.330 bytes. Para evitar publicar uma tabela truncada, este commit registra o SHA-256 do original e não substitui o CSV por uma cópia parcial.

- Código: `M6/experimentos/experimento_cruzamentos_M6.py`
- Relatório: `M6/experimentos/relatorio_M6_1000.json`
- CSV original na Biblioteca: `resultados_M6_1000_trajetorias.csv`
- Tamanho do CSV: 328.330 bytes; 1.000 registros mais cabeçalho.
- SHA-256 do CSV: `7cb63684989253c337503ccf341bd9ab28c3dd3529c6297207132b03a8e0ade2`
- SHA-256 do código original: `b7caa5feece9d8c9e0eea23629c57df6afac82e4818f3173668679a6d47e518d`
- SHA-256 do relatório original: `e550ab2091dff1ff137dbee79868733a3d95386ed829411cc26a2633708d394d`

## Parâmetros

- Segmentos: 6 (7 vértices).
- Tentativas: 1.000.
- Semente: `20261206`.
- Coordenadas inteiras independentes em ([-1000,1000]).
- Gerador: `random.Random(seed)`, com rejeição apenas de vértices consecutivos idênticos.
- Cruzamento próprio: teste exato de orientações com produtos estritamente negativos.
- Interseções: coordenadas racionais via `fractions.Fraction`.
- Pares examinados: somente segmentos não consecutivos.
- Limite combinatório de pares: ((6-1)(6-2)/2=10).

## Resultado reproduzido do relatório original

A tentativa 912 foi a primeira que atingiu o maior número observado:

```text
P0=(-902,111)
P1=(937,-416)
P2=(-653,582)
P3=(-152,-424)
P4=(-343,990)
P5=(-929,-387)
P6=(-207,757)
```

Ela obteve 10 cruzamentos próprios e 10 pontos distintos. O relatório registra média de 2,37 cruzamentos por trajetória e 100% do limite combinatório atingido no melhor caso.

A reconstrução independente da tabela CSV materializada confirmou: 1.000 linhas de dados, máximo 10 cruzamentos e exatamente uma trajetória com 10 cruzamentos (tentativa 912).

**Cuidado interpretativo:** o experimento maximiza a quantidade de pares que cruzam, não o funcional angular (a(P)). Para a tentativa 912, o menor seno angular entre os pares não consecutivos é aproximadamente (0,6421138102830419), no par ((S_4,S_6)). Portanto, não é evidência de ótimo para (A_6).

## Reprodução

Na raiz do repositório:

```bash
python M6/experimentos/experimento_cruzamentos_M6.py --segments 6 --trials 1000 --seed 20261206 --low -1000 --high 1000 --csv resultados_M6_1000_trajetorias.csv --json relatorio_M6_1000.json
```

O tempo de execução pode variar; o conteúdo determinístico depende da versão do Python e do gerador pseudoaleatório compatível. A busca aleatória não prova otimalidade angular nem classificação geométrica global.

## Pendências de integridade

- [ ] Incorporar ao Git o CSV bruto completo, preservando o SHA-256 acima.
- [ ] Recuperar a origem do candidato angular separado (a(P)\approx0,86598), com coordenadas sem arredondamento e seus parâmetros de interseção.
- [ ] Não confundir esse candidato angular com a tentativa 912 do experimento de cruzamentos.
