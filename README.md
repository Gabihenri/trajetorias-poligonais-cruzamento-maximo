# Trajetórias Poligonais de Cruzamento Máximo

Repositório de pesquisa sobre trajetórias poligonais retilíneas com cruzamento próprio entre todos os pares de segmentos não consecutivos.

## Fonte oficial e retomada independente

- [Índice mestre e estado consolidado da pesquisa](INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md) — ponto de entrada obrigatório para qualquer retomada, inclusive por outro pesquisador ou em outra ferramenta.
- [Documento mestre](DOCUMENTO_MESTRE.md)
- [Relatório completo de recuperação e continuidade — 10/12/2026](RELATORIO_RECUPERACAO_CONTINUIDADE_2026-12-10.md)
- [Auditoria e pendências](problemas_abertos/AUDITORIA_E_PENDENCIAS.md)

## Resultado angular geral demonstrado

Para toda trajetória admissível com \(M\geq3\) segmentos,
\[
A_M=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right).
\]
O máximo é atingido se M é ímpar; se M é par, o valor é um supremo não atingido. A demonstração analítica completa está em [TEOREMA_GERAL_VALOR_EXATO_A_M.md](TEOREMA_GERAL_VALOR_EXATO_A_M.md). O [índice mestre](INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md) consolida os casos e as limitações dos resultados. O [resumo final para compartilhamento](publicacoes/artigos/estado-da-pesquisa.qmd) apresenta a formulação, o resultado, o caso M8 e as ressalvas editoriais; o [índice de publicações](publicacoes/index.qmd) organiza os materiais Quarto.

**Estado editorial:** a prova está documentada no repositório, mas ainda não passou por revisão matemática independente formal. A auditoria bibliográfica disponível é preliminar e não permite reivindicar originalidade ou prioridade. A CI executa regressões computacionais finitas; não substitui a prova analítica nem revisão independente.

## Site de publicação científica

O site Quarto reúne o manuscrito, a demonstração geral, a documentação detalhada de M8, o índice por casos, a apresentação e os diagramas vetoriais. Endereço planejado: https://gabihenri.github.io/trajetorias-poligonais-cruzamento-maximo/ . A publicação aberta depende de tornar o repositório público e concluir o primeiro deploy do GitHub Pages.

## Objetivo

Estudar, para uma trajetória com M segmentos, o maior valor possível do menor seno do ângulo entre direções de segmentos não consecutivos, sob condições geométricas de admissibilidade.

A documentação separa:
- **Resultados demonstrados:** acompanhados de argumentos matemáticos completos.
- **Resultados computacionais:** acompanhados de código, dados e certificados verificáveis.
- **Conjecturas e problemas abertos:** não tratados como teoremas.

## Estrutura

- `fundamentos/`: definições, notação e ferramentas geométricas.
- `demonstracoes/`: provas gerais e lemas.
- `M4/`, `M5/`, `M6/`, `M7/`: estudos por número de segmentos.
- `simulacoes/`: experimentos numéricos.
- `problemas_abertos/`: questões não resolvidas e auditorias.
- `diario_de_pesquisa/`: histórico datado das decisões e avanços.

## Política de documentação

Toda demonstração deve preservar enunciado, hipóteses, definições, estratégia, lemas, desenvolvimento passo a passo, justificativas, casos-limite, dependências, conclusão e status de revisão.

Código, dados e certificados ficam em diretórios próprios e vinculados à demonstração. Diferenciar: (i) prova concluída e auditada; (ii) derivação simbólica; (iii) script não executado; (iv) teste executado com saída registrada; (v) conjectura ou questão aberta.

Nenhuma etapa intermediária deve ser descartada quando uma versão posterior for corrigida. Registrar a correção e manter o histórico no Git.

## Integridade científica

Nenhuma fórmula ou conclusão pendente de verificação deve ser promovida a resultado demonstrado. Toda afirmação computacional deve, sempre que possível, vir acompanhada de verificador independente.

## Auditorias matemáticas recentes

- [Auditoria da fórmula geral para A_M](demonstracoes/auditoria_formula_geral_AM.md).
- [Lote de 230 certificados universais com gaps variáveis em M=7](M7/auditorias/certificados_gordan_variaveis_gaps_lote_230.md) — artefatos de reprodução ainda pendentes.
- [Auditoria da seção simétrica de direções fixas em M=7](M7/auditorias/secao_simetrica_direcoes_fixas/README.md).

## Estudos M4–M6

- M4: [demonstração de A4](M4/demonstracao_A4_familia_e_supremo.md) e [verificador](M4/verificadores/verificar_A4.py).
- M5: [construção exata de A5](M5/demonstracao_A5_construcao_exata.md) e [verificador](M5/verificadores/verificar_A5.py).
- M6: [índice e estado](M6/README.md), [experimento de 1.000 trajetórias](M6/experimento_1000_trajetorias_2026-12-06.md) e [auditoria do candidato 0.86598](M6/auditoria_candidato_086598.md).
