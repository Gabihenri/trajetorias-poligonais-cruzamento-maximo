# Retomada científica — auditoria de continuidade (13/12/2026)

## Objetivo
Registrar a conferência do estado científico antes de prosseguir, sem repetir demonstrações concluídas e sem promover verificações parciais a teoremas.

## Resultado da auditoria documental: M8

Na branch `integracao/quarto-publicacoes`, o arquivo `M8/README.md` contém consolidação editorial datada de 12/12/2026 e declara o caso fechado:

\[
A_8=\frac{\sqrt 2}{2},\qquad \text{supremo não atingido}.
\]

O README atribui o fechamento a três blocos independentes: (i) cota superior angular; (ii) família racional admissível que aproxima a cota; (iii) prova geométrica de não atingibilidade. Também esclarece que a auditoria algébrica da família verifica os predicados listados, sem substituir as provas geométricas.

O mesmo README classifica a análise posterior de degenerações, coalescências e ramos-limite como rota exploratória histórica, não como pendência necessária para fechar M8.

### Divergência documental identificada

O arquivo `INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md`, atualizado em 11/12/2026, ainda registra apenas
\[
A_8\leq\frac{\sqrt2}{2}
\]
e afirma que o valor do supremo permanece em aberto. Essa linha está desatualizada em relação à consolidação local de M8 de 12/12/2026.

**Decisão epistemológica:** para M8, preservar a conclusão detalhada do README local como registro posterior, mas manter a divergência explícita até sincronizar formalmente o índice mestre e conferir os três documentos centrais citados. Não reabrir a antiga rota de 20 células/44 desigualdades como se fosse a prova pendente.

## Estado de continuidade M17–M20

O índice mestre registra:
- M17: construção alternativa certificada por intervalos racionais; 680 determinantes, 210 ordenações internas e 62 comparações de extremos. A execução direta do artefato versionado em checkout limpo ainda aparece como ressalva de reprodução.
- M18: construção racional certificada; 816 determinantes, 480 desigualdades escalares internas e 34 condições de extremos. A execução direta do script versionado em ambiente limpo ainda aparece como ressalva.
- M20: construção racional certificada; 1.140 determinantes, 612 desigualdades internas e 38 condições de extremos. A execução direta do script versionado ainda aparece como ressalva.
- M19: a conversa de continuidade mais recente registra auditoria das fórmulas e das contagens (969 triplas e 272 ordenações), mas não execução integral nem certificação por aritmética intervalar. Os artefatos M19 não foram localizados pela busca de arquivos nesta retomada; portanto, não se declara M19 provado ou reprovado.

## Próxima etapa científica

1. Recuperar os caminhos exatos dos documentos e verificadores M19 no repositório.
2. Executar o verificador integral em checkout limpo, registrando versão do Python/dependências, comando, saída e hashes.
3. Converter os testes de sinal relevantes em certificados rigorosos (intervalos racionais ou redução algébrica exata); a contagem de fórmulas, por si só, não certifica admissibilidade.
4. Separar claramente: (a) não anulação de determinantes de triplas; (b) ordenação/interioridade nos segmentos; (c) condições dos suportes extremos; (d) construção geométrica finita.
5. Só então classificar M19 como teorema ou candidato.

Em paralelo, sincronizar o índice mestre com a conclusão posterior de M8, preservando o histórico e sem apagar a rota exploratória anterior.

## Restrições de integração

- Alteração registrada somente na branch `integracao/quarto-publicacoes`.
- Nenhum merge ou alteração em `main`.
- Nenhuma alegação de novidade bibliográfica: a auditoria de literatura permanece uma tarefa separada.
- Não reexecutar M17, M18 ou M20 sem motivo técnico específico; a prioridade é verificar a reprodução direta dos artefatos existentes e localizar M19.
