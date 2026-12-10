# Relatório de recuperação e continuidade da pesquisa
## Trajetórias Poligonais de Cruzamento Máximo — 10/12/2026

> **Finalidade.** Este documento consolida informações recuperadas do repositório, de registros técnicos e dos arquivos localizados na Biblioteca do ChatGPT. É um índice de continuidade e proveniência, não uma substituição das demonstrações específicas. Não promove resultados incompletos a teoremas.

## 1. Escopo matemático

Estuda-se uma trajetória poligonal retilínea
\[
P_0\to P_1\to\cdots\to P_M,
\qquad S_i=P_{i-1}P_i,
\]
com segmentos não degenerados. A admissibilidade exige que todo par não consecutivo (\(|i-j|\ge2\)) se cruze propriamente no interior dos dois segmentos, que os pontos de cruzamento sejam distintos, que não haja concorrência de três ou mais segmentos e que não haja sobreposição colinear.

O número de pares não consecutivos é
\[
Q(M)=\binom M2-(M-1)=\frac{(M-1)(M-2)}2.
\]
O funcional angular é
\[
a(P)=\min_{|i-j|\ge2}|\sin(\theta_i-\theta_j)|,
\qquad A_M=\sup_{P\in\mathcal C_M}a(P),
\]
com direções consideradas módulo \(\pi\).

A pesquisa também contempla: construções admissíveis, coordenadas racionais/inteiras, comprimento total mínimo, separação entre cruzamentos, estabilidade, complexidade das coordenadas, classificação de sinais/determinantes e número de componentes do espaço de realizações.

## 2. Resultado geral registrado e seu estado de auditoria

O Documento Mestre registra a fórmula
\[
A_M=\sin\!\left(\frac{\pi}{\lceil M/2\rceil}\right),\quad M\ge3,
\]
com máximo atingido para M ímpar e supremo não atingido para M par.

### 2.1 Limite superior

A prova do limite superior está essencialmente completa: os segmentos ímpares \(S_1,S_3,S_5,\ldots\) são dois a dois não consecutivos e, portanto, suas direções são distintas módulo \(\pi\). Com \(n=\lceil M/2\rceil\) direções no círculo de comprimento angular \(\pi\), algum intervalo circular entre direções consecutivas tem comprimento no máximo \(\pi/n\). Daí
\[
a(P)\le\sin(\pi/n).
\]
A redação final deve explicitar a passagem para o menor ângulo não orientado e a monotonicidade do seno em \([0,\pi/2]\).

### 2.2 Construção tangencial

O Documento Mestre registra a família de retas
\[
L_i:-\sin\theta_i\,x+\cos\theta_i\,y=(-1)^i,
\]
com parametrização e fórmulas para parâmetros de interseção. A interpretação como tangentes à circunferência unitária explica a ausência de concorrência tripla de retas tangentes distintas.

**Lacuna formal importante:** a auditoria de 10/12/2026 concluiu que o texto ainda não demonstra, em todos os casos, a ordenação estrita dos cruzamentos obrigatórios nos segmentos finitos, a escolha dos extremos da trajetória, a lista completa de sinais/paridades nem a não atingibilidade no caso par. Portanto, a fórmula permanece como **resultado geral registrado, cuja prova completa ainda precisa ser consolidada e auditada**. Não apagá-la nem tratá-la como integralmente demonstrada apenas com base no Documento Mestre.

Referência interna: `demonstracoes/auditoria_formula_geral_AM.md`.

## 3. Casos particulares recuperados

### M=4 — resultado demonstrado em arquivo autocontido

\[
A_4=1,
\]
e o supremo não é atingido. A família é
\[
\begin{aligned}
P_0&=(2,-2d),&P_1&=(0,0),&P_2&=(1,d),\\
P_3&=(1,-3d),&P_4&=(1-d^2,3d),&0<d<1/3.
\end{aligned}
\]
O arquivo `M4/demonstracao_A4_familia_e_supremo.md` verifica os três pares não consecutivos, os parâmetros interiores, a distinção dos cruzamentos, os três senos e a impossibilidade de atingir 1. Há verificador SymPy em `M4/verificadores/verificar_A4.py`; a execução em checkout limpo ainda deve ser registrada.

### M=5 — construção exata recuperada; corrigir versões narrativas anteriores

O arquivo `M5/demonstracao_A5_construcao_exata.md` apresenta seis vértices exatos em \(\mathbb Q(\sqrt3)\):
\[
\begin{aligned}
P_0&=(2,-1),\\
P_1&=(-2-\sqrt3,-1),\\
P_2&=(1+\sqrt3,1+\sqrt3),\\
P_3&=(-1,-2-\sqrt3),\\
P_4&=(-1,2+\sqrt3),\\
P_5&=(1+\sqrt3/2,1/2-\sqrt3).
\end{aligned}
\]
As direções módulo \(180^\circ\) são
\[
0^\circ,30^\circ,60^\circ,90^\circ,120^\circ.
\]
O arquivo lista os seis pares não consecutivos, seus parâmetros exatos, os seis pontos de cruzamento distintos e os senos, concluindo
\[
A_5=\sqrt3/2
\]
com máximo atingido, usando o limite superior geral.

**Errata de continuidade:** em uma resposta recente deste chat foi apresentada outra lista de direções (\(0^\circ,15^\circ,60^\circ,110^\circ,120^\circ\)) e parâmetros decimais. Essa lista não corresponde à construção exata versionada em M5 e não deve substituir os dados do arquivo. A fonte primária atual para M5 é o arquivo de demonstração e seu verificador `M5/verificadores/verificar_A5.py`.

### M=6 — duas linhas de trabalho diferentes; ótimo ainda em aberto

**A. Experimento de 1.000 trajetórias inteiras (06/12/2026).**  
Parâmetros recuperados: seis segmentos, 1.000 tentativas, semente `20261206`, coordenadas inteiras independentes em [-1000,1000], gerador `random.Random(seed)`, rejeição de vértices consecutivos idênticos. Os dez pares elegíveis foram examinados com teste exato de orientações e interseções racionais.

Distribuição registrada:
| Cruzamentos próprios | Quantidade |
|---:|---:|
| 0 | 132 |
| 1 | 232 |
| 2 | 224 |
| 3 | 182 |
| 4 | 107 |
| 5 | 58 |
| 6 | 44 |
| 7 | 11 |
| 8 | 6 |
| 9 | 3 |
| 10 | 1 |
| **Total** | **1.000** |

A média registrada é 2,37 cruzamentos. A tentativa 912 realiza os dez cruzamentos:
\[
\begin{aligned}
P_0&=(-902,111),&P_1&=(937,-416),&P_2&=(-653,582),\\
P_3&=(-152,-424),&P_4&=(-343,990),&P_5&=(-929,-387),\\
P_6&=(-207,757).
\end{aligned}
\]
Os vinte parâmetros de interseção e os dez pontos racionais estão listados em `M6/experimento_1000_trajetorias_2026-12-06.md`. Para essa trajetória,
\[
a(P)\approx0.6421138102830419,
\]
com mínimo no par (S4,S6). O experimento trata de maximizar a quantidade de cruzamentos, não de otimizar o funcional angular. O código e o JSON estão em `M6/experimentos/`. O CSV bruto original tem 1.000 linhas de dados, 328.330 bytes e SHA-256 `7cb63684989253c337503ccf341bd9ab28c3dd3529c6297207132b03a8e0ade2`; a incorporação integral ao Git estava pendente por risco de truncamento na leitura intermediária. O README local registra hashes do CSV, código e JSON.

**B. Candidato angular reportado com a(P)=0.86598 (09/12/2026).**  
É uma tentativa distinta do experimento aleatório. Foram recuperados apenas sete vértices arredondados a três casas e direções aproximadas. Quando esses vértices arredondados são tratados como exatos, alguns parâmetros ficam fora de (0,1), inclusive valores próximos de -0,00000775 e 1,00020629. Isso não prova que a construção original era inválida; prova que os arredondamentos não a certificam. Faltam coordenadas originais com precisão integral, os vinte parâmetros, os dez pontos e o código/método de geração. O registro está em `M6/auditoria_candidato_086598.md`.

**Conclusão M6:** o valor ótimo \(A_6\) permanece em aberto. Não usar o candidato 0.86598 como teorema nem confundi-lo com a tentativa 912. A alegação recente de que o limite seria \(\sin45^\circ\) foi corrigida: o limite superior registrado pelo argumento de paridade é \(\sqrt3/2\). Uma investigação anterior sobre duas trincas de direções/triângulos equiláteros é uma redução condicional para o caso de igualdade, ainda não uma prova de atingibilidade ou impossibilidade.

### M=7 — estudo algébrico e computacional extenso

Resultado registrado: \(A_7=\sqrt2/2\), com máximo atingido. A documentação de M7 contém trabalho em várias camadas que não pode ser resumido apenas como “63 assinaturas”.

**A. Seção simétrica.** Direções fixas \(\theta_i=(i-1)\pi/8\), normalização \(c_1=c_3=0\), cinco variáveis. Foram considerados 35 determinantes, 20 condições de interioridade e cinco cadeias de sinais com cinco termos cada. Uma correção crítica é
\[
D_{234}=-\sin(\pi/8)(c_2+c_4),
\]
e não a expressão anterior incorreta com coeficiente \(\sin(\pi/4)\) em \(c_4\).

Na enumeração simétrica registrada: 1.024 assinaturas candidatas; 63 viáveis para uma orientação, com testemunhas racionais; 961 inviáveis, com certificados exatos de Gordan; pela inversão \(c\mapsto-c\), 63 assinaturas correspondentes na orientação oposta. Isso dá 126 assinaturas/componentes na seção considerada, **não** uma classificação global nem prova de que o espaço inteiro tenha 126 componentes.

**B. Inclinações fixas e certificados de Gordan.** Para \(t=(0,1,2,3,4,5,6)\), foram enumerados 196 padrões do fecho simétrico de F138 e duas orientações internas, totalizando 392 sistemas. Uma reprodução independente registrada obteve 69 sistemas numericamente viáveis e 323 inviáveis; foram obtidos e verificados exatamente 323 certificados racionais de Gordan. Cada certificado satisfaz \(A^T\lambda=0\), \(\lambda\ge0\), soma dos pesos igual a 1, para o sistema estrito correspondente. O alcance é somente para inclinações fixas e os padrões/orientações enumerados. Os 69 viáveis numericamente não são automaticamente prova geométrica.

O relatório exploratório anterior de 116 certificados foi superado pela extração posterior de 323 para esse mesmo conjunto fixo. Preservar o histórico, mas usar o relatório `M7/auditorias/certificados_gordan_fixos_323.md` como estado mais recente.

**C. Normalização por tipos de ordem e 63 testemunhas racionais.** Na classe particular
\[
0=t_1<t_2<t_3=1<t_4<t_5<t_6<t_7,
\]
foram construídos os 35 determinantes e classificadas 63 assinaturas externas que sobrevivem a 15 implicações necessárias. O CSV `M7/63_assinaturas_racionais.csv` contém 63 testemunhas racionais distintas. Verificações exatas reportadas confirmam a ordem estrita e os sinais dos 35 determinantes em todas as 63 linhas. As 63 testemunhas satisfazem ainda 20 condições de interioridade cada, totalizando 1.260/1.260 verificações racionais estritas, conforme `M7/demonstracoes/interioridade_geometrica_63_testemunhas.md`. Isso prova que essas 63 testemunhas são geometricamente realizáveis na normalização estudada; não prova que a normalização cubra todas as ordens nem que haja 63 componentes conexas.

As 63 assinaturas formam 36 órbitas sob a simetria documentada (9 fixas e 27 pares). Além disso, as 63 testemunhas compartilham um mesmo vetor de orientação de interioridade (0,1,0,1,0); uma segunda orientação viável (1,0,1,0,1) aparece em testemunha primal separada. Assinaturas externas, orientações de interioridade e componentes conexas são objetos distintos.

**D. Correção importante da contagem de ordens.** Após impor \(t_1<t_3\) e normalizar \(t_1=0,t_3=1\), o número de ordens estritas possíveis dos sete índices é
\[
7!/2=2.520,
\]
não 252. A classe crescente estudada é apenas uma dessas ordens. Não se pode extrapolar as 63 assinaturas para todas as 2.520 classes.

**E. Certificados universais com gaps variáveis.** Foi comunicado um lote local de 230 certificados para sistemas com 50 desigualdades (40 de interioridade e 10 determinantes externos), com seis gaps positivos parametrizando as inclinações. Os vetores duais racionais constantes, após escalas polinomiais positivas nas linhas, satisfazem identidades polinomiais exatas. O relatório registra 230 certificados (213 com suporte 4 e 17 com suporte 6) e 93 dos 323 pares ainda sem certificado por esse procedimento. Porém os dados brutos/CSV/JSON e o verificador completo dos 230 não foram localizados no repositório. A inclusão dos 72 certificados anteriores no lote de 230 e a alegação de 158 novos ainda não foram comparadas formalmente. Os 93 sem certificado não são, por isso, viáveis.

**F. Artefatos pendentes de M7.** O ZIP histórico `auditoria_M7_M7.zip`, os arquivos brutos do lote 230 e o pacote completo de reprodução precisam ser recuperados. Há muitos documentos, scripts, CSVs e testes já versionados; consultar os índices locais antes de refazer cálculos. O teste `M7/testes/REGISTRO_TESTES_2026-12-09.md` relata reconstrução SymPy dos 35 determinantes, 25 termos de cadeia e a correção de \(E_{234}=hp-h-q+1\). A execução direta em checkout limpo e pytest ainda aparece como pendente em registros.

## 4. Outros eixos de pesquisa preservados

### Comprimento total
\[
L(P)=\sum_{i=1}^{M}\ell_i,
\qquad
L_0(M)=\inf_{P\in\mathcal C_M}L(P)
\]
sob normalização do diâmetro dos vértices em 1. A questão se \(\sup_{M\ge3}L_0(M)\) é finito permanece aberta nos registros recuperados.

### Separação mínima entre cruzamentos
Foi registrado o limite
\[
L(P)\ge(M^2-4M+2)\varepsilon,\quad M\ge5,
\]
quando a distância entre quaisquer dois cruzamentos distintos é pelo menos \(\varepsilon\). A demonstração deve ser revisitada no arquivo temático antes de publicação.

### Estabilidade
Foi definida uma classe robusta com margens para comprimentos, ângulos, parâmetros de cruzamento e distâncias entre interseções. Há proposta de existência de mínimo robusto por compacidade e convergência dos valores robustos ao ínfimo original; ambos precisam de auditoria matemática.

### Coordenadas inteiras
Foi definida a complexidade
\[
H(M)=\min_{\mathcal P}\max_i\{|x_i|,|y_i|\}.
\]
Há registros de limites inferiores por contagem racional e construção perturbada candidata a limite superior, ainda necessitando auditoria.

### Experimentos M=8 e até M=30
Resumos históricos de conversas mencionam extensões computacionais/construções para M=8 e experimentos até 30 segmentos. **Não foram encontrados arquivos correspondentes no tree da branch auditada**. Portanto, esses itens são registrados como lacuna de recuperação, não como resultados confirmados neste relatório. Recuperar CSVs, notebooks, scripts, coordenadas e provas de chats arquivados antes de repetir esses estudos.

## 5. Literatura e originalidade

A pesquisa se relaciona à teoria dos thrackles geométricos e dos standard odd musquashes. Referências citadas nos registros incluem Cairns e King (1999, 2001), Goddyn e Xu (2017), Fulek e Pach (2019), Misereh e Nikolayevsky (2018), estudos sobre great-circle tree thrackles (2023) e Álvarez-Rebollar et al. (2024), “Crossing and intersecting families of geometric graphs on point sets”.

Essas referências são pontos de partida, não uma revisão bibliográfica exaustiva. Nenhuma afirmação de ineditismo deve ser feita sem consulta às fontes primárias e comparação precisa de definições e resultados. O objetivo do pesquisador é produzir estudo rigoroso e útil, evitando refazer algo já realizado e sem exigir uma “grande descoberta”.

## 6. Inventário de arquivos centrais no repositório

- `DOCUMENTO_MESTRE.md`: definições, fórmula geral registrada, determinantes, M7 e pendências gerais.
- `demonstracoes/auditoria_formula_geral_AM.md`: qualificação documental da prova geral.
- `M4/demonstracao_A4_familia_e_supremo.md`, `M4/verificadores/verificar_A4.py`.
- `M5/demonstracao_A5_construcao_exata.md`, `M5/verificadores/verificar_A5.py`.
- `M6/experimento_1000_trajetorias_2026-12-06.md`, `M6/experimentos/`, `M6/auditoria_candidato_086598.md`.
- `M7/README.md`, `M7/determinantes/`, `M7/demonstracoes/`, `M7/auditorias/`, `M7/verificadores/`, `M7/testes/`, CSVs de testemunhas e certificados.
- `problemas_abertos/AUDITORIA_E_PENDENCIAS.md`: lista de pendências, erratas e correções históricas.

## 7. Pendências prioritárias, sem refazer etapas concluídas

1. **Recuperação de dados:** incorporar o CSV M6 bruto de 1.000 linhas, preservando o SHA-256 registrado; recuperar a precisão integral do candidato angular 0.86598; localizar ZIP e artefatos brutos do lote M7 de 230 certificados; recuperar materiais M8/M30 de chats/arquivos arquivados.
2. **Auditoria M6:** não otimizar novamente por busca cega antes de recuperar o candidato existente. Verificar as coordenadas originais e os dez pares.
3. **M7 — lote 230:** recuperar dados brutos, comparar formalmente chaves com o lote de 72, verificar pesos/suportes e executar verificador independente. Não inferir os 158 adicionais.
4. **M7 — cobertura global:** estudar as 2.520 ordens de inclinação, reutilizando testemunhas e certificados existentes; não repetir as 392 análises fixas nem a classificação das 63 testemunhas sem necessidade.
5. **Fórmula geral:** completar o lema de ordenação/interioridade da construção tangencial, o cálculo angular completo do caso par e a prova de não atingimento.
6. **Execução reprodutível:** rodar verificadores e pytest em checkout limpo, registrar versões, comandos, saídas e hashes.
7. **Literatura:** revisão dirigida por problema, incluindo resultados equivalentes e definições diferentes.

## 8. Protocolo obrigatório de continuidade

Toda nova afirmação deve ser classificada como: teorema demonstrado; lema/proposição demonstrada; resultado computacional certificado; evidência numérica; conjectura; ou pendente de auditoria.

Antes de avançar:
- ler o arquivo específico existente e seus testes;
- não repetir cálculo já concluído sem motivo documentado;
- conferir fórmulas, sinais, hipóteses, intervalos e contraexemplos;
- distinguir reta-suporte de segmento finito;
- preservar erratas e histórico em vez de sobrescrever silenciosamente;
- registrar código, dados, certificados e hashes;
- consultar literatura antes de alegar novidade.

Quando o pesquisador disser “Avance”, realizar uma etapa concreta. O estudo pertence ao pesquisador; preservar sua autoria e a proveniência dos resultados.

## 9. Estado de retomada recomendado

A retomada não deve começar refazendo M4, M5 ou a enumeração já concluída de M7. Primeiro, fazer recuperação dos artefatos faltantes (CSV M6, candidato 0.86598, lote M7 de 230, ZIP histórico e materiais M8/M30). Em paralelo, manter M6 como problema angular em aberto e M7 como problema de cobertura global/artefatos. A etapa escolhida deve ser registrada no diário com data, arquivos consultados, cálculos novos e conclusão epistemológica.

---
Relatório consolidado a partir dos documentos versionados na branch `integracao/quarto-publicacoes` e dos registros de recuperação consultados em 10/12/2026. Onde os dados originais não foram encontrados, isso está explicitamente assinalado.
