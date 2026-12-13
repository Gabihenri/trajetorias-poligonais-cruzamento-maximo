# Caso M=8

## Nota de consolidação editorial — 12/12/2026

**Estado matemático consolidado:** o caso M=8 está fechado nos documentos centrais desta pasta:
\[
\boxed{A_8=\frac{\sqrt2}{2},\qquad\text{o supremo não é atingido}.}
\]
A conclusão combina (i) a cota superior angular, (ii) a família racional admissível que aproxima a cota e (iii) a prova independente de não atingibilidade. A auditoria exata da família valida os predicados algébricos enumerados no relatório; ela não substitui as provas geométricas da cota superior e da não atingibilidade.

**Leitura das seções posteriores deste README:** os registros intitulados “Degeneração em sequências quase ótimas” e seguintes documentam uma rota exploratória anterior, baseada em compactação, coalescências e análise de ramos degenerados. Devem ser preservados como histórico matemático e como resultados condicionais locais, mas **não** devem ser lidos como pendência para fechar M=8 nem como fundamento necessário da construção racional final. Afirmações antigas de que o supremo ainda estaria em aberto descrevem o estágio em que foram escritas e estão superadas pelo fechamento documentado acima.

**Pendências reais:** (a) revisão editorial dos documentos históricos para identificar explicitamente seu escopo e estágio; (b) auditoria bibliográfica de novidade, ainda não concluída. O fechamento matemático de M=8 não autoriza, por si só, alegação de novidade na literatura.

---

## Relação com o teorema geral — 13/12/2026

O caso M=8 é também um corolário do teorema geral em [TEOREMA_GERAL_VALOR_EXATO_A_M.md](../TEOREMA_GERAL_VALOR_EXATO_A_M.md). Os documentos locais mantêm a prova específica: cota superior/rigidez, família racional aproximante e não atingibilidade. As seções exploratórias posteriores continuam como histórico condicional e não reabrem o valor de \(A_8\).

## Estado matemático — 11/12/2026

Foi demonstrado o limite superior
\[
A_8\le\frac{\sqrt2}{2}.
\]
A prova usa os quatro segmentos ímpares e os quatro pares: cada classe forma um conjunto de quatro direções mutuamente separadas no círculo projetivo de circunferência angular \(\pi\).

Se a igualdade angular ocorrer, as direções ímpares e pares precisam ser equiespaçadas. As restrições cruzadas forçam o mesmo alinhamento:
\[
(\theta_1,\ldots,\theta_8)
\equiv(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)
\pmod\pi,
\]
a menos de rotação/reflexão e reordenação de origem angular.

Documento da prova: [limite_superior_rigidez_direcional.md](limite_superior_rigidez_direcional.md).

## Fechamento do supremo — 11/12/2026

Foi construída uma família racional explícita \(P_i(\varepsilon)=P_i^*+\varepsilon U_i\), admissível para todo \(0<\varepsilon<\varepsilon_0\) suficientemente pequeno, com \(a(P(\varepsilon))\to\sqrt2/2\). O certificado simbólico verifica os 21 cruzamentos próprios, a distinção dos 21 pontos, a ausência de concorrência tripla, a não colinearidade dos pares consecutivos e a não degenerescência dos segmentos. A correção decisiva mantém \(S_2(\varepsilon)=(3985648\varepsilon/10^6,0)\) exatamente horizontal.

Em conjunto com a cota superior angular, conclui-se
\[\boxed{A_8=\frac{\sqrt2}{2}.}\]

O supremo não é atingido, pelo argumento geométrico da seção seguinte. Construção: `construcao_limite_A8_raiz2_sobre_2_nao_atingido.md`; verificador: `verificadores/verificar_familia_limite_A8.py`; auditoria independente: `auditorias/auditoria_independente_familia_limite_A8.md`.

**Escopo da auditoria:** a reprodução exata valida a família e os predicados algébricos listados. A prova da cota superior e a prova de não atingibilidade permanecem argumentos matemáticos separados, documentados nos respectivos arquivos.


## Não atingibilidade — 11/12/2026

Foi demonstrado que nenhuma trajetória admissível atinge (\sqrt2/2). Na igualdade angular, (S_1,S_2) são colineares consecutivos sem sobreposição, enquanto (S_4) teria de cruzar propriamente ambos; uma única transversal não pode intersectar a reta-suporte comum em dois pontos interiores distintos. Prova: `nao_atingibilidade_limite_sqrt2_2.md`.

Isso não determina o supremo: (A_8) ainda pode ser (\sqrt2/2) não atingido.


## Degeneração em sequências quase ótimas

Foi registrada uma fórmula exata para a distância, ao longo da reta de S4, entre suas interseções com as retas-suporte de S1 e S2. Sob limitação de \(\|P_3-P_1\|\) e afastamento angular uniforme dos denominadores, essa distância tende a zero quando as direções de S1 e S2 coalescem. A admissibilidade finita permite cruzamentos distintos arbitrariamente próximos; portanto, o lema identifica uma degeneração necessária, não uma contradição. Ver `coalescencia_cruzamentos_quase_otimos.md`.


## Cinco coalescências simultâneas

Para uma sequência quase ótima com normalização limitada e afastamento transversal uniforme, cada um dos segmentos \(S_4,\ldots,S_8\) cruza \(S_1\) e \(S_2\) em dois pontos cuja distância tende a zero. O resultado é condicional: não implica concorrência exata nem contradição com a admissibilidade finita. Documento: `cinco_coalescencias_simultaneas.md`.


## Degeneração obrigatória de S1 com S3

Em qualquer sequência quase ótima cujos vértices convirjam e cujos segmentos-limite \(S_1,S_3\) sejam não degenerados, o cruzamento próprio obrigatório de \(S_1\) com \(S_3\) converge ao vértice \(P_2\), extremidade de \(S_3\). Logo não sobrevive como cruzamento próprio no limite. Isso exclui limites compactos não degenerados desse tipo, mas não sequências não compactas ou degeneradas. Documento: `degeneracao_cruzamento_S1_S3.md`.


## Compactação e concentração de cruzamentos — ressalva lógica

Normalizando o maior segmento para comprimento 1 e transladando \(P_0\) à origem, toda sequência possui subsequência convergente. O cruzamento obrigatório \(S_1\cap S_3\) converge a \(P_2^\ast\), extremidade de \(S_3^\ast\). **Isso não força, por si só, que \(S_1^\ast\) ou \(S_3^\ast\) tenha comprimento zero**: cruzamentos próprios finitos podem convergir a extremidades. Se \(S_1^\ast\) degenera, seis segmentos-limite \(S_3^\ast,\ldots,S_8^\ast\) contêm seu ponto; se \(S_3^\ast\) degenera, cinco segmentos-limite \(S_1^\ast,S_5^\ast,\ldots,S_8^\ast\) contêm seu ponto. Ver `compactacao_e_concentracao_de_cruzamentos.md`.


## Ordem unilateral de Q5,...,Q8

Sob compactação e com \(S_3^\ast\) não degenerado, os cruzamentos obrigatórios de \(S_3\) com \(S_5,S_6,S_7,S_8\) implicam que os quatro pontos-limite \(Q_5,Q_6,Q_7,Q_8\) pertencem à mesma semirreta fechada de \(L\), com origem em \(P_2^\ast\). Em coordenadas \(P_2^\ast=(0,0)\), \(L\) eixo x e \(S_3^\ast\subset y=x\), todos os parâmetros \(q_j\) pertencem ao intervalo entre 0 e a extremidade de \(S_3^\ast\). Documento: `ordem_unilateral_Q5_Q8.md`.


## Coalescência dos pares finais

Se \(S_5^\ast,S_6^\ast,S_7^\ast,S_8^\ast\) forem não degenerados, a rigidez angular e os vértices compartilhados implicam suportes coincidentes para \(S_5^\ast,S_6^\ast\) e para \(S_7^\ast,S_8^\ast\). Logo \(Q_5=Q_6\) e \(Q_7=Q_8\). Os quatro cruzamentos obrigatórios entre os dois pares convergem ao único encontro dos dois suportes-limite. Isso é colapso no limite, não contradição com admissibilidade finita. Documento: `coalescencia_Q5_Q6_Q7_Q8.md`.


## Ponto de colapso pertence aos quatro segmentos

Sob compactação e não degenerescência de \(S_5^\ast,\ldots,S_8^\ast\), os quatro cruzamentos obrigatórios entre os pares \((5,7),(5,8),(6,7),(6,8)\) convergem à interseção única \(R\) dos dois suportes-limite. Pelo fechamento dos segmentos, \(R\) pertence simultaneamente a \(S_5^\ast,S_6^\ast,S_7^\ast,S_8^\ast\). Isso força sobreposição dos pares consecutivos no limite ou coincidência com seus vértices compartilhados. Documento: `ponto_colapso_pertence_aos_quatro_segmentos.md`.


## Sobreposição positiva obrigatória dos pares consecutivos

Sob as hipóteses de compactação e não degenerescência de \(S_5^\ast,\ldots,S_8^\ast\), o ponto de colapso comum aos quatro segmentos não pode ser apenas \(P_5^\ast\): a coordenada vertical obrigaria o vetor de \(S_6^\ast\) a ser nulo. Tampouco pode ser apenas \(P_7^\ast\): a coordenada horizontal obrigaria o vetor de \(S_7^\ast\) a ser nulo. Portanto ambos os pares consecutivos têm sobreposição positiva no limite; seus vetores orientados apontam no mesmo sentido em cada par. Documento: `sobreposicao_positiva_S5_S6_S7_S8.md`.


## Exclusão dos quatro segmentos finais não degenerados

Sob compactação e rigidez angular, se \(S_5^\ast,\ldots,S_8^\ast\) fossem todos não degenerados, os lemas anteriores forçariam \(v_5,v_6\) a apontar no mesmo sentido vertical. Mas \(S_4^\ast\) e \(S_6^\ast\) têm suportes que se encontram em \(P_4^\ast\), enquanto \(P_4^\ast\notin S_6^\ast\) quando os dois vetores verticais são não nulos e do mesmo sentido. Isso contradiz o cruzamento obrigatório do par (4,6) e o fechamento dos segmentos na passagem ao limite. Portanto pelo menos um de \(S_5^\ast,\ldots,S_8^\ast\) deve degenerar em qualquer sequência quase ótima compacta. Documento: `exclusao_quatro_segmentos_finais_nao_degenerados.md`.


## Ramo degenerado S5*=0

Se \(S_5^\ast=\{P_4^\ast\}\) e \(S_6^\ast,S_7^\ast,S_8^\ast\) forem não degenerados, os cruzamentos obrigatórios dos pares (5,7) e (5,8) implicam \(P_4^\ast\in S_7^\ast\cap S_8^\ast\). Como ambos também contêm \(P_7^\ast\), contêm o segmento \([P_4^\ast,P_7^\ast]\). O par (6,8) pode ter cruzamento-limite em \(P_4^\ast\), compatível com a incidência de extremidade. Não se obteve contradição neste ramo. Documento: `ramo_degenerado_S5_zero.md`.


## Ramo S5*=0: cruzamento (3,7)

Se além de \(S_5^\ast=0\), os segmentos-limite \(S_3^\ast,S_4^\ast,S_7^\ast\) forem não degenerados, os suportes de \(S_3^\ast,S_4^\ast\) coincidem. Como \(P_4^\ast\in S_7^\ast\), a interseção dos suportes diagonais distintos é \(P_4^\ast\). O cruzamento obrigatório (3,7) implica \(P_4^\ast\in S_3^\ast\), forçando sobreposição positiva de \(S_3^\ast,S_4^\ast\). Ainda não é contradição; subcasos degenerados de S3/S4 seguem abertos. Documento: `ramo_S5_zero_cruzamento_3_7.md`.


## Ramo S5*=0: condição de ordem dos cruzamentos (1,3) e (2,7)

A auditoria corrigiu uma conclusão anterior: não há contradição automática. O cruzamento (1,3) força \(P_2^\ast\in S_1^\ast\), logo \(S_2^\ast\subseteq S_1^\ast\). O cruzamento (2,7), em coordenadas \(P_2^\ast=(0,0)\), \(P_4^\ast=(d,d)\), força \(T=(2d,0)\in S_2^\ast\). Escrevendo \(P_1^\ast=(p,0)\), isso equivale a \(pd>0\) e \(|p|\ge2|d|\), condições que podem ser compatíveis. Portanto o ramo S5*=0 não está excluído por esses pares. Documento corrigido: `ramo_S5_zero_cruzamentos_1_3_e_2_7.md`.


## Auditoria dos cruzamentos adicionais no ramo S5*=0

Foram examinados os pares (1,7), (1,8), (2,8), (4,6), (4,7) e (4,8). Sob as hipóteses de não degenerescência indicadas no documento, os três primeiros convergem ao ponto T=(2d,0), já pertencente a S2* e S1*; os três últimos convergem a P4*, que já pertence aos segmentos-limite envolvidos. Portanto, esses pares não produzem contradição adicional nem nova desigualdade. Isso é apenas compatibilidade das incidências-limite, não prova de realizabilidade da sequência. Documento: `auditoria_cruzamentos_adicionais_ramo_S5_zero.md`.


## Ramo S5*=0: correção da hipótese d≠0 e novo lema (3,5)+(1,4)

Foi corrigida uma hipótese indevida no documento sobre os pares (1,3) e (2,7): a não degenerescência de S3* e S4* não implica P4*≠P2*. A condição pd>0 e |p|≥2|d| vale apenas no subcaso adicional d≠0; se d=0, o ponto T=(2d,0) coincide com P2* e a incidência em S2* é automática. Documento corrigido: `ramo_S5_zero_cruzamentos_1_3_e_2_7.md`.

Novo lema: sob S5*={P4*} e não degenerescência de S1*,S2*,S3*,S4*, o cruzamento (3,5) força P4*∈S3*. O cruzamento (1,4), pela coincidência dos suportes horizontais de S1*,S2* e dos suportes diagonais de S3*,S4*, força P2*∈S4*. As duas incidências só são compatíveis se P4*=P2*. Assim, o subcaso P4*≠P2* está excluído, e resta a sobreposição-limite completa S3*=S4* como segmentos geométricos percorridos em sentidos opostos. Documento: `ramo_S5_zero_cruzamento_1_4_forca_P4_igual_P2.md`.


## Caso excepcional P4*=P2* no ramo S5*=0

Com S5*={P2*}, o cruzamento obrigatório (5,7) implica P2*∈S7*. Como S6* começa em P5*=P2* e tem direção vertical, enquanto P6*∈S7* e S7* tem direção-limite de inclinação -1, a interseção dos suportes força P6*=P2*. O mesmo vale se S7* degenerar, pois então S7*={P6*} e contém P2*. Portanto S6* necessariamente degenera. Se S7* não degenera, o cruzamento (5,8) ainda implica S7*⊆S8* como segmentos geométricos, produzindo sobreposição positiva no limite. O subcaso S6*=0 segue em aberto. Documento: `ramo_S5_S6_degeneram_no_caso_P4_P2.md`.


## Esqueleto de incidências no colapso S5*=S6*={P2*}

No caso excepcional P4*=P2*=O, o lema anterior força S5*=S6*={O}. Se S7* não degenera, os pares (5,7) e (5,8) dão O∈S7*∩S8*. Como S7*,S8* são paralelos e compartilham P7*, segue S7*⊆S8*. Se S7* degenera, P7*=O e S8* começa em O. Sob não degenerescência de S1*–S4*, os suportes dos dois primeiros são horizontais e os dois seguintes têm inclinação +1, ambos passando por O. Os cruzamentos com S7*,S8* podem então convergir todos a O, já pertencente a S1*–S4*. O limite é compatível com as incidências, mas isso não constrói uma sequência admissível: falta analisar os sinais dos determinantes e a possibilidade de perturbar simultaneamente todos os cruzamentos. Documento: `esqueleto_limite_colapso_S5_S8.md`.


## Coalescência universal nos quatro pares consecutivos rígidos

A versão anterior deste resultado foi corrigida: a rigidez angular de M8 faz coalescer apenas os pares consecutivos (S1,S2), (S3,S4), (S5,S6) e (S7,S8). Os pares intermediários têm separação angular limite de 45 graus e não produzem coalescência por essa estimativa.

O teorema corrigido estabelece **18 incidências de coalescência**: 5 para (S1,S2), 4 para (S3,S4), 4 para (S5,S6) e 5 para (S7,S8). A demonstração e o inventário completo estão em `coalescencia_universal_pares_consecutivos.md`. Não se conclui que os 18 limites sejam um único ponto ou que haja contradição com a admissibilidade finita.


## Grafo das coalescências: seis componentes

As 18 coalescências corrigidas cobrem todos os 21 cruzamentos obrigatórios. O grafo de incidências é uma floresta com seis componentes conexas, de tamanhos 3, 4, 4, 3, 4 e 3. Em qualquer limite subsequencial de uma sequência quase ótima normalizada, os cruzamentos de cada componente convergem ao mesmo ponto. Assim, os 21 cruzamentos se organizam em no máximo seis grupos de concentração. Documento: `grafo_coalescencias_21_cruzamentos_seis_componentes.md`.


## Perfil local dos cruzamentos por segmento

A partição dos 21 cruzamentos em seis componentes induz um perfil local: cada um dos oito segmentos tem cruzamentos incidentes em exatamente três componentes. Em qualquer limite subsequencial quase ótimo normalizado, os cruzamentos de cada componente convergem ao mesmo ponto; portanto, cada segmento tem no máximo três posições-limite de cruzamento. A ordem dos três blocos não foi determinada e blocos diferentes podem ainda coincidir no limite. Ver `perfil_local_cruzamentos_por_segmento.md`.


## Ordem orientada dos cruzamentos

Foi acrescentado o critério determinantal exato para comparar dois cruzamentos no mesmo segmento. As diferenças dos parâmetros orientados são quocientes de expressões polinomiais nos vértices; seu sinal, incluindo o sinal dos denominadores, codifica a ordem estrita. A análise ainda não eliminou as ordens candidatas e precisa separar segmentos que colapsam no limite. Ver `criterio_determinantal_ordem_dos_cruzamentos.md`.


## Ramos com segmentos colapsando no limite

A normalização permite extrair limites dos oito vetores, com pelo menos um vetor-limite não nulo. Se algum segmento colapsa, todos os seus cruzamentos obrigatórios convergem ao mesmo ponto; isso identifica os três grupos de concentração incidentes ao segmento. Para segmentos não colapsados, o padrão angular rígido fornece retas-suporte-limite e alinhamentos adicionais entre os pontos dos grupos. O documento separa corretamente os ramos com colapso e sem colapso, sem tratar coincidências no limite como violações da admissibilidade finita. Ver `ramo_colapso_segmentos_e_identificacao_de_grupos.md`.


## Classificação combinatória dos padrões de colapso

Os quatro pares rígidos foram codificados como tipos A=(S1,S2), B=(S3,S4), C=(S5,S6), D=(S7,S8). Se ao menos um segmento de um tipo colapsa, ele identifica uma tripla específica dos seis grupos. A enumeração exata mostra: um tipo marcado identifica três grupos; dois tipos distintos identificam cinco; quaisquer três identificam todos os seis. São 15 padrões não vazios de tipos marcados, ainda a refinar conforme qual membro de cada par colapsa. Ver `tabela_exata_identificacoes_por_pares_com_colapso.md`.

**Correção de auditoria:** no perfil local, a linha de S5 foi corrigida: seus cruzamentos em C4 são apenas {35}; o cruzamento 36 incide em S6, não em S5. Ver `perfil_local_cruzamentos_por_segmento.md`.


## Linearização inicial do esqueleto S5*=S6*=0

Foi fixada uma configuração-limite representativa e calculadas as expansões de primeira ordem dos determinantes de cruzamento. O resultado metodológico importante é que, nos pares (2,5) e (2,6), um dos quatro determinantes tem termo constante e coeficiente linear identicamente nulos. Logo, uma análise apenas linear não decide a transversalidade desses pares; é necessário avançar à segunda ordem ou tratar escalas distintas de colapso. O cálculo não fornece certificado de inviabilidade nem prova de realizabilidade. Documento: `linearizacao_primeira_ordem_esqueleto_S5_S6_zero.md`.


## Correção e avanço na análise de sinais do ramo S5*=S6*=0

A linearização foi refinada para respeitar a restrição angular: como S5 e S6 colapsam com direção-limite vertical, os deslocamentos horizontais de primeira ordem de P4,P5,P6 coincidem. Sob essa restrição, os determinantes antes considerados de segunda ordem têm coeficientes quadráticos `(x2-a)(y4-y5)` e `(x2-a)(y5-y6)`. Foi encontrada uma escolha racional que satisfaz os sinais de cruzamento próprio nos quatro pares (1,5), (1,6), (2,5), (2,6). Isso afasta uma obstrução local nesses quatro pares, mas não prova compatibilidade global nem existência de trajetória admissível. Documento corrigido: `linearizacao_primeira_ordem_esqueleto_S5_S6_zero.md`.


## Obstrução de ordem no ramo S5*=S6*=0

Na configuração-limite representativa e no regime em que os deslocamentos verticais dominantes de P4,P5,P6 aparecem na mesma escala e são distintos, os cruzamentos próprios (4,6) e (5,7) exigem simultaneamente que v4 esteja entre v5 e v6 e que v6 esteja entre v4 e v5. Isso é impossível em uma reta. A obstrução exclui esse regime regular de primeira escala, mas não os casos com coeficientes dominantes coincidentes ou escalas hierárquicas de colapso. Documento: `obstrucao_ordem_vertical_S4_S6_S5_S7.md`.


## Sistema de segunda ordem para o ramo S5*=S6*=0

A análise conjunta dos pares (S4,S6) e (S5,S7) foi refeita mantendo o termo de área de ordem quatro do triângulo formado pelos vértices que colapsam. As quatro desigualdades dominantes são compatíveis: há testemunha racional para os vetores de segunda ordem U4=(-1,-5), U5=(4,-2), U6=(-2,1). Isso não verifica os outros 17 pares nem estabelece admissibilidade global. Documento: `sistema_segunda_ordem_ramo_S5_S6_zero.md`.

## Sistema determinantal de perturbação do esqueleto de colapso

Foi formalizado o teste algébrico para decidir se o esqueleto-limite pode ser aproximado por trajetórias admissíveis. A condição de cruzamento próprio de AB e CD é expressa por dois produtos de determinantes orientados estritamente negativos. Para M=8 há 21 pares não consecutivos, portanto 42 desigualdades estritas, além da condição angular e da exclusão de concorrências triplas. O documento organiza a expansão dos determinantes sob perturbações dos vértices e identifica o primeiro bloco de pares envolvendo S5 e S6. Ainda não foi resolvida a viabilidade conjunta do sistema. Documento: `sistema_determinantal_perturbacao_colapso.md`.
