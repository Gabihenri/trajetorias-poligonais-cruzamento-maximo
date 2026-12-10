# Trajetórias Poligonais de Cruzamento Máximo

Repositório de pesquisa sobre trajetórias poligonais reticulíneas com cruzamento próprio entre todos os pares de segmentos não consecutivos.

## Objetivo

Estudar, para uma trajetória com (M) segmentos, o maior valor possível do menor seno do ângulo entre direções de segmentos não consecutivos, sob condições geométricas de admissibilidade.

A documentação separa:
- **Resultados demonstrados:** acompanhados de argumentos matemáticos completos.
- **Resultados computacionais:** acompanhados de código, dados e certificados verificáveis.
- **Conjecturas e problemas abertos:** não tratados como teoremas.

## Documento central

- [Documento mestre](DOCUMENTO_MESTRE.md)
- [Relatório completo de recuperação e continuidade — 10/12/2026](RELATORIO_RECUPERACAO_CONTINUIDADE_2026-12-10.md)
- [Auditoria e pendências](problemas_abertos/AUDITORIA_E_PENDENCIAS.md)

## Estrutura

- `fundamentos/`: definições, notação e ferramentas geométricas.
- `demonstracoes/`: provas gerais e lemas.
- `M4/`, `M5/`, `M7/`: estudos por número de segmentos.
- `simulacoes/`: experimentos numéricos.
- `problemas_abertos/`: questões não resolvidas e auditorias.
- `diario_de_pesquisa/`: histórico datado das decisões e avanços.

## Política obrigatória de documentação das demonstrações

Toda demonstração matemática deve ser salva no repositório, no diretório temático correspondente. Não basta registrar apenas o resultado final. Cada arquivo de prova deve preservar: enunciado; hipóteses e definições; estratégia; lemas; desenvolvimento algébrico ou geométrico linha a linha; justificativas de cada implicação; casos-limite; dependências de resultados anteriores; conclusão; e status de revisão.

Código, dados e certificados computacionais devem ficar em diretórios próprios e ser vinculados à demonstração correspondente. Diferenciar explicitamente: (i) prova matemática concluída e auditada; (ii) derivação simbólica conferida na sessão; (iii) script salvo, mas ainda não executado; (iv) teste efetivamente executado, com saída registrada; (v) conjectura ou questão em aberto.

Nenhuma etapa intermediária deve ser descartada quando uma versão posterior for corrigida. Registrar a correção e manter o histórico no Git.

## Regra de integridade científica

Nenhuma fórmula ou conclusão pendente de verificação deve ser promovida a resultado demonstrado. Toda afirmação computacional deve, sempre que possível, vir acompanhada de um verificador independente.


## Auditorias matemáticas recentes

- [Auditoria da fórmula geral para A_M](demonstracoes/auditoria_formula_geral_AM.md): separa o limite superior já justificável das lacunas na admissibilidade da construção e na não atingibilidade para M par.
- [Registro técnico do lote de 230 certificados universais com gaps variáveis em M=7](M7/auditorias/certificados_gordan_variaveis_gaps_lote_230.md): resultado algébrico documentado, com artefatos de reprodução ainda pendentes.


## Estudos M4–M6 com documentação técnica

- M4: [demonstração completa de A4](M4/demonstracao_A4_familia_e_supremo.md) e [verificador simbólico](M4/verificadores/verificar_A4.py).
- M5: [construção exata atingente de A5](M5/demonstracao_A5_construcao_exata.md) e [verificador simbólico](M5/verificadores/verificar_A5.py).
- M6: [índice e estado dos estudos](M6/README.md), [experimento de 1.000 trajetórias](M6/experimento_1000_trajetorias_2026-12-06.md) e [auditoria do candidato 0.86598](M6/auditoria_candidato_086598.md).
