# Caso M=6

**Resultado atualizado (11/12/2026):** (A_6=\sqrt3/2), supremo não atingido. Prova construtiva em `prova_A6_raiz3_sobre_2_por_transformacao_linear.md`. Há agora uma testemunha racional admissível com dez cruzamentos e funcional 0.8660253749169021..., dando o limite inferior certificado indicado abaixo.

## Estado consolidado após a prova por transformação linear — 11/12/2026

**Resultado vigente:** sob a definição de admissibilidade que proíbe sobreposição colinear também entre segmentos consecutivos,
\[
A_6=\frac{\sqrt3}{2},
\qquad\text{o supremo não é atingido.}
\]

A prova combina o limite superior angular universal, a família interpolante racional admissível e uma transformação linear invertível que leva as três direções-limite às classes projetivas \(0,\pi/3,2\pi/3\). A auditoria independente reproduziu os 40 determinantes de cruzamento e os 20 determinantes de concorrência tripla; também verificou não degeneração dos segmentos e não colinearidade dos pares consecutivos.

- Prova consolidada: [prova_A6_raiz3_sobre_2_por_transformacao_linear.md](prova_A6_raiz3_sobre_2_por_transformacao_linear.md).
- Auditoria independente: [auditoria_independente_prova_A6_raiz3_sobre_2.md](auditoria_independente_prova_A6_raiz3_sobre_2.md).
- Família e construção: [familia_interpolante_admissivel_limite_funcional.md](familia_interpolante_admissivel_limite_funcional.md).
- Verificador ampliado: [verificar_familia_interpolante.py](verificar_familia_interpolante.py).

**Nota histórica:** as entradas posteriores neste README que dizem que a igualdade ou a existência de sequência quase ótima permanecia em aberto registram corretamente o estado anterior à prova de 11/12/2026. Devem ser lidas como histórico de investigação, não como classificação atual. A versão ampliada foi recuperada diretamente deste branch e executada localmente em ambiente Python com SymPy; todas as verificações adicionais passaram. O teste não foi realizado em checkout Git limpo, portanto essa condição específica não é reivindicada.

## Experimento de 1.000 trajetórias inteiras — 06/12/2026

O código e o relatório JSON estão versionados em [experimentos](experimentos/README.md). O CSV bruto foi recuperado e auditado localmente, mas sua incorporação como artefato bruto ao Git ainda precisa ser concluída; não considerar a cópia local como preservação permanente no repositório.

- Arquivo: `resultados_M6_1000_trajetorias.csv`
- Tamanho: 328.330 bytes.
- SHA-256: `7cb63684989253c337503ccf341bd9ab28c3dd3529c6297207132b03a8e0ade2`.
- 1.000 registros de dados + cabeçalho, 5 colunas. Cabeçalho confirmado: `trial`, `pair_crossings`, `distinct_points`, `vertices`, `intersections`.
- Duas cópias recuperadas têm hashes idênticos.
- Script SHA-256: `b7caa5feece9d8c9e0eea23629c57df6afac82e4818f3173668679a6d47e518d`.
- Relatório JSON SHA-256: `e550ab2091dff1ff137dbee79868733a3d95386ed829411cc26a2633708d394d`.

Parâmetros: 6 segmentos, 1.000 tentativas, semente `20261206`, coordenadas inteiras em [-1000,1000]. A tentativa 912 realiza os dez cruzamentos próprios possíveis. Média: 2,37 cruzamentos por trajetória.

A trajetória da tentativa 912 tem separação angular mínima aproximada 0,6421138102830419, no par (S4,S6). Portanto, o experimento maximiza quantidade de cruzamentos, não o funcional angular.

## Candidato reportado com a(P)=0,86598 — 09/12/2026

Ver [auditoria do candidato](auditoria_candidato_086598.md). Foram recuperados apenas vértices arredondados a três casas e direções reportadas. Ao usar esses arredondamentos como coordenadas exatas, alguns parâmetros de interseção ficam fora de (0,1). Isso não invalida a construção original, mas mostra que os dados arredondados não a certificam. Coordenadas originais com precisão integral e verificador permanecem pendentes.

**Não confundir os dois estudos.** Nenhum deles demonstra o valor ótimo A_6.


## Revalidação independente do CSV — 10/12/2026

O arquivo recuperado em outro chat tem tamanho de 328.330 bytes e SHA-256 idêntico ao artefato histórico já registrado acima. Uma auditoria independente com `fractions.Fraction` reconstituiu os parâmetros de cada cruzamento e verificou interioridade estrita, pares não consecutivos, coordenadas racionais exatas, ausência de pontos repetidos e consistência das contagens em todos os 1.000 registros. Resultado: 1.000/1.000 trajetórias aprovadas e 2.370 interseções próprias verificadas. Relatório: [auditoria_revalidacao_csv_1000_2026-12-10.md](auditoria_revalidacao_csv_1000_2026-12-10.md).

A revalidação confirma a integridade do experimento, mas não determina (A_6). O CSV bruto ainda precisa ser incorporado ao Git; o relatório não substitui o arquivo de dados.


## Novo limite superior angular universal — 10/12/2026

Foi demonstrado, sem hipóteses sobre coordenadas ou construção específica, que
\[
A_6\le\frac{\sqrt3}{2}.
\]
A prova considera o trio de segmentos não consecutivos \(S_1,S_3,S_5\): três direções projetivas no círculo de comprimento angular \(\pi\) possuem algum par a distância angular no máximo \(\pi/3\), cujo seno absoluto é no máximo \(\sqrt3/2\). O mesmo raciocínio aplicado a \(S_2,S_4,S_6\) fornece condição necessária adicional para igualdade: os três segmentos ímpares e os três pares devem, separadamente, ter direções equiespaçadas módulo \(\pi\).

Demonstração e escopo: [limite_superior_A6_raiz3_2.md](limite_superior_A6_raiz3_2.md).

**Classificação:** limite superior universal demonstrado. Não prova atingibilidade, não prova que \(A_6\) seja igual ao limite e não valida o candidato histórico reportado como 0,86598. Permanecem em aberto a compatibilidade geométrica das condições de igualdade e a recuperação das coordenadas originais desse candidato.


## Não atingibilidade do limite superior — 10/12/2026

Foi demonstrado por contradição que nenhuma trajetória admissível de seis segmentos atinge exatamente \(\sqrt3/2\). Se a igualdade ocorresse, os quatro trios independentes (1,3,5), (1,3,6), (1,4,6) e (2,4,6) teriam de ser equiespaçados no círculo projetivo. A unicidade da terceira direção força \(S_1\parallel S_2\), \(S_3\parallel S_4\) e \(S_5\parallel S_6\). Em particular, \(S_3,S_4\) seriam colineares consecutivos; como seus interiores não podem se sobrepor, \(S_1\) não poderia cruzar propriamente ambos, embora os pares (1,3) e (1,4) devam cruzar.

Demonstração: [nao_atingibilidade_limite_raiz3_2.md](nao_atingibilidade_limite_raiz3_2.md).

**Conclusão precisa:** \(A_6\le\sqrt3/2\), e nenhum elemento admissível atinge esse limite. Isso não decide se o supremo é igual ao limite ou estritamente menor. A prova depende da regra de admissibilidade que proíbe sobreposição colinear também para segmentos consecutivos; essa hipótese deve permanecer explícita na definição formal.


## Estabilidade angular perto do limite — 10/12/2026

Provado que, se \(a(P)\ge\sqrt3/2-\varepsilon\), com \(0\le\varepsilon<(\sqrt3-\sqrt2)/2\), então os três pares consecutivos satisfazem
\[
d_\pi(\theta_1,\theta_2),\ d_\pi(\theta_3,\theta_4),\ d_\pi(\theta_5,\theta_6)\le6\varepsilon.
\]
A prova usa um lema de estabilidade para três direções no círculo projetivo e a estimativa \(\pi-3\arcsin(\sqrt3/2-\varepsilon)\le6\varepsilon\). A constante 6 é explícita, mas não se afirma que seja ótima. Trata-se de condição necessária; não constrói uma família admissível nem determina \(A_6\). Ver [estabilidade_angular_perto_raiz3_2.md](estabilidade_angular_perto_raiz3_2.md).


## Colapso relativo dos pontos de cruzamento — 10/12/2026

Foi provada uma identidade exata para duas retas que passam por um vértice comum e cruzam uma transversal. Combinada à estabilidade angular, ela mostra que, se \(a(P)\ge\sqrt3/2-\varepsilon\), então, para cada par consecutivo \((S_1,S_2),(S_3,S_4),(S_5,S_6)\), há uma transversal não consecutiva que cruza ambos e os dois cruzamentos satisfazem
\[
|X_i-Y_i|\le\frac{6\varepsilon}{(\sqrt3/2-\varepsilon)^2}d(V_i,T_i).
\]
Assim, a separação entre esses cruzamentos tende a zero relativamente à distância do vértice comum à reta transversal, quando \(\varepsilon\to0\). Não há limite absoluto sem controle de escala. Ver [colapso_relativo_pontos_cruzamento.md](colapso_relativo_pontos_cruzamento.md).

**Refinamento:** normalizando a trajetória pelo diâmetro dos vértices \(D\), vale também \(|X_i-Y_i|/D\le6\varepsilon/(\sqrt3/2-\varepsilon)^2\). Portanto, os pares de cruzamentos selecionados colapsam em distância absoluta na normalização de diâmetro 1. Isso não identifica o ponto-limite.


## Obstrução compacta a sequências quase ótimas — 10/12/2026

Provado que não pode existir sequência admissível normalizada por diâmetro, com \(a(P^{(n)})\to\sqrt3/2\), se todos os comprimentos dos seis segmentos permanecerem uniformemente positivos e os cruzamentos selecionados com as transversais permanecerem uniformemente afastados das extremidades dos segmentos. A prova combina estabilidade angular, colapso normalizado dos cruzamentos e compactação. Portanto, qualquer sequência quase ótima, se existir, precisa degenerar: algum segmento pode encurtar até zero ou algum cruzamento selecionado pode se aproximar de uma extremidade. Ver [obstrucao_compacta_sequencias_quase_otimas.md](obstrucao_compacta_sequencias_quase_otimas.md).

**Corolário refinado:** para qualquer sequência com \(a(P^{(n)})\to\sqrt3/2\), o mínimo entre os seis comprimentos de segmentos e as margens dos parâmetros dos cruzamentos selecionados até as extremidades tem liminf zero. Assim, ao longo de alguma subsequência, pelo menos uma dessas quantidades tende a zero. Isso não identifica qual degeneração ocorre. Ver o corolário em `obstrucao_compacta_sequencias_quase_otimas.md`.

## Obstrução à degeneração por extremidades — 10/12/2026

Refinamento do teorema de compactação: se uma sequência M6 normalizada satisfaz \(a(P^{(n)})\to\sqrt3/2\) e todos os seis segmentos têm comprimento uniformemente positivo, então surge uma contradição mesmo sem supor que os cruzamentos estejam afastados das extremidades. A separação angular entre a transversal \(S_1\) e \(S_3,S_4\) exclui o caso em que os dois cruzamentos colapsam no vértice comum. Portanto, qualquer sequência quase ótima, se existir, precisa ter algum comprimento de segmento tendendo a zero ao longo de uma subsequência. Ver [obstrucao_extremidades_por_separacao_angular.md](obstrucao_extremidades_por_separacao_angular.md). A conclusão depende da proibição de sobreposição colinear também para pares consecutivos.

## Propagação da degeneração — 10/12/2026

Se \(S_1\to0\) numa sequência quase ótima M6, os quatro cruzamentos de \(S_1\) com \(S_3,S_4,S_5,S_6\) ficam mutuamente próximos. Aplicando a obstrução local aos pares consecutivos \((S_3,S_4)\) e \((S_5,S_6)\), ambos cruzados por \(S_1\), segue que \(\min(|S_3|,|S_4|)\to0\) e \(\min(|S_5|,|S_6|)\to0\). É uma propagação necessária, não uma contradição. Ver [propagacao_degeneracao_segmento_curto.md](propagacao_degeneracao_segmento_curto.md).


## Classificação inicial dos padrões de degeneração — 10/12/2026

Se \(S_1\to0\), a propagação exige que pelo menos um de \(S_3,S_4\) e pelo menos um de \(S_5,S_6\) também tendam a zero. Os quatro padrões mínimos são \(\{1,3,5\},\{1,3,6\},\{1,4,5\},\{1,4,6\}\), sem afirmar que os demais comprimentos permaneçam positivos. No padrão especial em que \(S_1,S_3,S_5\to0\), os cruzamentos entre os ímpares convergem a um ponto comum C; os segmentos pares passam a distância tendendo a zero de C e seus cruzamentos mútuos também convergem a C. Isso descreve uma configuração-limite singular, mas não contradiz a admissibilidade dos termos finitos. Documento: [classificacao_inicial_padroes_degeneracao.md](classificacao_inicial_padroes_degeneracao.md). A6 continua em aberto.


## Análise de primeira ordem da configuração-limite — 10/12/2026

No padrão \(S_1,S_3,S_5\to0\), os cruzamentos entre os ímpares convergem a C. Como S2 cruza S5, S4 cruza S1 e S6 cruza S1, os três segmentos pares também se aproximam de C. Seus cruzamentos mútuos convergem a C, pois suas direções-limite são distintas. Assim, todos os segmentos contêm C em seus limites (nos pares, possivelmente como extremidade). A compactação de ordem zero não gera contradição: a concorrência é apenas limite, e pontos distintos podem convergir ao mesmo ponto. O próximo passo é comparar taxas e sinais orientados via determinantes. Documento: [analise_primeira_ordem_configuracao_limite.md](analise_primeira_ordem_configuracao_limite.md).


## Propagação pelos vértices no padrão {1,3,5} — 10/12/2026

Se S1,S3,S5→0 e os seis primeiros vértices P0,...,P5 convergem a C, então os segmentos intermediários S2=P1P2 e S4=P3P4 também tendem a zero. Assim, S1,...,S5 degeneram. Pela normalização por diâmetro, S6 é o único segmento macroscópico (seu comprimento tende a 1, após subsequência). Os quatro cruzamentos obrigatórios de S6 com S1,...,S4 convergem a P5, de modo que seus parâmetros ao longo de S6 tendem a zero, embora permaneçam interiores em cada trajetória. Isso não é contradição: parâmetros estritamente positivos podem tender a zero. Documento: [propagacao_pelos_vertices_padrao_135.md](propagacao_pelos_vertices_padrao_135.md).


## Sinais orientados da cadeia curta em relação a S6 — 10/12/2026

Ao tomar a reta-suporte de S6 como eixo horizontal e P5 como origem, os cruzamentos próprios S_i∩S6 (i=1,...,4) impõem a alternância de semiplanos P0:+, P1:-, P2:+, P3:-, P4:+, P5:0. Os quatro cruzamentos com S6 têm abscissas distintas em cada trajetória, embora possam convergir no limite. A quase paralelidade de S5 e S6 implica que P4 se aproxima relativamente do eixo, mas não elimina o sinal estrito de y4 em cada configuração finita. A alternância não determina a ordem dos cruzamentos nem produz contradição. Ver [sinais_orientados_cadeia_curta_reta_S6.md](sinais_orientados_cadeia_curta_reta_S6.md).


## Orientação relativa de S5 e S6 no padrão {1,3,5} — 11/12/2026

Os cruzamentos próprios de S1,S2,S3 com ambos S5 e S6, junto à estabilidade angular (S_i separados angularmente de S5/S6) e à convergência das direções de S5,S6, impõem que os vetores orientados P4→P5 e P5→P6 se tornem opostos. De fato, os dois cruzamentos de cada S_i distam o(|S5|), e o cruzamento em S6 está na semirreta positiva P5→P6 enquanto o cruzamento em S5 está na semirreta P5→P4. Restrição necessária, não contradição. Ver [orientacao_oposta_S5_S6_padrao_135.md](orientacao_oposta_S5_S6_padrao_135.md).


### Correção/fortalecimento da estimativa S5-S6 — 11/12/2026

A lei dos senos fornece a estimativa relativa exata |X_i-Y_i|/|P5Y_i| = |sin angle(S5,S6)|/|sin angle(S_i,S6)| → 0 para i=1,2,3. Assim, a orientação oposta dos vetores P4→P5 e P5→P6 segue mesmo se os cruzamentos em S5 se aproximarem de P5 em escala arbitrariamente pequena. A projeção central de centro P5 preserva a ordem dos pontos correspondentes nos dois segmentos; isso não fixa, por si só, a ordem dos índices. Documento atualizado: [orientacao_oposta_S5_S6_padrao_135.md](orientacao_oposta_S5_S6_padrao_135.md).


## Correção de auditoria — ordem dos cruzamentos S5/S6 — 11/12/2026

Foi retirada a afirmação de que a correspondência Y_i=S_i∩S5 ↔ X_i=S_i∩S6 preserva a ordem por projeção central de centro P5. Como P5 pertence às duas retas-suporte, essa projeção é degenerada. A estimativa relativa |X_i−Y_i|/|P5Y_i|→0 e a orientação oposta dos vetores P4→P5 e P5→P6 permanecem válidas. Qualquer relação de ordem deverá ser demonstrada diretamente por determinantes. Ver [orientacao_oposta_S5_S6_padrao_135.md](orientacao_oposta_S5_S6_padrao_135.md).


## Sistema determinantal do padrão {1,3,5} — 11/12/2026

Fixando P5=(0,0) e S6 como eixo horizontal, os cruzamentos S1,...,S4 com S6 impõem y0>0, y1<0, y2>0, y3<0, y4>0. Os seis cruzamentos internos da cadeia curta são expressos por doze desigualdades estritas usando D(A,B,C)=det(B−A,C−A), com critério de sinais opostos em cada par de extremos. Os quatro interceptos com S6 têm abscissas xi_i=(x_{i−1}y_i−x_i y_{i−1})/(y_i−y_{i−1}), distintas dois a dois. Essa é uma formulação algébrica exata, ainda sem prova de inconsistência. Ver [sistema_determinantes_cruzamentos_padrao_135.md](sistema_determinantes_cruzamentos_padrao_135.md).


## Redução dos sinais dos cruzamentos com S5 — padrão {1,3,5} (11/12/2026)

Para i=1,2,3, o cruzamento próprio de Si=P_{i-1}P_i com S5=P4P5, onde P5=(0,0), equivale exatamente a
[
D(P_{i-1},P_i,P_4)[P_{i-1},P_i]<0,qquad
[P_{i-1},P_4][P_i,P_4]<0.
]
Definindo h_j=[P_j,P4], a segunda família implica h0,h1,h2,h3 não nulos e alternados em sinal. Assim, P0,P1,P2,P3 alternam os semiplanos da reta-suporte de S5, além da alternância dos semiplanos da reta S6 já conhecida. A primeira família de desigualdades continua essencial e não foi eliminada. É uma redução exata de sinais, não uma contradição assintótica; A6 permanece em aberto. Ver [reducao_sinais_cruzamentos_com_S5_padrao_135.md](reducao_sinais_cruzamentos_com_S5_padrao_135.md).


## Limites de magnitude dos determinantes consecutivos — padrão {1,3,5} (11/12/2026)

Com h_j=[P_j,P4] e q_i=[P_{i−1},P_i], a condição de cruzamento próprio Si∩S5 fornece exatamente
[
q_i(q_i+h_{i-1}-h_i)<0,quad i=1,2,3.
]
Como h_{i−1}h_i<0, segue
[
operatorname{sgn}(q_i)=-operatorname{sgn}(h_{i-1}),qquad
0<|q_i|<|h_{i-1}|+|h_i|.
]
Assim q1,q2,q3 também alternam de sinal. A desigualdade é exata, mas não dá cota uniforme isolada porque os h_j podem degenerar em taxas distintas. Ver [limites_magnitude_determinantes_consecutivos_padrao_135.md](limites_magnitude_determinantes_consecutivos_padrao_135.md). Não há contradição assintótica; A6 segue em aberto.


## Sistema interno integrado e identidade de Plücker — padrão {1,3,5} (11/12/2026)

Foram expressos os cruzamentos S1∩S3, S1∩S4 e S2∩S4 por seis desigualdades estritas nas variáveis q1,q2,q3,h0,...,h3 e u=r02,v=r03,w=r13. As três variáveis auxiliares obedecem à identidade exata de Plücker
[
q_1q_3-u w+v q_2=0.
]
A identidade mostra que u,v,w não são independentes e deve ser combinada às desigualdades de cruzamento, aos limites de magnitude dos q_i e às duas alternâncias de semiplanos. Ainda não foi demonstrada incompatibilidade assintótica. Documento: [sistema_interno_com_relacao_plucker_padrao_135.md](sistema_interno_com_relacao_plucker_padrao_135.md). A6 permanece em aberto.


## Redução de sinais com Plücker — padrão {1,3,5} (11/12/2026)

Fixando h0>0, escrevemos h=(a0,−a1,a2,−a3) e q=(−p1,p2,−p3), com todos positivos. As condições internas dão:
[
w>v+p_1,quad w>p_2-p_3,quad w>a_3-a_1,
]
[
v<a_0+a_3,quad u>p_2-p_1,quad u>v+p_3.
]
A identidade de Plücker é uw=p1p3+p2v. Não se conclui que u,w ou v tenham sinal absoluto fixo; portanto, ainda não há contradição. Documento: [reducao_sinais_sistema_interno_plucker_padrao_135.md](reducao_sinais_sistema_interno_plucker_padrao_135.md).


Refinamento: no regime v≥0, a identidade de Plücker e as cotas u>v+p3, w>v+p1 implicam v(p2−v−p1−p3)>0. Portanto v=0 é impossível e v>0 exige p2>v+p1+p3. O regime v<0 permanece sem classificação.


## Regime v<0: inclinações radiais e partição de Plücker (11/12/2026)

Com m_i=x_i/y_i, as alternâncias dos y_i e h_i implicam m_i<m4 para i=0,1,2,3. Os sinais q1<0,q2>0,q3<0 dão m1>m0, m1>m2 e m3>m2. Além disso, v<0 equivale a m3>m0. Escrevendo t=−v>0, Plücker dá uw=p1p3−p2t, separando três regimes: u,w com mesmo sinal, produto zero ou sinais opostos, conforme t seja menor, igual ou maior que p1p3/p2. Ainda não há contradição. Documento: [regime_v_negativo_ordenacao_inclinacoes_padrao_135.md](regime_v_negativo_ordenacao_inclinacoes_padrao_135.md).


## Classificação das ordens de inclinações no regime v<0 (11/12/2026)

As restrições m1>m0, m1>m2, m3>m2 e m3>m0 deixam duas comparações livres: m2 versus m0 e m3 versus m1. Resultam quatro ordens: (A) m0<m2<m1<m3, (B) m0<m2<m3<m1, (C) m2<m0<m1<m3, (D) m2<m0<m3<m1. A e D dão uw>0 e exigem t=−v<p1p3/p2; B e C dão uw<0 e exigem t>p1p3/p2. Nenhum caso foi eliminado. Ver [classificacao_ordens_inclinacoes_regime_v_negativo.md](classificacao_ordens_inclinacoes_regime_v_negativo.md).


## Parametrização dos fatores geométricos nas câmaras v<0 (11/12/2026)

Com (y=(A,-B,C,-D,E)), A,...,E>0, cada menor é (r_{ij}=y_i y_j(m_j-m_i)). As expressões q1,q2,q3,u,v,w,h0,...,h3 foram escritas explicitamente em inclinações e módulos. Para inclinações fixadas, todos os fatores das condições internas são lineares em A,...,E, permitindo testar viabilidade estrita por programação linear. Busca aleatória encontrou testemunhos numéricos para as câmaras A e C, mas não B e D; isso não prova inviabilidade dessas últimas nem certifica admissibilidade completa. Documento: [fatores_geometricos_ordens_inclinacoes_regime_v_negativo.md](fatores_geometricos_ordens_inclinacoes_regime_v_negativo.md).


## Auditoria de reprodutibilidade das câmaras v<0 (11/12/2026)

Correção: os testemunhos numéricos A/C anunciados anteriormente não foram reproduzidos ao impor simultaneamente todos os sinais dos fatores lineares. A afirmação está retirada. Testes amostrais de viabilidade não produziram margem positiva nas amostras concluídas; a câmara D não foi concluída. Isso não prova inviabilidade geral de nenhuma câmara. Documento: [auditoria_reprodutibilidade_viabilidade_linear_camaras_v_negativo.md](auditoria_reprodutibilidade_viabilidade_linear_camaras_v_negativo.md).


## Correção algébrica — sistema bilinear nas câmaras v<0 (11/12/2026)

A proposta anterior de programação linear direta estava errada: menores como q1=−AB(m1−m0) e h0=AE(m4−m0) são bilineares nos módulos. Foi introduzida a normalização válida m0=0,m4=1, com câmaras A: 0<y<x<z<1; B: 0<y<z<x<1; C: y<0<x<z<1; D: y<0<z<x<1. As condições F2 e F3 do sistema interno são automáticas. Documento: [correcao_parametrizacao_bilinear_camaras_v_negativo.md](correcao_parametrizacao_bilinear_camaras_v_negativo.md). A alegação anterior de testes lineares fica invalidada.


## Correção crítica: sinal do determinante radial (11/12/2026)

Para P_i=(y_i m_i,y_i), o determinante correto é [P_i,P_j]=y_i y_j(m_i−m_j), e não y_i y_j(m_j−m_i). A parametrização recente das câmaras v<0 e suas quatro ordens ficam invalidadas. Recalculando com os sinais previamente estabelecidos, resulta m4<m3<m2<m1<m0; normalizando m4=0,m0=1, resta a única ordem 0<m3<m2<m1<1. Nenhuma conclusão de viabilidade foi feita. Documento: [correcao_critica_sinal_determinante_parametrizacao_radial.md](correcao_critica_sinal_determinante_parametrizacao_radial.md).


**Retificação da correção do sinal radial (11/12/2026):** além de corrigir [Pi,Pj]=yi yj(mi−mj), também foi corrigida a leitura de q2. As relações corretas são m1<m0, m2>m1, m3<m2, e v<0 implica m3<m0; com m4=0,m0=1 restam cinco ordens estritas, listadas em [correcao_critica_sinal_determinante_parametrizacao_radial.md](correcao_critica_sinal_determinante_parametrizacao_radial.md). A afirmação intermediária de uma única ordem foi retirada.


## Sistema determinantal corrigido: quatro ordens e cinco desigualdades (11/12/2026)

Com [Pi,Pj]=yi yj(mi−mj), normalizando m4=0,m0=1, as condições são 0<x=m1<1, 0<z=m3<1, y=m2>x,z. Há quatro ordens estritas, conforme y<1 ou y>1 e x<z ou z<x. Das nove expressões distintas do sistema interno, F2,F3,F6,F7 são automáticas; restam F1>0,F4>0,F5<0,F8<0,F9>0. Documento: [sistema_corrigido_normalizado_quatro_ordens.md](sistema_corrigido_normalizado_quatro_ordens.md).


## Certificado racional de admissibilidade M6 — dez cruzamentos próprios (11/12/2026)

Foi construída e verificada por determinantes racionais a trajetória:
P0=(27/4,15/2), P1=(−27/2,−27/2), P2=(63/10,9), P3=(−17/600,−1/30), P4=(0,61), P5=(0,0), P6=(−2,0).
Os dez pares não consecutivos cruzam propriamente; os dez pontos de cruzamento são distintos, excluindo concorrência tripla. A parametrização normalizada é m4=0,m1=1 e 0<m2=7/10<m3=17/20<m0=9/10<1. O funcional desta construção é aproximadamente 0,15548756. Documento com todos os determinantes e pontos exatos: [certificado_racional_admissibilidade_dez_cruzamentos.md](certificado_racional_admissibilidade_dez_cruzamentos.md).

**Retificação:** a dedução anterior dos sinais q_i estava invertida. No regime v<0, a ordem correta é m4<m2<m3<m0<m1. Os documentos de quatro câmaras e de cinco desigualdades foram marcados como superados.


**Complemento do certificado (11/12/2026):** foram acrescentados os vinte parâmetros afins racionais (t,s) das dez interseções. Todos estão estritamente em (0,1), confirmando que os cruzamentos ocorrem no interior dos segmentos. Ver seção 6 de [certificado_racional_admissibilidade_dez_cruzamentos.md](certificado_racional_admissibilidade_dez_cruzamentos.md).


## Nova testemunha racional quase ótima — 11/12/2026

Foi recuperada a geometria próxima do candidato histórico e realizada nova otimização com restrições de interioridade. Uma solução foi racionalizada em decimais finitos exatos e revalidada por frações: dez cruzamentos próprios, todos os parâmetros interiores, dez pontos distintos. O funcional certificado é
\[
a(P)^2=\frac{108542578294292417667828239826768947045851365051001}{144723447373960613168090197484072760772692640918850},\quad a(P)\approx0.8660253749169021.
\]
Isso melhora o candidato histórico 0,86598 e fornece um limite inferior rigoroso para A6. A busca numérica com margens decrescentes é apenas evidência exploratória; não prova A6=√3/2. Documento completo: [testemunha_racional_quase_otima_086602537.md](testemunha_racional_quase_otima_086602537.md).


## Testemunha racional quase ótima e estrutura assintótica — 11/12/2026

- Certificado exato: `testemunha_racional_quase_otima_086602537.md`.
- Funcional: (a(P)=0.8660253749169021\ldots), com dez cruzamentos próprios distintos e verificação racional exata.
- Limite: (0.8660253749169021\ldots\le A_6\le\sqrt3/2).
- Diagnóstico geométrico: `estrutura_assintotica_testemunha_quase_otima.md`. Os vetores agrupam-se em três classes de direção separadas por 60°, com pares consecutivos quase paralelos módulo 180°; além disso (P_2\) e (P_4\) distam aproximadamente (1.07\times10^{-6}).
- O modelo de três direções e retorno (S_3+S_4\to0) é apenas um ansatz-limite não admissível; a família perturbativa ainda precisa ser construída e provada.


## Família interpolante admissível — 11/12/2026

Foi construída uma família explícita (P(e)), com coordenadas racionais afins em (e), que recupera a testemunha em (e=1) e converge a uma configuração degenerada em (e\to0^+). Os 10 pares não consecutivos cruzam propriamente em todo (0<e\le1), e os 20 determinantes de concorrência tripla não têm raízes em ((0,1)), verificados simbolicamente. Documentos: `familia_interpolante_admissivel_limite_funcional.md`; verificador: `verificar_familia_interpolante.py`.

A família melhora o limite inferior para (A_6\ge0.8660253749169611\ldots), ainda abaixo de (sqrt3/2) por cerca de (2.88675\times10^{-8}). Ela não prova a igualdade. O limite angular da família é determinado pelas três direções racionais fixas (S_1,S_3,S_5), que não são exatamente equiespaçadas.


## Teorema final de M6 — 11/12/2026

Foi construída uma transformação linear invertível (T) que leva as três direções-limite da família interpolante às classes angulares (0°,60°,120°). Como (T) preserva cruzamentos próprios, distinção dos pontos e ausência de concorrência tripla, a família transformada permanece admissível e seu funcional tende a (\sqrt3/2). Com o limite superior já demonstrado, conclui-se (A_6=\sqrt3/2). O supremo não é atingido pelo teorema de não atingibilidade já registrado.

- Prova: `prova_A6_raiz3_sobre_2_por_transformacao_linear.md`.
- Família e verificador: `familia_interpolante_admissivel_limite_funcional.md`, `verificar_familia_interpolante.py`.
- A transformação é exata em (\mathbb Q(\sqrt3)); (w=\alpha u+\beta v), (Tu=-2\beta(1,0)), (Tv=\alpha(1,\sqrt3)).


## Auditoria independente — 11/12/2026

A família interpolante e a transformação linear foram reproduzidas independentemente em SymPy: 40 determinantes de cruzamento sem raízes em (0<e<1), 20 determinantes de concorrência tripla sem raízes, seis segmentos não degenerados e pares consecutivos não colineares para (e>0). Relatório: `auditoria_independente_prova_A6_raiz3_sobre_2.md`. A conclusão (A_6=\sqrt3/2), supremo não atingido, usa a definição geral que proíbe sobreposição colinear também entre segmentos consecutivos.


## Execução reproduzida do verificador ampliado — 11/12/2026

O conteúdo de `verificar_familia_interpolante.py` foi obtido do branch `integracao/quarto-publicacoes` e executado localmente com Python 3 e SymPy. Resultado: aprovado.

- 6 segmentos não degenerados em todo \(0\le e\le1\).
- 5 pares consecutivos não colineares em \(0<e\le1\).
- 10 pares não consecutivos com sinais orientados opostos nos dois pares de extremos, sem zeros em \(0<e\le1\).
- 20 determinantes de concorrência tripla não nulos, sem raízes em \(0<e\le1\).

A execução confirma a admissibilidade da família interpolante no intervalo afirmado. **Limitação de ambiente:** o arquivo foi executado isoladamente após recuperação do conteúdo do branch; não foi feito checkout Git limpo. Nenhuma alteração na prova matemática foi necessária.
