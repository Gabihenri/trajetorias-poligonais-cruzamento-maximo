# Caso M=7

**Estado atual: investigação em andamento; o valor global de \(A_7\) ainda não está estabelecido como teorema.** A expressão \(\sqrt2/2\) aparece como limite-alvo na análise e como valor conjecturado em registros anteriores, mas a cobertura de todos os tipos de ordem e a demonstração global de atingimento ainda não foram concluídas. Portanto, este README não afirma \(A_7=\sqrt2/2\).

## Atingibilidade de A7 — testemunha algébrica exata

Foi construída uma trajetória admissível com direções (0°, 11,25°, 45°, 67,5°, 90°, 112,5°, 135°). Para os 15 pares não consecutivos, os 30 parâmetros de interseção satisfazem exatamente 1/1000 < u < 999/1000. Os 35 determinantes de triplas de retas são não nulos (15 positivos e 20 negativos), garantindo ausência de concorrência tripla e distinção dos cruzamentos. O verificador simbólico passou localmente: verificadores/verificar_atingibilidade_A7.py.

Demonstração: [atingibilidade_A7_testemunha_algebrica_exata.md](demonstracoes/atingibilidade_A7_testemunha_algebrica_exata.md). A execução local do verificador confirmou as 30 desigualdades, os 35 determinantes e a não degenerescência. Ainda falta registrar a execução em CI.

Linhas de investigação:
- determinantes de concorrência;
- identidades de Plücker;
- seção simétrica com direções \(\theta_i=(i-1)\pi/8\);
- enumeração exata de sinais e certificados de inviabilidade;
- classificação global de tipos de ordem.

A seção simétrica foi registrada com 126 assinaturas/componentes, mas a exaustividade global não está demonstrada. Ver [auditoria e pendências](../problemas_abertos/AUDITORIA_E_PENDENCIAS.md).

## Normalização geral por tipos de ordem

A investigação algébrica na normalização \(0<p<1<q<r<s<v\) chegou a uma classificação completa dos padrões de sinais dos 35 determinantes: 15 implicações necessárias deixam 63 assinaturas, e cada uma possui testemunha racional exata. As testemunhas estão em [63_assinaturas_racionais.csv](63_assinaturas_racionais.csv); o filtro reproduzível está em [reconstruir_regras_sinais_externos.py](verificadores/reconstruir_regras_sinais_externos.py).

Isso ainda não classifica componentes globais nem substitui a auditoria das condições de interioridade e da cobertura de todos os tipos de ordem.

## Interioridade geométrica das 63 testemunhas

A dualidade Q_i=(t_i,z_i) ↔ L_i: y=t_i x-z_i permite testar diretamente se cada cruzamento não consecutivo cai dentro dos segmentos finitos. Para cada segmento interno i=2,...,6 foram verificadas as quatro interseções com retas não adjacentes: 20 condições estritas por testemunha, 1.260 no total. Foi também verificado que, em cada reta extrema L_1 e L_7, os cinco cruzamentos obrigatórios ficam no mesmo semieixo a partir do vértice prescrito: 10 condições por testemunha, 630 no total. As 1.890 desigualdades foram conferidas por aritmética racional exata, e as 63 testemunhas passaram. O verificador ampliado está em verificadores/verificar_interioridade_63.py e a demonstração em demonstracoes/interioridade_geometrica_63_testemunhas.md. Os dois extremos livres podem, assim, ser escolhidos simultaneamente. As 63 testemunhas são geometricamente realizáveis. Isso não prova exaustividade global nem que existam 63 componentes conexas.

**Reprodutibilidade confirmada em CI — 11/12/2026:** o workflow `Validar publicacoes Quarto` executou com sucesso, em checkout do GitHub Actions, `verificar_63_testemunhas.py`, `verificar_interioridade_63.py` e `enumerar_padroes_sinais_ordens.py`, além da auditoria de M6. Execução registrada no run [48827472520](https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/48827472520). Isso confirma a execução dos verificadores versionados; não amplia o escopo lógico dos resultados nem constitui classificação global de M7.

## Certificados universais com gaps variáveis — 10/12/2026

Foi registrado o lote local de 230 certificados racionais para sistemas de 50 desigualdades (40 de interioridade e 10 de determinantes externos), com inclinações parametrizadas por seis gaps positivos. As 230 identidades polinomiais foram comunicadas como verificadas simbolicamente de forma exata; 213 certificados têm suporte 4 e 17 têm suporte 6. Restam 93 dos 323 pares originalmente triados sem certificado por esse procedimento.

Ver [registro técnico detalhado do lote de 230](auditorias/certificados_gordan_variaveis_gaps_lote_230.md). Atenção: o CSV e o verificador completos do lote ainda precisam ser incorporados. A inclusão dos 72 certificados antigos no lote de 230 ainda precisa de comparação formal das chaves; portanto, a contagem de 158 novos não está confirmada neste registro.


## Auditoria de recuperação do lote de 230 certificados

A recuperação dos artefatos brutos ainda está pendente. O relatório de recuperação em [recuperacao_pendente_artefatos_lote_230.md](auditorias/recuperacao_pendente_artefatos_lote_230.md) discrimina o que foi encontrado, o que falta e o procedimento necessário para comparar o lote com os 72 certificados já versionados. Não se devem inferir os 158 casos adicionais nem classificar os 93 sem certificado como viáveis.


## Auditoria complementar das condições extremas — 11/12/2026

A verificação das 63 testemunhas foi ampliada para incluir as duas retas extremas. Uma avaliação exata com inteiros racionais confirmou, em todas as linhas do CSV, que os cinco cruzamentos exigidos em L1 estão no mesmo semieixo a partir de L1∩L2 e que os cinco cruzamentos exigidos em L7 estão no mesmo semieixo a partir de L7∩L6. Resultado: 63/63 testemunhas aprovadas nas 10 condições extremas adicionais (630 desigualdades), além das 1.260 condições internas já registradas. O script reproduzível foi atualizado e sua execução foi confirmada em CI, em checkout limpo do GitHub Actions (run 48827472520).

## Consolidação da auditoria de certificados — 11/12/2026

A auditoria do repositório confirmou que existem dois conjuntos com escopos diferentes, que não devem ser somados sem comparação de chaves:

1. **323 certificados para inclinações fixas**: o registro descreve sistemas em t=(0,1,2,3,4,5,6). Cada certificado exclui somente o sistema correspondente nessa configuração fixa. O script de extração está versionado, mas o JSON de saída certificados_gordan_fixos_323.json não está versionado no diretório M7.
2. **72 certificados universais para gaps positivos**: CSV e verificador estão versionados. O verificador reconstrói as 50 linhas e confere 504 identidades polinomiais exatas. Este conjunto prova inviabilidade universal para seus 72 pares assinatura–orientação.
3. **Lote relatado de 230 certificados universais**: há relatório descritivo, mas não foram localizados CSV/JSON bruto, pesos racionais, script específico ou verificador. A comparação de chaves entre 230 e 72 permanece bloqueada. Portanto, não se afirma que os 72 estejam contidos nos 230 nem que existam 158 novos casos auditados.

A ausência de certificado para os demais casos não prova viabilidade. Tampouco se deve confundir os 69 sistemas viáveis numericamente no estudo de inclinações fixas com testemunhas válidas para todos os gaps.

### Integração contínua dos 72 certificados universais

O workflow Validar publicacoes Quarto passou a executar também M7/verificadores/verificar_gordan_universais_gaps_72.py. A execução do novo commit está registrada em [run 48828813287](https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/48828813287); consultar o estado final antes de declarar a validação concluída.

### Próximo critério de avanço

A prioridade não é produzir mais certificados por busca numérica. É recuperar os artefatos brutos do lote de 230 e executar um verificador independente que:
- valide não negatividade e normalização dos pesos;
- reconstrua as 50 linhas e as escalas polinomiais positivas;
- confira as sete identidades polinomiais por certificado;
- compare as 230 chaves com as 72 chaves publicadas;
- produza a diferença exata dos conjuntos e hashes dos arquivos.

Até lá, a conclusão universal documentada e reproduzível permanece restrita aos 72 certificados publicados.
## Cruzamento entre certificados universais e testemunhas

A involução combinada envia `E_ijk` a `E_(8-k,8-j,8-i)` sem trocar sinal e os bits a `1-reverse(bits)`. Os 72 pares assinatura–orientação são fechados sob essa ação e correspondem a 18 órbitas de assinaturas dentro das 65 órbitas sem testemunha. A involução troca simultaneamente a assinatura e os cinco bits. Cada órbita de assinatura contém duas assinaturas e, portanto, 32 classes combinadas de assinatura–orientação. No total são 576 classes: 36 cobertas pelos 72 registros certificados e 540 ainda sem cobertura. A contagem anterior de 288/252 estava incorreta e foi corrigida na auditoria. O mapa integral está versionado em [mapa_orientacoes_certificadas72.csv](dados/mapa_orientacoes_certificadas72.csv). Ver [auditoria da ação de simetria](auditorias/intersecao_certificados72_testemunhas67.md) e [verificadores](verificadores/auditar_simetria_certificados72.py; verificadores/mapear_orientacoes_certificadas72.py).
