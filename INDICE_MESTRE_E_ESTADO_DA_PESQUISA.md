# Índice operacional e estado consolidado da pesquisa

Atualizado em 13/12/2026 — consolidação editorial do teorema geral. Este repositório é a fonte oficial do projeto. Conversas, mensagens e memórias não são fontes primárias nem devem ser necessárias para reproduzir resultados.

## Como retomar o trabalho

1. Leia este arquivo e `DOCUMENTO_MESTRE.md`.
2. Leia `RELATORIO_RECUPERACAO_CONTINUIDADE_2026-12-10.md`.
3. Consulte `problemas_abertos/AUDITORIA_E_PENDENCIAS.md`.
4. Para cada caso M, leia o README local antes de executar qualquer experimento.
5. Execute os verificadores indicados; registre ambiente, comando, saída e hash dos artefatos.

## Estado matemático por caso

| Caso | Estado registrado | Limite da afirmação |
|---|---|---|
| M=4 | A4=1; supremo não atingido | Demonstração e verificador em M4/ |
| M=5 | A5=√3/2; atingido | Construção exata e verificador em M5/ |
| M=6 | (A_6=\sqrt3/2); supremo não atingido | Prova construtiva por família interpolante admissível e transformação linear exata; ver M6/prova_A6_raiz3_sobre_2_por_transformacao_linear.md |
| M=7 | A_7=sin(π/4)=√2/2; máximo atingido | Corolário do teorema geral construtivo; os antigos estudos de câmaras permanecem como auditoria histórica, não como lacuna do valor angular |
| M=8 | A_8=√2/2; supremo não atingido | Cota superior, família racional admissível aproximante e não atingibilidade demonstradas; ver M8/README.md e documentos centrais |
| M=9 | \(A_9=\sin36^\circ\); máximo atingido | Construção por nove retas-suporte, 28 cruzamentos próprios distintos; ver M9/demonstracao_A9_sin36_atingido.md e M9/verificadores/verificar_A9.py |
| M=10 | A_10=sin(π/5); supremo não atingido | Teorema geral; construção igualmente espaçada antiga tem funcional sin(π/10), não atinge o supremo; certificado geométrico preservado como histórico |
| M=11 | A_11=1/2; máximo atingido | Construção exata e verificador aprovado no CI; atualização registrada em 11/12/2026 |
| M=12 | A_12=1/2; supremo não atingido | Corolário do teorema geral construtivo; a antiga pendência de atingibilidade está resolvida pela prova geral |
| M=13 | A_13=sin(π/7); máximo atingido | Construção exata com 242 desigualdades de incidência e 286 determinantes de triplas certificados |
| M=14 | A_14=sin(π/7); supremo não atingido | Teorema geral; a construção igualmente espaçada histórica tem funcional sin(π/14); certificados geométricos não provam atingibilidade |
| M=15 | A_15=sin(π/8); máximo atingido | Construção racional com certificação intervalar de 338 ordenações e 455 determinantes |
| M=16 | A_16=sin(π/8); supremo não atingido | Teorema geral; testemunha igualmente espaçada histórica tem funcional sin(π/16); certificados geométricos não provam atingibilidade |
| M=17 | A_17=sin(π/9); máximo atingido | Construção racional; 680 determinantes, 210 ordenações e 62 condições extremas certificados independentemente |
| M=18 | A_18=sin(π/9); supremo não atingido | Teorema geral; construção igualmente espaçada histórica tem funcional sin(π/18); ver corrigendum no relatório M18 |
| M=19 | A_19=sin(π/10), máximo atingido; construção certificada | PASS em CI no commit a7942b6; 969 determinantes, 272 ordenações, extremos certificados |
| M=20 | A_20=sin(π/10); supremo não atingido | Teorema geral; construção igualmente espaçada histórica tem funcional sin(π/20); certificados geométricos não provam atingibilidade |
| M=21 | A_21=sin(π/11), máximo atingido; construção certificada | PASS em CI no commit a7942b6; 1330 determinantes, 684 ordenações, 76 condições extremas; margem determinantal mínima 0.00675866 |
| M=22 | A_22=sin(π/11), supremo não atingido | Teorema demonstrado por família perturbativa; 1540 determinantes, 380 ordenações internas e 40 condições de extremos certificados em CI |
| M=23 | A_23=sin(π/12), máximo atingido | Construção explícita certificada: 1771 determinantes, 840 ordenações internas e 84 condições extremas aprovadas em CI |
| M=24 | A_24=sin(π/12), supremo não atingido | Família perturbativa certificada no limite: 2024 determinantes, 462 ordenações internas e 44 condições extremas aprovadas em CI |
| M=25 | A_25=sin(π/13), máximo atingido | Construção tangencial explícita; offsets alternados ±3; prova analítica e CI Python 3.13 PASS (run 49065308234); ver M25/ |
| M=26 | A_26=sin(π/13), supremo não atingido | Família tangencial perturbativa; prova geométrica de admissibilidade e não atingibilidade; CI Python 3.13 PASS (run 49065499579); ver M26/ |
| M=27 | A_27=sin(π/14), máximo atingido | Construção tangencial explícita; prova analítica de admissibilidade; CI Python 3.13 PASS (run 49065683748); ver M27/ |
| M=28 | A_28=sin(π/14), supremo não atingido | Família tangencial perturbativa; prova de admissibilidade e não atingibilidade; CI Python 3.13 PASS (run 49065797686); ver M28/ |
| M=29 | A_29=sin(π/15), máximo atingido | Corolário do teorema geral; construção tangencial explícita para todo M ímpar |
| M=30 | A_30=sin(π/15), supremo não atingido | Corolário do teorema geral; família perturbativa e não atingibilidade para todo M par |
| Fórmula geral | A_M=sin(π/ceil(M/2)) para todo M≥3 | Teorema geral demonstrado para paridade ímpar e par; máximo atingido se M ímpar e supremo não atingido se M par; ver TEOREMA_GERAL_VALOR_EXATO_A_M.md |

## Resultado geral angular — atualização de 13/12/2026

A fórmula que antes estava registrada como conjectura foi demonstrada para todo \(M\geq3\):
\[
A_M=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right).
\]
A prova fornece uma construção tangencial explícita com offsets alternados \(+3,-3\): no caso ímpar, uma trajetória que atinge o máximo; no caso par, uma família admissível que se aproxima do supremo, acompanhada de prova de não atingibilidade. O argumento de admissibilidade é analítico e uniforme; a CI faz regressão da identidade inteira de resíduos usada na prova ímpar. CI Python 3.13: PASS na execução registrada (run 49066543163; resíduos n=2..2000 e regressão numérica da família par n=2..60). A execução é regressão computacional finita, não prova universal nem revisão independente.

- Teorema: TEOREMA_GERAL_VALOR_EXATO_A_M.md
- Resumo final compartilhável: publicacoes/artigos/estado-da-pesquisa.qmd
- Verificador de consistência algébrica: verificadores/verificar_lema_residuos_teorema_geral.py
- Workflow: .github/workflows/verify-general-angle-theorem.yml
- Auditoria bibliográfica preliminar: bibliografia/auditoria_preliminar_thrackles_e_crossing_angle_resolution_2026-12-13.md

Este resultado substitui, quanto ao funcional angular A_M, as antigas marcações de lacuna para M7, M12 e para os casos pares. Não altera as conclusões separadas sobre número máximo de cruzamentos, coordenadas inteiras ou outros funcionais.

## Artefatos recuperados e integridade

### M=6 — CSV de 1.000 trajetórias

- Arquivo: `resultados_M6_1000_trajetorias.csv` (recuperado localmente; incorporação binária/textual ao Git ainda pendente).
- Tamanho: 328.330 bytes.
- SHA-256: `7cb63684989253c337503ccf341bd9ab28c3dd3529c6297207132b03a8e0ade2`.
- Estrutura: 1.000 linhas de dados + cabeçalho; 5 colunas.
- Duas cópias independentes comparadas: hashes idênticos. Uma cópia está preservada na Biblioteca de arquivos como `resultados_M6_1000_trajetorias(1)(1).csv`.
- Script: SHA-256 `b7caa5feece9d8c9e0eea23629c57df6afac82e4818f3173668679a6d47e518d`.
- Relatório JSON: SHA-256 `e550ab2091dff1ff137dbee79868733a3d95386ed829411cc26a2633708d394d`.
- Resultado: tentativa 912 com 10 cruzamentos próprios; média 2,37. Em 10/12/2026, as 1.000 linhas foram reauditadas independentemente com Fraction: 1.000/1.000 coincidiram exatamente em pares e coordenadas de interseção; frequências 0–10 = 132,232,224,182,107,58,44,11,6,3,1. Ver `M6_experimento_1000/auditoria.md` e `M6_experimento_1000/verificar_M6.py`. O CSV integral continua preservado na Biblioteca, ainda não versionado no Git. Isso não determina A6.

### M=7 — seção simétrica de direções fixas

- Arquivo-fonte ZIP recuperado: 8.372 bytes.
- SHA-256: `311a11f64c3ea7c708565c66ece8b820badca8f44a9d77266df544e8eb38783d`.
- Integridade ZIP: aprovada. ZIP original e JSON extraído foram preservados na Biblioteca em `/Pesquisa_Trajetorias_Poligonais/M7/secao_simetrica_direcoes_fixas/`.
- Conteúdo: 63 testemunhas racionais, 961 certificados de Gordan e verificador SymPy.
- Verificador executado em 10/12/2026: aprovado; 1.024 assinaturas classificadas sem lacunas.
- Verificador SHA-256: `8a4cf8e3486d16c4884248972c7c2d0409b72ddea2826344b030ec7e9e455f86`.
- Dados JSON SHA-256: `39ea55cabe3c3fb3ccb5307c9f531d9da0377f292febff7b4bcad7ccda9b2ef4`.
- Escopo: apenas a seção simétrica com direções fixas theta_i=(i-1)pi/8, c1=c3=0. Não é classificação global de M7.

## Pendências prioritárias

1. Versionar os arquivos brutos recuperados de M6 e M7 junto de seus hashes e instruções de reprodução. Não substituir os originais por transcrições.
2. Recuperar o pacote original e o verificador independente do lote de 230 certificados de M7 com gaps variáveis. É um conjunto distinto da seção simétrica acima.
3. Comparar formalmente o lote de 230 com as 72 chaves já versionadas; não presumir que existam 158 certificados novos antes da comparação.
4. Prosseguir a classificação global de M7 somente após fechar a cadeia de proveniência e a auditoria dos certificados.
5. Retomar M6 angular a partir das coordenadas exatas originais; não usar coordenadas arredondadas como se fossem exatas.
6. Completar auditoria da fórmula geral A_M, em especial construção admissível e caso par.

## Regras permanentes

- Não refazer resultados já concluídos sem motivo documentado.
- Não elevar evidência numérica a prova.
- Preservar versões anteriores e registrar correções por commits.
- Todo resultado computacional deve ter fonte, comando, dependências, saída e hash.
- Toda prova deve listar hipóteses, lemas, passos, casos-limite e dependências.
- A branch de integração não deve ser mesclada em `main` sem autorização explícita.


## Construções de cruzamento máximo — M7 e M8 (resultado combinatório separado)

Foram recuperadas trajetórias inteiras para M=7 e M=8 que atingem o limite combinatório de cruzamentos entre pares não consecutivos. Um verificador independente com aritmética racional exata foi incorporado em `M7_M8_cruzamentos_maximos/`.

- M7: 15/15 pares cruzam propriamente, com 15 pontos distintos.
- M8: 21/21 pares cruzam propriamente, com 21 pontos distintos.
- Reprodução: `python M7_M8_cruzamentos_maximos/verificar_construcoes.py`.

**Escopo:** certifica o máximo do número de cruzamentos para essas trajetórias, não o funcional angular (a(P)), não (A_7) ou (A_8), e não a fórmula geral angular.


## Construções gerais M=3 a M=30 — auditoria 10/12/2026

Foi incorporado em `M3_M30_construcoes_maximas/` o CSV com 28 casos consecutivos (M=3,...,30), o gerador determinístico e um verificador independente. Todos os casos foram regenerados com a semente-base 20261206; todas as interseções foram recalculadas por aritmética racional exata (`Fraction`), com interioridade estrita e pontos distintos.

- 28/28 casos aprovados.
- Em cada M, a contagem coincide com Q(M)=(M-1)(M-2)/2.
- M=30: 406 cruzamentos próprios distintos.
- Reprodução: `python M3_M30_construcoes_maximas/verificar_construcoes.py`.

**Escopo:** certifica as construções e a contagem combinatória dos casos listados; não demonstra o funcional angular A_M nem a fórmula angular geral.

## Revalidação do pacote M7 recebido em 10/12/2026

O ZIP recebido nesta conversa tem o mesmo SHA-256 já registrado anteriormente (`311a11f64c3ea7c708565c66ece8b820badca8f44a9d77266df544e8eb38783d`). A integridade ZIP foi aprovada e o verificador foi reexecutado: 63 testemunhas racionais, 961 certificados de Gordan e 1.024 assinaturas classificados sem lacunas. Trata-se da mesma seção simétrica de direções fixas, não do lote separado de 230 certificados com gaps variáveis.


## Novo resultado geral — existência combinatória para todo M≥3 (10/12/2026)

Foi incorporada a demonstração `M3_M30_construcoes_maximas/demonstracao_geral_existencia_M_todo.md`. O teorema prova, para todo M≥3, a existência de uma trajetória poligonal com coordenadas inteiras em que todos os pares de segmentos não consecutivos se cruzam propriamente e todos os pontos de cruzamento são distintos. Portanto, a construção atinge Q(M)=(M-1)(M-2)/2.

A prova usa:
- pontos em gráfico estritamente convexo;
- permutação dos índices pares seguida dos ímpares;
- lema de alternância das extremidades de duas arestas não consecutivas;
- escolha racional genérica para excluir colinearidades triplas e concorrências de três retas-suporte;
- homotetia por denominador comum para obter coordenadas inteiras.

**Classificação:** prova matemática de existência combinatória, não apenas evidência M3–M30. Não fornece fórmula explícita simples nem limite ótimo de tamanho das coordenadas. Não implica resultado para o funcional angular A_M. O gerador probabilístico atual é uma ferramenta experimental e não deve ser confundido com o argumento genérico de existência.


## Construção determinística efetiva — enumeração racional

Adicionado `M3_M30_construcoes_maximas/construcao_deterministica_racional.py`. Para entrada M≥3, enumera grades racionais de perturbações ε_k no cubo |ε_k|<1/4, testa a convexidade, todos os cruzamentos próprios e a distinção dos pontos com aritmética exata e devolve coordenadas inteiras após multiplicação por denominador comum.

A terminação da versão ilimitada decorre da prova de existência: a região admissível é aberta e não vazia, e a união das grades racionais é densa. Não há, por enquanto, limite explícito para o denominador da primeira grade bem-sucedida, nem garantia de eficiência; a busca percorre produtos cartesianos de dimensão M+1. Portanto, esta é uma construção algorítmica determinística e teoricamente terminante, não uma fórmula fechada eficiente nem um limite quantitativo de coordenadas.


## Ensaio executado da enumeração racional — 10/12/2026

O núcleo do algoritmo `M3_M30_construcoes_maximas/construcao_deterministica_racional.py` foi executado independentemente em Python 3.13 com aritmética `Fraction`. Para todos os M=3,...,25, encontrou uma realização na primeira grade n=5. O número de tuplas examinadas até a primeira solução variou de 1 a 3.241; a tabela completa está no README do diretório. A validação incluiu todos os pares não consecutivos, interioridade estrita, distinção dos pontos e escalonamento para coordenadas inteiras.

A execução sequencial foi interrompida durante M=26 por limite de tempo do ambiente. Não há conclusão desse ensaio para M≥26. A execução foi uma transcrição independente do núcleo do arquivo versionado, não uma chamada direta ao script baixado; por isso, o registro não deve ser descrito como teste automatizado do arquivo em si. A enumeração continua sem garantia de eficiência polinomial. Este resultado é exclusivamente combinatório e não altera qualquer conclusão sobre A_M.


## Construção explícita cúbica — novo candidato com escala polinomial (10/12/2026)

Foi incorporado `M3_M30_construcoes_maximas/construcao_explicita_cubica.py`, baseado em
[
C_k=(k,k^2+k^3/(10M^3)),quad k=0,ldots,M.
]
A trajetória usa a permutação par/ímpar já provada. Multiplicando por (10M^3), obtêm-se coordenadas inteiras (X_k=10M^3k), (Y_k=10M^3k^2+k^3). A escala é (O(M^3)) e a maior coordenada é (O(M^5)).

**Evidência:** auditoria exata com `Fraction` para todos os M=3,...,150: todos os pares não consecutivos cruzam propriamente e todos os pontos de cruzamento são distintos. A família evita a enumeração cartesiana e tem fórmula explícita.

**Estado atualizado em 10/12/2026:** a não concorrência tripla foi provada universalmente, separando os casos D₀=0 e D₀≠0 no determinante normalizado. A família cúbica é agora uma construção explícita inteira provada para todo M≥3, com crescimento máximo O(M⁵). A demonstração completa substitui a antiga prova genérica como argumento principal: M3_M30_construcoes_maximas/demonstracao_geral_existencia_M_todo.md.


## Redução simbólica da pendência da família cúbica

A concorrência tripla para (C(t)=(t,t^2+\lambda t^3)) foi reduzida ao determinante quadrático (D_0+\lambda D_1+\lambda^2D_2), com coeficientes inteiros explícitos nas seis extremidades das três cordas. Para a família inteira, (\lambda=1/(10M^3)). O termo cúbico desaparece estruturalmente. Ver a derivação e o estado da pendência em `M3_M30_construcoes_maximas/README.md`.

**Pendente:** provar que (100M^6D_0+10M^3D_1+D_2\ne0) para toda tripla de arestas relevantes com seis extremos distintos. A redução não é, por si só, uma prova de não concorrência.


## Refinamento da redução algébrica cúbica — 10/12/2026

A reta-suporte da corda (u_i,v_i), após normalização por v_i-u_i, tem coeficientes (-s_i-λq_i,1,p_i(1+λs_i)), com s_i=u_i+v_i, p_i=u_iv_i e q_i=s_i²-p_i. Para três cordas, a expansão exata do determinante pode ser organizada como

D(λ)=D₀[1+λ(s₁+s₂+s₃)]+λ²D₂,

D₀=-(s₁-s₂)(p₃-p₁)+(s₁-s₃)(p₂-p₁),

D₂=(q₂-q₁)(p₃s₃-p₁s₁)-(q₃-q₁)(p₂s₂-p₁s₁).

Logo, o coeficiente linear é exatamente +(s₁+s₂+s₃)D₀, não um termo independente. Isso sugere a divisão da prova em D₀=0 e D₀≠0. Se D₀=0, basta excluir D₂=0; se D₀≠0, ainda é necessário excluir cancelamento com o termo quadrático. Identidade simbólica obtida e conferida por substituição racional exata; prova universal ainda não concluída. Detalhes no README de M3_M30_construcoes_maximas/.


## Correção de sinal e auditoria estrutural da família cúbica — 10/12/2026

Correção editorial: na forma compacta do determinante cúbico, o sinal correto do termo linear é positivo:
\[
D(\lambda)=D_0[1+\lambda(s_1+s_2+s_3)]+\lambda^2D_2.
\]
Uma caixa-resumo anterior no README de M3–M30 apresentava sinal negativo por erro de transcrição; foi corrigida.

A condição \(D_0=D_2=0\) é possível para três cordas arbitrárias com seis extremos distintos (exemplo: (0,5), (1,4), (2,3)). Logo, a prova precisa usar a estrutura especial das arestas par/ímpar. Busca exata finita nessa estrutura, para M=3,...,79, não encontrou triplas disjuntas com \(D_0=D_2=0\). Tentativa ampliada até M=200 interrompida por limite de execução, sem resultado. Não há prova universal ainda.


## Novo lema exato para a família cúbica: caso \(D_0=0\) excluído — 10/12/2026

Para três cordas que se cruzam duas a duas, com seis extremos distintos, a ordenação dos extremos pode ser escrita como (a,d), (b,e), (c,f), com a<b<c<d<e<f. Definindo x=b-a, y=c-b, z=d-c, w=e-d, v=f-e, todos positivos, a condição D₀=0 implica
\[
v=\frac{wy(w+x+y+z)}{xz-wy},\qquad xz-wy>0.
\]
Substituindo em D₂, obtém-se a identidade
\[
D_2=\frac{wxyz(w+x)(w+z)(x+y)(y+z)(w+x+y+z)}{(xz-wy)^2}>0.
\]
Consequentemente, para λ>0, D(λ)=λ²D₂>0 quando D₀=0. O caso degenerado está provado para toda tripla de cordas mutuamente cruzantes, não apenas para arestas da permutação par/ímpar. A demonstração detalhada está no README de M3–M30.

O caso D₀≠0 permanece aberto: é necessário excluir cancelamento em D₀[1+λ(s₁+s₂+s₃)]+λ²D₂ para λ=1/(10M³). A família cúbica ainda não possui prova universal completa.


## Prova universal concluída — família cúbica explícita M≥3 (10/12/2026)

A pendência de não concorrência tripla da família C_k=(k,k²+k³/(10M³)) foi fechada. Para três cordas mutuamente cruzantes com seis extremos distintos, o determinante normalizado tem a forma D(λ)=D₀(1+λS)+λ²D₂, com S=s₁+s₂+s₃≥0 e D₀ inteiro.

- Caso D₀=0: usando os gaps positivos x,y,z,w,v dos seis extremos ordenados, a condição D₀=0 implica xz−wy>0 e a identidade exata D₂=wxyz(w+x)(w+z)(x+y)(y+z)(w+x+y+z)/(xz−wy)²>0. Logo D(λ)>0 para λ>0.
- Caso D₀≠0: como |D₀|≥1, 0≤q_i≤4M² e 0≤p_is_i≤2M³, obtém-se |D₂|≤16M⁵. Para λ=1/(10M³), |λ²D₂|≤4/(25M)<1≤|D₀(1+λS)|; portanto não há cancelamento e D(λ)≠0.

Com convexidade estrita e alternância das extremidades pela permutação par/ímpar, isso prova que a construção cúbica inteira realiza todos os Q(M)=(M−1)(M−2)/2 cruzamentos próprios e distintos para todo M≥3. Coordenadas inteiras: X_k=10M³k, Y_k=10M³k²+k³; crescimento máximo O(M⁵). Demonstração detalhada no README de M3_M30_construcoes_maximas/.

**Classificação:** teorema combinatório universal com construção explícita e coordenadas de crescimento polinomial. Não é resultado sobre o funcional angular A_M.


## Auditoria editorial da prova geral combinatória — 10/12/2026

A demonstração geral foi reescrita para usar exclusivamente a família cúbica explícita, em vez da escolha genérica racional. O texto agora contém a prova de convexidade, o lema de alternância, a fórmula do determinante de três cordas, a estimativa |D₂|≤16M⁵ para D₀≠0 e a identidade positiva por gaps para D₀=0. Também explicita a distinção de cruzamentos quando duas arestas compartilham um extremo. O README local e a lista de pendências foram sincronizados; a tarefa de escrever a prova geral completa foi marcada como concluída.



## Refinamento de coordenadas inteiras — 10/12/2026

A construção combinatória universal foi refinada sem alterar a prova de cruzamentos próprios e distintos. Escolha n=ceil(5 M^(5/2)) e lambda=1/n. A estimativa |D2|<=16 M^5 implica |lambda^2 D2|<=16/25<1 no caso D0!=0; no caso D0=0, a identidade positiva anterior vale para todo lambda>0. As coordenadas inteiras são X_k=nk, Y_k=nk^2+k^3, com crescimento máximo O(M^(9/2)), melhor que O(M^5). Não há alegação de optimalidade. Demonstração: M3_M30_construcoes_maximas/refinamento_coordenadas_O_M_9_2.md.


## 10/12/2026 — constante refinada na estimativa do determinante

Usando q=u²+uv+v²<=3M² e ps=uv(u+v)<=2M³, obtém-se |D2|<=12M^5, em vez de 16M^5. Portanto n=ceil(4M^(5/2)) é suficiente e mantém a construção inteira de crescimento O(M^(9/2)). A redução do expoente permanece em aberto. Detalhes em M3_M30_construcoes_maximas/refinamento_coordenadas_O_M_9_2.md.


## 10/12/2026 — auditoria de uma possível cota condicional para D₂

A tentativa de melhorar o expoente das coordenadas por uma cota universal \(|D_2|\le C M^2|D_0|\) foi refutada por uma família exata de cinco gaps positivos. Para \((x,y,z,w,v)=(1,t,t+1,1,2t^2+3t+1)\), temos \(D_0=-1\), \(D_2=(2t+3)(4t^5+18t^4+32t^3+25t^2+t-8)\) e \(M=2t^2+5t+4\); logo \(|D_2|/(M^2|D_0|)\to\infty\). Isso não altera a construção universal com coordenadas O(M^(9/2)); apenas mostra que a hipótese de cruzamento mútuo das três cordas, sozinha, não fornece a cota quadrática desejada. Documento: M3_M30_construcoes_maximas/contraexemplo_cota_condicional_D2_M2.md.


## M=6 — estabilidade angular perto do limite superior (10/12/2026)

Além do limite universal \(A_6\le\sqrt3/2\) e da prova de não atingibilidade, foi demonstrada uma estimativa de estabilidade: se \(a(P)\ge\sqrt3/2-\varepsilon\), para \(0\le\varepsilon<(\sqrt3-\sqrt2)/2\), então cada par consecutivo de segmentos tem distância angular projetiva no máximo \(6\varepsilon\). Ver `M6/estabilidade_angular_perto_raiz3_2.md`.

**Escopo:** condição necessária para sequências maximizantes; não prova a existência de tais sequências e não determina se \(A_6=\sqrt3/2\). A constante 6 não foi otimizada.


## M=6 — colapso relativo dos pontos de cruzamento (10/12/2026)

Foi incorporada uma identidade exata para a distância entre as interseções de duas retas que passam por um mesmo vértice com uma transversal. Junto da estabilidade angular, resulta que a separação entre os dois cruzamentos selecionados, dividida pela distância do vértice à transversal, é \(O(\varepsilon)\) quando \(a(P)\ge\sqrt3/2-\varepsilon\). Ver `M6/colapso_relativo_pontos_cruzamento.md`.

**Escopo:** colapso relativo, não absoluto; não há controle de escala nem construção de família admissível. O resultado não determina \(A_6\).


## M=6 — obstrução compacta a sequências quase ótimas (10/12/2026)

Foi demonstrado um resultado condicional por compactação: nenhuma sequência normalizada com funcional tendendo a \(\sqrt3/2\) pode manter simultaneamente todos os comprimentos de segmentos uniformemente positivos e os cruzamentos selecionados uniformemente interiores. Se uma sequência quase ótima existir, terá de degenerar em comprimento de segmento ou posição de cruzamento. Documento: `M6/obstrucao_compacta_sequencias_quase_otimas.md`. O resultado não exclui sequências degenerantes e não determina \(A_6\).

**Refinamento M6:** foi explicitado o corolário \(\liminf\rho_n=0\), onde \(\rho_n\) é o mínimo entre o menor comprimento de segmento e a menor margem de extremidade dos cruzamentos selecionados. Qualquer sequência quase ótima precisa perder pelo menos uma dessas uniformidades ao longo de uma subsequência. Não se determina qual mecanismo ocorre.

**M6 — refinamento da compactação:** foi demonstrada uma obstrução à degeneração apenas por extremidades. Sem impor margens uniformes dos parâmetros dos cruzamentos, a separação angular da transversal já impede que os cruzamentos selecionados colapsem no vértice comum dos segmentos consecutivos. Consequentemente, se \(a(P^{(n)})\to\sqrt3/2\), os segmentos não podem todos permanecer com comprimento uniformemente positivo: algum comprimento tende a zero ao longo de subsequência. Ver `M6/obstrucao_extremidades_por_separacao_angular.md`. Hipótese essencial: não sobreposição colinear incluindo pares consecutivos.

**M6 — propagação de segmentos curtos:** numa sequência quase ótima, se \(|S_1|\to0\), então necessariamente \(\min(|S_3|,|S_4|)\to0\) e \(\min(|S_5|,|S_6|)\to0\). A prova usa os cruzamentos de ambos os pares com a transversal \(S_1\), a estabilidade angular e a obstrução local por separação angular. Resultado necessário, ainda sem contradição global. Documento: `M6/propagacao_degeneracao_segmento_curto.md`.


**M6 — classificação inicial dos padrões de degeneração:** se \(S_1\to0\), a propagação exige degeneração de ao menos um segmento de cada par \((S_3,S_4)\) e \((S_5,S_6)\), reduzindo os padrões mínimos a quatro combinações. Para o padrão \(S_1,S_3,S_5\to0\), foi descrita a geometria-limite: os cruzamentos dos ímpares e, em seguida, os cruzamentos mútuos dos pares convergem a um ponto comum. Essa concorrência ocorre apenas no limite e não fornece contradição para as trajetórias admissíveis da sequência. Documento: M6/classificacao_inicial_padroes_degeneracao.md. Não altera o estado: A6 permanece em aberto.


**M6 — configuração-limite do padrão {1,3,5}:** sob \(S_1,S_3,S_5\to0\), os cruzamentos entre os ímpares convergem a C; os segmentos pares e seus cruzamentos mútuos também se aproximam de C. Todos os segmentos contêm C na configuração-limite, mas isso não contradiz a admissibilidade das trajetórias finitas. A análise de ordem zero não basta; o próximo alvo são taxas e sinais orientados dos determinantes de interseção. Documento: M6/analise_primeira_ordem_configuracao_limite.md. A6 permanece em aberto.


**M6 — propagação pelos vértices no padrão {1,3,5}:** se S1,S3,S5 degeneram em C, então P0,...,P5→C e, consequentemente, S2 e S4 também degeneram. Os cinco primeiros segmentos tendem a zero; após normalização, S6 carrega o diâmetro e os parâmetros dos quatro cruzamentos S6∩Si (i=1,...,4) tendem a zero. Isso não contradiz a interioridade estrita em cada trajetória finita. Documento: M6/propagacao_pelos_vertices_padrao_135.md. A6 permanece em aberto.


**M6 — sinais orientados da cadeia curta em relação a S6:** no padrão {1,3,5}, a reta-suporte de S6 impõe alternância de semiplanos P0:+, P1:-, P2:+, P3:-, P4:+, P5:0. Os quatro cruzamentos S_i∩S6 (i=1,...,4) são distintos em cada trajetória, mas podem colapsar no limite. A quase paralelidade S5∥S6 torna P4 relativamente próximo da reta, sem anular seu sinal em configurações finitas. A alternância não fixa a ordem dos cruzamentos e não gera contradição. Documento: M6/sinais_orientados_cadeia_curta_reta_S6.md. A6 permanece em aberto.


**M6 — orientação relativa S5/S6 no padrão {1,3,5}:** os cruzamentos de S1,S2,S3 com ambos S5 e S6, combinados com a estabilidade angular, obrigam os vetores orientados P4→P5 e P5→P6 a serem assintoticamente opostos. O cruzamento em S5 está no raio que parte de P5 para P4; o cruzamento em S6 está no raio P5→P6, e a distância entre esses dois pontos em cada S_i é o(|S5|). Restrição necessária, ainda sem contradição global. Documento: M6/orientacao_oposta_S5_S6_padrao_135.md. A6 permanece em aberto.


**M6 — fortalecimento da orientação S5/S6:** a lei dos senos dá |X_i−Y_i|/|P5Y_i| = |sin angle(S5,S6)|/|sin angle(S_i,S6)|→0 para i=1,2,3. Isso justifica a orientação oposta dos vetores P4→P5 e P5→P6 sem exigir distância mínima dos cruzamentos a P5. A projeção central de centro P5 preserva a ordem dos pontos correspondentes, mas não determina a ordem dos índices. Documento: M6/orientacao_oposta_S5_S6_padrao_135.md. A6 segue em aberto.


**Correção de auditoria M6 — ordem entre cruzamentos em S5 e S6:** retirada a alegação de preservação de ordem por projeção central de centro P5, pois P5 pertence às duas retas e a projeção é degenerada. Permanecem demonstradas a estimativa relativa |X_i−Y_i|/|P5Y_i|→0 e a orientação oposta u6·u5→−1. Relações de ordem ainda precisam ser provadas por determinantes. Documento corrigido: M6/orientacao_oposta_S5_S6_padrao_135.md.


**M6 — sistema determinantal do padrão {1,3,5}:** com P5=(0,0) e S6 eixo horizontal, os cruzamentos de S1,...,S4 com S6 impõem sinais alternados y0>0,y1<0,y2>0,y3<0,y4>0. Os seis cruzamentos internos da cadeia curta equivalem a doze desigualdades estritas de determinantes orientados. Os quatro interceptos em S6 são expressos por xi_i=(x_{i−1}y_i−x_i y_{i−1})/(y_i−y_{i−1}) e devem ser distintos. A formulação é exata, mas sua inviabilidade assintótica ainda não foi provada. Documento: M6/sistema_determinantes_cruzamentos_padrao_135.md. A6 permanece em aberto.


**M6 — redução dos sinais dos cruzamentos com S5 no padrão {1,3,5} (11/12/2026):** para i=1,2,3, o cruzamento próprio Si∩S5 equivale a duas desigualdades compactas de determinantes. A segunda força h0,h1,h2,h3, com hj=[Pj,P4], a alternarem estritamente de sinal. Portanto P0,...,P3 alternam os semiplanos da reta-suporte de S5, além da alternância em relação a S6. A primeira desigualdade continua impondo que P4 e P5 estejam em lados opostos da reta-suporte de cada Si. Resultado exato de sinais, sem contradição assintótica; A6 continua em aberto. Documento: M6/reducao_sinais_cruzamentos_com_S5_padrao_135.md.


**M6 — limites de magnitude dos determinantes consecutivos no padrão {1,3,5} (11/12/2026):** definindo h_j=[P_j,P4] e q_i=[P_{i−1},P_i], a condição Si∩S5 fornece q_i(q_i+h_{i−1}−h_i)<0. Como h_{i−1} e h_i têm sinais opostos, resulta sgn(q_i)=−sgn(h_{i−1}) e 0<|q_i|<|h_{i−1}|+|h_i|. Logo q1,q2,q3 alternam de sinal. Refinamento algébrico exato, ainda sem contradição assintótica. Documento: M6/limites_magnitude_determinantes_consecutivos_padrao_135.md.


**M6 — sistema interno integrado e identidade de Plücker no padrão {1,3,5} (11/12/2026):** os cruzamentos S1∩S3, S1∩S4 e S2∩S4 foram escritos como seis desigualdades estritas nas variáveis q1,q2,q3,h0,...,h3 e u=r02,v=r03,w=r13. As variáveis auxiliares satisfazem a identidade q1q3−uw+vq2=0. Essa relação reduz os graus de liberdade e deve ser combinada às desigualdades dos cruzamentos com S5 e às alternâncias em relação a S5/S6. Ainda não há contradição assintótica. Documento: M6/sistema_interno_com_relacao_plucker_padrao_135.md.


**M6 — redução de sinais com Plücker no padrão {1,3,5} (11/12/2026):** com h=(a0,−a1,a2,−a3), q=(−p1,p2,−p3), todos a_j,p_i>0, as condições dos cruzamentos internos implicam w>v+p1, w>p2−p3, w>a3−a1, v<a0+a3, u>p2−p1 e u>v+p3. A identidade de Plücker fica uw=p1p3+p2v. Como os sinais absolutos de u,v,w não estão determinados, isso ainda não prova contradição. Documento: M6/reducao_sinais_sistema_interno_plucker_padrao_135.md.


**Refinamento M6:** no regime v≥0, Plücker com u>v+p3 e w>v+p1 implica v(p2−v−p1−p3)>0. Assim v=0 é impossível e v>0 requer p2>v+p1+p3. O regime v<0 continua aberto.


**M6 — regime v<0 por inclinações radiais (11/12/2026):** com m_i=x_i/y_i, obtém-se m_i<m4 para i=0,...,3, m1>m0, m1>m2, m3>m2 e, como v<0, m3>m0. Escrevendo t=−v, Plücker fornece uw=p1p3−p2t, com três regimes conforme t compare com p1p3/p2. Não há contradição concluída. Documento: M6/regime_v_negativo_ordenacao_inclinacoes_padrao_135.md.


**M6 — classificação das ordens de inclinações no regime v<0 (11/12/2026):** as restrições de ordem deixam duas comparações livres e produzem quatro casos: m0<m2<m1<m3, m0<m2<m3<m1, m2<m0<m1<m3 e m2<m0<m3<m1. Os casos com uw>0 exigem −v<p1p3/p2; os casos com uw<0 exigem −v>p1p3/p2. Nenhum caso foi excluído. Documento: M6/classificacao_ordens_inclinacoes_regime_v_negativo.md.


**M6 — fatores geométricos nas câmaras de inclinação v<0 (11/12/2026):** com y=(A,−B,C,−D,E), A,...,E>0, os determinantes foram expressos como produtos de módulos e diferenças de inclinação. Para inclinações fixadas, os fatores das condições internas são lineares nos módulos, permitindo análise de viabilidade estrita. Busca aleatória encontrou testemunhos para as câmaras A e C, mas não B e D; ausência em amostra não é prova de inviabilidade. Documento: M6/fatores_geometricos_ordens_inclinacoes_regime_v_negativo.md.


**Correção M6 — auditoria das câmaras v<0 (11/12/2026):** os testemunhos numéricos A/C anunciados no documento de parametrização não foram reproduzidos ao impor simultaneamente os sinais dos fatores lineares e estão retirados. Testes amostrais de margem não produziram testemunho nas amostras concluídas; D ficou incompleta. Nenhuma câmara foi provada viável ou inviável em geral. Ver M6/auditoria_reprodutibilidade_viabilidade_linear_camaras_v_negativo.md.


**Correção crítica M6 (11/12/2026):** a parametrização dos menores em A,...,E é bilinear, não linear. A proposta de programação linear e os testes amostrais descritos como lineares ficam invalidados. Normalização válida m0=0,m4=1 reduz as câmaras v<0 a A: 0<y<x<z<1; B: 0<y<z<x<1; C: y<0<x<z<1; D: y<0<z<x<1. Duas condições internas (F2,F3) são automáticas. Ver M6/correcao_parametrizacao_bilinear_camaras_v_negativo.md.


**Correção crítica M6 — sinal do determinante radial (11/12/2026):** para P_i=(y_i m_i,y_i), [P_i,P_j]=y_i y_j(m_i−m_j). A fórmula anterior estava com sinal invertido, invalidando as quatro câmaras v<0 e a normalização recente. Dos sinais já estabelecidos resulta m4<m3<m2<m1<m0; normalizando m4=0,m0=1, a única ordem é 0<m3<m2<m1<1. Ver M6/correcao_critica_sinal_determinante_parametrizacao_radial.md. Nenhuma conclusão sobre A6 foi alterada.


**Retificação M6 (11/12/2026):** a correção do sinal radial também exigiu corrigir a leitura de q2. No regime v<0, as relações são m1<m0, m2>m1, m3<m2, m3<m0, com todos mi>m4. Após m4=0,m0=1, há cinco ordens estritas compatíveis, não uma. Ver M6/correcao_critica_sinal_determinante_parametrizacao_radial.md.


**M6 — sistema determinantal corrigido (11/12/2026):** normalizando m4=0,m0=1, temos 0<x=m1<1, 0<z=m3<1 e y=m2>x,z. Existem quatro ordens estritas (duas posições relativas x/z e dois regimes y<1 ou y>1). Quatro das nove condições internas distintas são automáticas; restam cinco desigualdades bilineares. Ver M6/sistema_corrigido_normalizado_quatro_ordens.md. A6 segue em aberto.


**M6 — certificado racional de admissibilidade (11/12/2026):** trajetória racional explícita com seis segmentos, todos os dez pares não consecutivos cruzando propriamente e dez pontos de cruzamento distintos. O funcional vale aproximadamente 0,15548756. A ordem de inclinações corrigida no regime analisado é m4<m2<m3<m0<m1. Documento: M6/certificado_racional_admissibilidade_dez_cruzamentos.md. A construção certifica admissibilidade e máximo combinatório, não resolve o ótimo angular.


**Complemento M6 (11/12/2026):** o certificado racional dos dez cruzamentos foi reforçado com os parâmetros afins exatos de cada interseção; todos os parâmetros dos dois segmentos pertencem a (0,1). Assim, a propriedade de cruzamento próprio está explicitamente certificada também pela localização interior.


**M6 — testemunha racional quase ótima (11/12/2026):** nova trajetória com seis segmentos e dez cruzamentos próprios distintos, certificada por coordenadas racionais decimais, parâmetros afins exatos e comparação exata dos dez senos. a(P)=0.8660253749169021..., com a(P)^2 racional explicitado em M6/testemunha_racional_quase_otima_086602537.md. Atualiza o limite inferior rigoroso de A6; o limite superior √3/2 e a questão da igualdade do supremo permanecem como antes. A otimização numérica por margens decrescentes não é prova analítica de uma família maximizante.


## Atualização M6 — 11/12/2026

A testemunha racional quase ótima está certificada em `M6/testemunha_racional_quase_otima_086602537.md`. O diagnóstico da estrutura geométrica está em `M6/estrutura_assintotica_testemunha_quase_otima.md`. A testemunha dá limite inferior rigoroso 0.8660253749169021..., mas não prova a igualdade (A_6=\sqrt3/2). O modelo-limite identificado tem três classes de direção separadas por 60° e degeneração (P_4\to P_2); ainda falta construir uma família admissível perturbativa e provar todas as desigualdades.


## Avanço adicional M6 — família interpolante

Família explícita racional (P(e)) admissível para todo (0<e\le1), com dez cruzamentos próprios e ausência de concorrência tripla provadas por determinantes polinomiais e contagem exata de raízes. Ver `M6/familia_interpolante_admissivel_limite_funcional.md` e script `M6/verificar_familia_interpolante.py`. Novo limite inferior (A_6\ge0.8660253749169611\ldots). A lacuna até (sqrt3/2) persiste; as direções-limite ainda não são exatamente equiespaçadas.


## Conclusão de M6 — 11/12/2026

**Teorema:** (A_6=\sqrt3/2), supremo não atingido. A família interpolante racional é admissível em todo (e\in(0,1]), conforme verificador simbólico; transformação linear invertível em (\mathbb Q(\sqrt3)) leva as três direções-limite a (0°,60°,120°), logo o funcional tende a (\sqrt3/2). Prova detalhada: `M6/prova_A6_raiz3_sobre_2_por_transformacao_linear.md`.


## Auditoria independente de M6 — 11/12/2026

A prova (A_6=\sqrt3/2), supremo não atingido, foi submetida a reprodução independente: os 40 determinantes de cruzamento e 20 determinantes de concorrência tripla não têm raízes em (0<e<1); segmentos não degenerados e pares consecutivos não colineares foram conferidos; os coeficientes da transformação linear foram recalculados exatamente. Relatório em `M6/auditoria_independente_prova_A6_raiz3_sobre_2.md`. A não atingibilidade depende da proibição de sobreposição colinear entre pares consecutivos, conforme definição geral vigente.
\n\n## Atualização de estado — M10 a M12 (11/12/2026)\n\n- **M10:** construção exata com \\(A_{10}=\\sin36^\\circ\\), máximo atingido. Verificador `M10/verificadores/verificar_A10.py` aprovado no CI do projeto (run 48881630372, etapa M10).\n- **M11:** construção exata com \\(A_{11}=1/2\\), máximo atingido. Verificador `M11/verificadores/verificar_A11.py` aprovado no mesmo run (etapa M11).\n- **M12:** cota superior \\(A_{12}\\leq1/2\\) e família-limite documentada. A prova de não atingibilidade foi retirada por falha lógica: colinearidade consecutiva não implica sobreposição. A atingibilidade permanece em aberto. Ver os dois arquivos de M12.\n- **CI:** run `48881630372` estava na etapa de auditoria da família-limite/testemunha M12 na última consulta; não declarar o workflow completo até resultado terminal.\n- **Apresentação/manuscrito:** esta atualização sincroniza o estado dos resultados, sem promover conjecturas a teoremas nem alterar `main`.\n

## Novo teorema — M=13 (11/12/2026)

Foi construída uma trajetória admissível de 13 segmentos que atinge a cota angular geral: \\(A_{13}=\\sin(\\pi/7)\\), com máximo atingido. A construção usa direções \\(\\theta_i=(i-1)\\pi/14\\) e offsets racionais para 13 retas-suporte. O verificador SymPy exato certifica 242 desigualdades estritas de incidência e 286 determinantes de triplas não nulos. Os 66 pares não consecutivos cruzam propriamente em pontos distintos.

Arquivos centrais:
- M13/teorema_A13_sin_pi_7.md — enunciado e prova.
- M13/verificadores/verificar_A13_exato.py — verificador algébrico exato.
- M13/auditoria_numerica_offsets_igualdade.md — retificação da auditoria anterior.
- M13/scripts/auditoria_offsets_lp.py — LP diagnóstico corrigido.

**Correção registrada:** a versão anterior do LP maximizava a margem e classificava unbounded como se fosse infeasible. Essa interpretação era incorreta. O resultado M13 agora está fundamentado na construção exata, não naquela classificação numérica.




## Novo teorema — M=14 (11/12/2026)

Foi encontrada uma construção admissível com 14 segmentos que atinge a cota angular geral:
\\[
A_{14}=\\sin(\\pi/7),
\\]
com máximo atingido. A construção usa 14 retas-suporte com direções \\(\\theta_i=(i-1)\\pi/14\\) e offsets racionais explícitos.

O verificador SymPy exato certifica 288 desigualdades estritas de incidência e 364 determinantes de triplas não nulos. Os endpoints livres das duas retas extremas são escolhidos além dos cruzamentos finitos correspondentes. Assim, todos os pares não consecutivos cruzam propriamente em pontos distintos.

Arquivos:
- `M14/teorema_A14_sin_pi_7.md` — construção, teorema e prova de otimalidade.
- `M14/verificadores/verificar_A14_exato.py` — verificador algébrico exato.

**Classificação:** resultado exato demonstrado por construção racional e certificados simbólicos. Auditoria bibliográfica de novidade ainda não realizada. Branch de integração atualizada; `main` não foi alterada.


## M=15 — busca de construção angular (11/12/2026)

A cota geral fornece A15 ≤ sin(π/8). Uma busca LP com direções θᵢ=(i−1)π/16 encontrou um padrão alternado interno e lados extremos (esquerdo 1, direito 0). Os offsets foram racionalizados e registrados em `M15/teorema_A15_candidato_sin_pi_8.md`; o verificador simbólico está em `M15/verificadores/verificar_M15.py`.

**Estado:** candidato, ainda não promovido a teorema. A avaliação numérica após racionalização encontrou 338 desigualdades estritas com margem mínima aproximada 0,9999999749 e 455 determinantes de triplas não nulos, mínimo aproximado 0,00044228. Esses diagnósticos não substituem certificação exata. O script exige `is_positive=True` e `is_zero=False` do SymPy para todos os casos; a execução bem-sucedida ainda precisa ser registrada. A busca cobriu o padrão alternado e quatro escolhas de extremos, não todos os padrões possíveis.


## Retificação e conclusão — M=15 (11/12/2026)

**O estado candidato registrado acima está superado.** A construção M15 foi promovida a resultado exato após auditoria intervalar racional e fechamento da tradução geométrica para segmentos finitos:

- (A_{15}=\sin(\pi/8)), com máximo atingido.
- 338/338 desigualdades de ordenação certificadas por intervalos racionais, com limites inferiores estritamente maiores que (67/100).
- 455/455 determinantes de triplas de suportes certificados por intervalos racionais que excluem zero; menor margem absoluta certificada aproximadamente (0,00044228269370006614).
- A trajetória finita é obtida tomando (P_i=L_i\cap L_{i+1}) para (i=1,\ldots,14) e escolhendo (P_0,P_{15}) suficientemente afastados nos suportes extremos. As 338 desigualdades garantem que todos os cruzamentos não consecutivos estão no interior dos segmentos correspondentes.
- Os determinantes não nulos excluem concorrências triplas; as direções distintas módulo (\pi) excluem paralelismo e coincidência dos suportes. Assim, os cruzamentos são distintos e não há sobreposição colinear.

Arquivos atualizados:
- `M15/teorema_A15_candidato_sin_pi_8.md` — agora contém o teorema e a demonstração completa.
- `M15/auditoria_intervalar_desigualdades.md` — auditoria geométrica e certificado integrado.
- `M15/verificadores/verificar_M15_completo.py` — verificador único, apenas biblioteca padrão Python.

Reprodução: `python M15/verificadores/verificar_M15_completo.py`.

**Limite do resultado:** não há classificação de todas as configurações extremizantes nem prova de unicidade. A auditoria bibliográfica sobre novidade continua pendente. Esta atualização está na branch `integracao/quarto-publicacoes`; `main` não foi alterada.


## Retificação e conclusão — M=16 (12/12/2026)

M16 foi fechado com testemunha explícita, verificação algébrica e intervalar reproduzível:

- A_16 = sin(pi/8), com máximo atingido.
- Direções theta_i=(i-1)pi/16, i=1,...,16.
- Offsets racionais registrados em `M16/teorema_A16_sin_pi_8.md`.
- 560/560 determinantes de triplas têm resto polinomial não nulo em Q[a], a=2cos(pi/16), cujo polinômio mínimo é a^8-8a^6+20a^4-16a^2+2.
- 182/182 desigualdades de ordenação nos suportes interiores foram certificadas por intervalos racionais.
- 28/28 cruzamentos não adjacentes nos suportes extremos foram certificados entre o vértice adjacente e o extremo livre de parâmetro t=2.
- A combinação dessas condições prova admissibilidade da trajetória finita e distinção dos cruzamentos.

Arquivos:
- `M16/teorema_A16_sin_pi_8.md`
- `M16/verificadores/verificar_M16_exato.py`

Reprodução: `python M16/verificadores/verificar_M16_exato.py` (requer SymPy).

A auditoria bibliográfica específica da novidade do funcional angular continua pendente. A atualização foi feita na branch `integracao/quarto-publicacoes`; `main` permanece intocada.


## M17 — candidato documentado, certificação pendente (12/12/2026)

Foi versionado `M17/experimento_candidato_e_pendencias.md` com a configuração de 17 suportes, os offsets racionais, a fórmula correta do parâmetro de interseção e o estado das verificações.

- 680 determinantes de triplas examinados por simplificação simbólica exata; nenhum foi identificado como zero. A reprodução independente em script ainda está pendente.
- 210 condições de ordenação interior passaram numericamente; menor folga observada aproximadamente 4.4082566321.
- Condições dos dois suportes extremos passaram numericamente para endpoints de parâmetros -10 e 10.
- As condições de ordenação e de extremos ainda não têm certificado rigoroso de sinal versionado.

**Classificação:** candidato, não teorema. A igualdade (A_{17}=\sin(\pi/9)) permanece condicional à certificação completa da admissibilidade. Não atualizar como resultado concluído até a execução integral de um verificador independente. Esta atualização está na branch `integracao/quarto-publicacoes`; `main` permanece intocada.


## Retificação crítica — M17 (12/12/2026)

A testemunha inicialmente documentada em `M17/experimento_candidato_e_pendencias.md` foi reavaliada com a fórmula geométrica exata do parâmetro de interseção e intervalos racionais para (a=2\cos(\pi/18)). A verificação encontrou apenas 30/210 condições interiores satisfeitas; 180 falham. Exemplo: no suporte L2, os vértices adjacentes têm parâmetros aproximados -0,0239225332 e 0,0394599455, mas a interseção com L4 ocorre em -0,3472963553, fora do segmento. A testemunha é inválida e não demonstra (A_{17}=\sin(\pi/9)).

Os 680 determinantes de triplas têm restos não nulos após redução exata módulo (a^6-6a^4+9a^2-3), mas isso apenas exclui concorrências triplas; não garante que os cruzamentos estejam nos segmentos. Ficam revogadas as alegações anteriores de que as 210 ordenações e as condições extremas passaram. M17 retorna à etapa de busca de uma nova testemunha admissível.


## Retificação e fechamento matemático — M17 (12/12/2026)

A configuração alternativa de 17 suportes, com direções theta_i=(i-1)pi/18 e offsets racionais
(0,-2,-0.499840,-1.214752,2,0.772553,2,0.499840,2,-2,-0.499840,-2,-1.051188,-2,-0.499840,-2,2),
foi submetida a uma reprodução independente das verificações algébricas exatas:

- 210/210 desigualdades de ordenação nos suportes interiores passaram;
- 680/680 determinantes de triplas de suportes foram não nulos;
- 62/62 comparações algébricas dos extremos passaram: duas posições dos vértices e 60 limites dos cruzamentos nos suportes extremos.

Os offsets decimais foram interpretados como racionais exatos. A reprodução independente usou SymPy e as expressões trigonométricas exatas. Importante: o código foi reconstituído a partir da lógica do verificador versionado; não foi possível executar diretamente o arquivo baixado do GitHub neste ambiente. Portanto, a reprodução confirma os cálculos, mas a execução direta do artefato versionado permanece pendente.

A construção define P_i=L_i cap L_{i+1} para i=1,...,16, P_0=X_1(-10) e P_17=X_17(10). Com as verificações acima, todos os pares não consecutivos cruzam propriamente, não há concorrência tripla e os pontos de cruzamento são distintos.

Como as direções são theta_i=(i-1)pi/18, o funcional vale sin(pi/9). Com a cota superior geral A_17<=sin(pi/9), conclui-se:

**Teorema M17:** A_17=sin(pi/9), com máximo atingido.

Documento: M17/teorema_A17_sin_pi_9.md.
Verificador versionado: M17/verificadores/verificar_M17_exato.py.

A auditoria bibliográfica da novidade do funcional angular permanece pendente. Esta atualização não altera main.


## Certificação independente M17 — 12/12/2026

A testemunha alternativa M17 foi certificada por implementação independente com intervalos racionais e aritmética `Fraction`:

- 680/680 determinantes de triplas excluem zero;
- 210/210 ordenações interiores estritas;
- 62/62 comparações de vértices e extremos finitos;
- margens inferiores mínimas: determinantes 0.018178100634281345; ordenações 11.822381633237121; extremos 4.152391199673826.

Conclusão: a construção é admissível e atinge a cota angular, portanto `A17=sin(pi/9)`, máximo atingido.

Artefatos:
- `M17/verificadores/verificar_M17_intervalar_independente.py` — novo verificador independente, biblioteca padrão;
- `M17/auditoria_intervalar_racional_independente_2026-12-12.md` — método, resultados e proveniência.

**Proveniência:** a implementação independente equivalente foi executada nesta sessão. O novo arquivo versionado deve ainda ser executado diretamente em uma reprodução limpa. A execução do verificador SymPy original continua sem confirmação por exceder o limite de tempo. M18 permanece em aberto. `main` não foi alterada.


## M18 — construção racional certificada (12/12/2026)

Nova construção com 18 suportes de direções `theta_i=(i-1)pi/18` e offsets racionais:
`(0,-3,2.385501,-2.296713,2.375440,-1.423845,2.002497,-1.011884,2.767877,-1.081527,1.642275,-1.571453,1.970753,-1.353429,1.799922,-1.167768,3,0)`.
Extremos nos parâmetros `t=-10` e `t=20`.

Certificação intervalar racional independente:
- 816/816 determinantes de triplas excluem zero;
- 240/240 cruzamentos nos suportes internos estritamente entre vértices (480 desigualdades escalares);
- 34/34 desigualdades dos extremos finitos estritas.

Conclusão: construção admissível que atinge a separação angular `pi/9`; com a cota geral, `A18=sin(pi/9)`, máximo atingido.

Artefatos:
- `M18/verificadores/verificar_M18_intervalar_racional.py`
- `M18/auditoria_certificacao_intervalar_racional_2026-12-12.md`

Ressalva de reprodução: a implementação intervalar equivalente foi executada nesta sessão; o script recém-versionado ainda deve ser executado diretamente em ambiente limpo. A pista histórica `c18=0.1` não foi recuperada nem utilizada. `main` permanece intocada.


## M20 — construção racional certificada (12/12/2026)

Construção com 20 suportes igualmente espaçados, offsets racionais
`(0,-2.0002173,0.31148301,-1.9927603,0.29839817,-2.02791376,0.29105912,-1.99968357,0.3026742,-2.00485254,0.33445253,-1.99229475,0.51963967,-1.9566011,0.9074325,-1.11969173,1.85908737,-0.07660003,1.98449975,0.5)`, e extremos nos parâmetros -10 e +15.

Certificação intervalar racional independente executada nesta sessão:
- 1.140/1.140 determinantes de triplas excluem zero;
- 306 cruzamentos internos, 612/612 desigualdades de ordenação estritas;
- 38/38 desigualdades nos suportes extremos.

Margens mínimas aproximadas: determinantes 0.0030672879572368143; ordenações 3.2257494815815075; extremos 3.5780239076686615. As decisões de sinal foram tomadas por intervalos racionais; os decimais de margem são apenas apresentação.

Conclusão: construção admissível que atinge a separação angular `pi/10`; logo `A20=sin(pi/10)`, máximo atingido.

Artefatos:
- `M20/verificadores/verificar_M20_intervalar_racional.py`
- `M20/auditoria_certificacao_intervalar_racional_2026-12-12.md`

Ressalva: a implementação equivalente foi executada nesta sessão; o arquivo versionado ainda deve passar por execução direta em ambiente limpo. `main` intacta.


## Retificação de consistência — 13/12/2026

A tabela de estado por caso e a seção “Resultado geral angular” acima são a referência vigente para o funcional \(A_M\). As atualizações datadas e append-only abaixo preservam o histórico de investigação; quando contiverem afirmações incompatíveis com o teorema geral, devem ser lidas como registros de hipóteses anteriores, não como estado atual.

Em particular, as antigas alegações de que as construções igualmente espaçadas para M=10, 14, 16, 18 e 20 atingiam a cota superior estavam erradas. Para \(M=2n\), a sequência \(\theta_i=(i-1)\pi/(2n)\) tem um par não consecutivo de extremidades \((S_1,S_M)\) cuja distância projetiva é \(\pi/(2n)\), e não \(\pi/n\). Assim, as configurações certificadas podem preservar valor como realizações geométricas e certificados de admissibilidade, mas não atingem \(A_M=\sin(\pi/n)\). As correções individuais estão registradas nos documentos M10, M14, M16, M18 e M20.

**Limites de validação:** o teorema está demonstrado nos documentos internos do projeto, mas ainda não recebeu revisão matemática independente formal. A auditoria bibliográfica permanece preliminar; não se reivindicam originalidade, novidade ou prioridade científica. A CI verifica regressões computacionais finitas dos scripts codificados e não substitui a prova analítica, revisão independente ou auditoria bibliográfica.
