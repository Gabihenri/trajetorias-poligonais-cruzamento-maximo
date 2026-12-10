# Trajetórias Poligonais de Cruzamento Máximo

Repositório de pesquisa sobre trajetórias poligonais retilíneas com cruzamento próprio entre todos os pares de segmentos não consecutivos.

## Fonte oficial e retomada independente

- [Índice mestre e estado consolidado da pesquisa](INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md) — ponto de entrada obrigatório para qualquer retomada, inclusive por outro pesquisador ou em outra ferramenta.
- [Documento mestre](DOCUMENTO_MESTRE.md)
- [Relatório completo de recuperação e continuidade — 10/12/2026](RELATORIO_RECUPERACAO_CONTINUIDADE_2026-12-10.md)
- [Auditoria e pendências](problemas_abertos/AUDITORIA_E_PENDENCIAS.md)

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
