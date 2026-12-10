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
- [Auditoria e pendências](problemas_abertos/AUDITORIA_E_PENDENCIAS.md)

## Estrutura

- `fundamentos/`: definições, notação e ferramentas geométricas.
- `demonstracoes/`: provas gerais e lemas.
- `M4/`, `M5/`, `M7/`: estudos por número de segmentos.
- `simulacoes/`: experimentos numéricos.
- `problemas_abertos/`: questões não resolvidas e auditorias.
- `diario_de_pesquisa/`: histórico datado das decisões e avanços.

## Regra de integridade científica

Nenhuma fórmula ou conclusão pendente de verificação deve ser promovida a resultado demonstrado. Toda afirmação computacional deve, sempre que possível, vir acompanhada de um verificador independente.
