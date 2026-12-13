![Diagrama da pesquisa: trajetória poligonal formada por segmentos e retas tangentes, ao lado do gráfico do valor de A_M em função do número de segmentos, distinguindo máximos atingidos e supremos não atingidos.](assets/diagrama-pesquisa-A_M.webp)

# Trajetórias Poligonais de Cruzamento Máximo

**Autor:** Leandro Sabino dos Santos

Pesquisa sobre trajetórias poligonais retilíneas em que todo par de segmentos não consecutivos se cruza propriamente, com cruzamentos distintos, sem concorrência tripla ou sobreposição colinear.

## Resultado principal

Para todo (M\\geq3),
\\[
\\boxed{A_M=\\sin\\left(\\frac{\\pi}{\\lceil M/2\\rceil}\\right).}
\\]
O valor é atingido para (M) ímpar e é um supremo não atingido para (M) par. A demonstração está em [TEOREMA_GERAL_VALOR_EXATO_A_M.md](TEOREMA_GERAL_VALOR_EXATO_A_M.md).

**Ressalvas científicas:** a prova está documentada no repositório; CI executa regressões finitas e não substitui prova analítica nem revisão matemática independente formal. A auditoria bibliográfica é preliminar e não fundamenta alegações de originalidade ou prioridade.

## Publicação

[Site publicado no GitHub Pages](https://gabihenri.github.io/trajetorias-poligonais-cruzamento-maximo/) · [fontes Quarto](publicacoes/README.md).

## Por onde começar

1. [Índice mestre e estado consolidado](INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md).
2. [Documento mestre](DOCUMENTO_MESTRE.md).
3. [Teorema geral](TEOREMA_GERAL_VALOR_EXATO_A_M.md).
4. [Relatório de recuperação e continuidade](RELATORIO_RECUPERACAO_CONTINUIDADE_2026-12-10.md).
5. [Auditoria e pendências](problemas_abertos/AUDITORIA_E_PENDENCIAS.md).

## Onde está o quê

| Tema | Entrada |
|---|---|
| Teorema geral | [Teorema geral](TEOREMA_GERAL_VALOR_EXATO_A_M.md) |
| Documento mestre | [Documento mestre](DOCUMENTO_MESTRE.md) |
| Índice mestre | [Índice mestre](INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md) |
| Casos M4 a M28 | [Índice dos casos](#casos-m4-a-m28) |
| Publicações | [README](publicacoes/README.md) · [índice Quarto](publicacoes/index.qmd) |
| Demonstrações | [demonstracoes/](demonstracoes/README.md) |
| Fundamentos | [fundamentos/](fundamentos/README.md) |
| Bibliografia | [bibliografia/](bibliografia/README.md) |
| Diário de pesquisa | [diario_de_pesquisa/](diario_de_pesquisa/README.md) |
| Resultados | [resultados/](resultados/README.md) |
| Simulações | [simulacoes/](simulacoes/README.md) |
| Verificadores | [verificadores/](verificadores/README.md) |
| Problemas abertos | [problemas_abertos/](problemas_abertos/README.md) · [auditoria](problemas_abertos/AUDITORIA_E_PENDENCIAS.md) |
| Construções M3–M30 | [M3_M30_construcoes_maximas/](M3_M30_construcoes_maximas/README.md) |
| Construções combinatórias M7–M8 | [M7_M8_cruzamentos_maximos/](M7_M8_cruzamentos_maximos/README.md) |
| Experimento M6 (1.000 trajetórias) | [M6_experimento_1000/](M6_experimento_1000/README.md) |

## Casos M4 a M28

Os valores abaixo decorrem do teorema geral. Os documentos locais registram demonstrações específicas, construções, auditorias ou histórico; o [índice mestre](INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md) delimita o escopo dos artefatos.

| Caso | Resultado angular | Entrada |
|---|---|---|
| M4 | (A_4=1), supremo não atingido | [prova](M4/demonstracao_A4_familia_e_supremo.md) · [README](M4/README.md) |
| M5 | (A_5=\\sqrt3/2), atingido | [prova](M5/demonstracao_A5_construcao_exata.md) · [README](M5/README.md) |
| M6 | (A_6=\\sqrt3/2), supremo não atingido | [prova](M6/prova_A6_raiz3_sobre_2_por_transformacao_linear.md) · [README](M6/README.md) |
| M7 | (A_7=\\sqrt2/2), atingido | [README](M7/README.md) |
| M8 | (A_8=\\sqrt2/2), supremo não atingido | [README](M8/README.md) |
| M9 | (A_9=\\sin(\\pi/5)), atingido | [prova](M9/demonstracao_A9_sin36_atingido.md) · [README](M9/README.md) |
| M10 | (A_{10}=\\sin(\\pi/5)), supremo não atingido | [README](M10/README.md) |
| M11 | (A_{11}=1/2), atingido | [README](M11/README.md) |
| M12 | (A_{12}=1/2), supremo não atingido | [README](M12/README.md) |
| M13 | (A_{13}=\\sin(\\pi/7)), atingido | [README](M13/README.md) |
| M14 | (A_{14}=\\sin(\\pi/7)), supremo não atingido | [README](M14/README.md) |
| M15 | (A_{15}=\\sin(\\pi/8)), atingido | [README](M15/README.md) |
| M16 | (A_{16}=\\sin(\\pi/8)), supremo não atingido | [README](M16/README.md) |
| M17 | (A_{17}=\\sin(\\pi/9)), atingido | [README](M17/README.md) |
| M18 | (A_{18}=\\sin(\\pi/9)), supremo não atingido | [README](M18/README.md) |
| M19 | (A_{19}=\\sin(\\pi/10)), atingido | [README](M19/README.md) |
| M20 | (A_{20}=\\sin(\\pi/10)), supremo não atingido | [README](M20/README.md) |
| M21 | (A_{21}=\\sin(\\pi/11)), atingido | [README](M21/README.md) |
| M22 | (A_{22}=\\sin(\\pi/11)), supremo não atingido | [README](M22/README.md) |
| M23 | (A_{23}=\\sin(\\pi/12)), atingido | [README](M23/README.md) |
| M24 | (A_{24}=\\sin(\\pi/12)), supremo não atingido | [README](M24/README.md) |
| M25 | (A_{25}=\\sin(\\pi/13)), atingido | [README](M25/README.md) |
| M26 | (A_{26}=\\sin(\\pi/13)), supremo não atingido | [README](M26/README.md) |
| M27 | (A_{27}=\\sin(\\pi/14)), atingido | [README](M27/README.md) |
| M28 | (A_{28}=\\sin(\\pi/14)), supremo não atingido | [README](M28/README.md) |

## Integridade e reprodução

- [Licença dos documentos](LICENSE) · [licença do código](LICENSE-CODE) · [CITATION.cff](CITATION.cff).
- [Auditoria bibliográfica preliminar](bibliografia/auditoria_preliminar_thrackles_e_crossing_angle_resolution_2026-12-13.md).
- Leia os índices locais antes de executar scripts; registre ambiente, comando, saída e commit.
- Não confunda prova analítica, certificado computacional, experimento, conjectura e problema aberto. Preserve o histórico e registre correções em novos commits.
