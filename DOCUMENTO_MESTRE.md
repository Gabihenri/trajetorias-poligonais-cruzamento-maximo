# Documento mestre — Trajetórias Poligonais de Cruzamento Máximo

## 1. Problema e definições

Considere uma trajetória poligonal
[
P_0\to P_1\to\cdots\to P_M,
]
com segmentos (S_i=P_{i-1}P_i), (i=1,\ldots,M), e direções angulares (	heta_i), consideradas módulo (pi).

A classe admissível exige:
1. todos os segmentos são não degenerados;
2. todo par não consecutivo de segmentos se cruza propriamente;
3. os pontos de cruzamento são distintos;
4. não há concorrência de três ou mais segmentos;
5. não há sobreposições colineares.

Defina
[
a(P)=\min_{|i-j|\ge 2}|\sin(\theta_i-\theta_j)|
]
e
[
A_M=\sup_{P\in\mathcal C_M}a(P),
]
onde \(\mathcal C_M\) é a classe das trajetórias admissíveis com (M) segmentos.

O objetivo é determinar (A_M), estudar quando o supremo é atingido e classificar realizações e componentes admissíveis.

## 2. Resultado geral registrado

A fórmula obtida para o problema é
[
\boxed{A_M=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right),\quad M\ge3.}
]

Classificação de atingimento:
- (M) ímpar: o valor é atingido por uma configuração admissível.
- (M) par: o valor é supremo, mas não é atingido.

Este resultado está registrado como demonstrado no desenvolvimento anterior. A consolidação editorial da prova completa e de todos os detalhes de admissibilidade deve ser feita nos arquivos de demonstração, sem alterar a conclusão sem uma auditoria matemática explícita.

### 2.1 Limite superior

Considere os segmentos de índices ímpares (S_1,S_3,S_5,\ldots). Eles são dois a dois não consecutivos. Portanto, suas direções formam um conjunto de
[
n=\lceil M/2\rceil
]
direções distintas módulo (pi), com separações angulares circulares. Entre (n) pontos no círculo de comprimento (pi), existe um intervalo consecutivo de comprimento no máximo (pi/n). Logo,
[
a(P)\le\sin(\pi/n).
]

### 2.2 Construção por retas tangentes

> **Nota de precedência documental — 13/12/2026:** as subseções 2.2–2.4 abaixo preservam um esboço histórico e não são a demonstração normativa atual. Para a construção tangencial com orientação, parâmetros de interseção, admissibilidade nos segmentos finitos e prova de não atingibilidade no caso par, prevalece exclusivamente [TEOREMA_GERAL_VALOR_EXATO_A_M.md](TEOREMA_GERAL_VALOR_EXATO_A_M.md). Não use as fórmulas preliminares desta seção para contradizer ou substituir a prova consolidada.



Para ângulos ordenados
[
0\le\theta_1<\cdots<\theta_M<\pi,
]
considere
[
L_i:\ -\sin\theta_i\,x+\cos\theta_i\,y=(-1)^i.
]
Multiplicando a equação por \((-1)^i\), cada reta é tangente à circunferência unitária. Três retas tangentes distintas não são concorrentes em um mesmo ponto, salvo degeneração que deve ser excluída pela escolha das direções.

Uma parametrização da reta é
[
X_i(t)=(-1)^i(-\sin\theta_i,\cos\theta_i)
+t(\cos\theta_i,\sin\theta_i).
]

Para (j>i), com \(\Delta=\theta_j-\theta_i\), o parâmetro do cruzamento é
[
t_{ij}=\begin{cases}
(-1)^i\cot(\Delta/2),&j-i\text{ ímpar},\\
-(-1)^i\tan(\Delta/2),&j-i\text{ par}.
\end{cases}
]
Para (j<i), com \(\Delta=\theta_i-\theta_j\),
[
t_{ij}=\begin{cases}
-(-1)^i\cot(\Delta/2),&i-j\text{ ímpar},\\
(-1)^i\tan(\Delta/2),&i-j\text{ par}.
\end{cases}
]
A monotonicidade das funções cotangente e tangente fornece a ordenação dos cruzamentos obrigatórios ao longo dos segmentos internos. Os extremos da trajetória podem ser escolhidos além de todos os cruzamentos exigidos.

### 2.3 Caso ímpar

Para (M=2n-1), tome
[
h=\frac{\pi}{2n},\qquad \theta_i=(i-1)h.
]
A menor diferença angular entre segmentos não consecutivos é (2h=\pi/n), resultando em
[
a(P)=\sin(\pi/n).
]
A construção tangencial e a escolha dos extremos garantem a admissibilidade.

### 2.4 Caso par

Para (M=2n), tome
[
\delta=\frac{\pi}{n},\quad 0<\varepsilon<\delta,
]
e
[
\theta_{2k-1}=(k-1)\delta,\qquad
\theta_{2k}=(k-1)\delta+\varepsilon.
]
A família fornece
[
a(P_\varepsilon)=\sin(\delta-\varepsilon)
\longrightarrow\sin(\pi/n)
]
quando \(\varepsilon\to0^+\). O limite superior anterior determina o supremo.

## 3. Resultados particulares

### M = 4

[
A_4=1,
]
e o supremo não é atingido. Família registrada:
[
P_0=(2,-2d),\quad P_1=(0,0),\quad P_2=(1,d),
]
[
P_3=(1,-3d),\quad P_4=(1-d^2,3d),\quad 0<d<1/3.
]

### M = 5

[
A_5=\frac{\sqrt3}{2},
]
com máximo atingido.

Uma construção registrada usa vetores consecutivos com direções (0^\circ,195^\circ,60^\circ,\ldots). As coordenadas completas da construção devem ser consolidadas em `M5/` a partir do registro original antes de republicar como exemplo numérico.

### M = 7

[
A_7=\frac{\sqrt2}{2},
]
com máximo atingido.

Há uma análise de determinantes, uma seção simétrica e uma enumeração computacional de sinais. A contagem computacional da seção simétrica não deve ser confundida com uma classificação global.

## 4. Determinantes e concorrência

Para direções \(\theta_i\), defina
[
n_i=(-\sin\theta_i,\cos\theta_i),\quad
L_i:n_i\cdot X=c_i,\quad
v_i=(\cos\theta_i,\sin\theta_i).
]
O parâmetro de interseção de (L_i) com (L_j), medido na direção (v_i), é
[
t_{ij}=\frac{c_i\cos(\theta_j-\theta_i)-c_j}
{\sin(\theta_j-\theta_i)}.
]
Defina
[
D_{ijk}=c_i\sin(\theta_j-\theta_k)
+c_j\sin(\theta_k-\theta_i)
+c_k\sin(\theta_i-\theta_j).
]
Então (D_{ijk}=0) equivale à concorrência das três retas, desde que as direções relevantes sejam distintas módulo \(\pi\). Além disso,
[
t_{ij}-t_{ik}
=-\frac{D_{ijk}}
{\sin(\theta_j-\theta_i)\sin(\theta_k-\theta_i)}.
]

Para cinco índices vale a relação de Plücker:
[
D_{abc}D_{ade}-D_{abd}D_{ace}+D_{abe}D_{acd}=0.
]

## 5. Estudo de M = 7 — seção simétrica

Direções fixadas:
[
\theta_i=(i-1)\pi/8.
]
Normalização de translação:
[
c_1=c_3=0,
]
com variáveis
[
u=(c_2,c_4,c_5,c_6,c_7).
]
Há 35 determinantes (D_{ijk}) e 20 condições de interioridade (quatro para cada segmento interno (S_2,\ldots,S_6)).

As cinco cadeias registradas são:
[
\begin{aligned}
C_1:&D_{123},-D_{134},D_{145},-D_{156},D_{167};\\
C_2:&D_{124},-D_{234},D_{245},-D_{256},D_{267};\\
C_3:&D_{125},-D_{235},D_{345},-D_{356},D_{367};\\
C_4:&D_{126},-D_{236},D_{346},-D_{456},D_{467};\\
C_5:&D_{127},-D_{237},D_{347},-D_{457},D_{567}.
\end{aligned}
]
Em cada cadeia, os cinco termos têm o mesmo sinal. Com
[
a_0=\sin(\pi/8),\quad b_0=\sin(\pi/4),\quad
g_0=\sin(3\pi/8),
]
uma correção importante já identificada é
[
D_{234}=-a_0(c_2+c_4),
]
e não \(-a_0c_2-b_0c_4\).

As cadeias implicam que todos os seus termos têm um sinal comum \(\alpha\). Dez determinantes restantes, fora das cadeias, são:
[
E_{135},E_{136},E_{137},E_{146},E_{147},E_{157},
E_{246},E_{247},E_{257},E_{357}.
]

### 5.1 Estado da enumeração

Execução exata registrada anteriormente:
- 1024 assinaturas candidatas para os dez determinantes restantes;
- 63 viáveis para \(\alpha=+\), cada uma com testemunha racional;
- 961 inviáveis, cada uma com certificado exato de Gordan/Farkas;
- certificados verificados simbolicamente;
- por inversão \(c\mapsto-c\), 63 assinaturas correspondentes para \(\alpha=-\).

Assim, a seção simétrica apresenta 126 assinaturas/componentes conforme a enumeração registrada. Isso sustenta um limite inferior de 126 componentes globais se as testemunhas e condições forem revalidadas. **Não prova que o total global seja 126.** Podem existir assinaturas fora da seção simétrica ou componentes adicionais.

Os artefatos computacionais históricos foram registrados como `auditoria_M7_M7.zip`, contendo `certificados_M7.json`, `verificar_M7.py` e `LEIA-ME.txt`. A recuperação e inclusão desses arquivos no repositório ainda está pendente.

## 6. Normalização geral por tipos de ordem — pendente de auditoria

Foi proposta a normalização
[
Q_1=(0,0),\
Q_2=(p,1),\
Q_3=(1,0),\
Q_4=(q,h),\
Q_5=(r,a),\
Q_6=(s,b),\
Q_7=(v,c),
]
com
[
0<p<1<q<r<s<v.
]
Para
[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i),
]
existem expressões registradas para os 35 determinantes, cadeias de sinais e limites para (c). **Essas expressões e as reduções de desigualdades ainda não estão certificadas.** Há suspeitas identificadas de erros em expressões das cadeias e em sinais de diferenças entre limites. Não usar essas fórmulas para concluir a classificação global antes de reconstruí-las simbolicamente.

## 7. Próximas tarefas prioritárias

1. Gerar os 35 (E_{ijk}) diretamente da definição com SymPy.
2. Comparar, uma a uma, as 25 expressões das cinco cadeias com a expansão simbólica.
3. Comparar as dez expressões fora das cadeias.
4. Recalcular limites inferiores e superiores para (c), mantendo explícito o sinal de cada denominador.
5. Revalidar todas as fatorações (L_i-U_j) e sua equivalência com as condições de sinal.
6. Reexecutar e arquivar a enumeração da seção simétrica de (M=7), com testemunhas e certificados reproduzíveis.
7. Investigar a classificação global sem assumir que a seção simétrica seja exaustiva.

## 8. Critérios de publicação

Cada resultado deve ser classificado como:
- **Teorema demonstrado:** prova completa revisada.
- **Proposição/ lema:** prova local completa.
- **Resultado computacional certificado:** código e certificado verificável.
- **Evidência numérica:** experimento sem prova.
- **Conjectura:** afirmação ainda sem demonstração.
- **Pendente de auditoria:** fórmulas ou inferências que precisam ser recalculadas.

Não apagar resultados antigos sem registrar a razão, a versão anterior e a correção.

## 9. Histórico de auditoria e estado atual da fórmula geral

**Nota histórica de 10/12/2026 — superada em 13/12/2026:** a qualificação abaixo registrava pendências documentais reais naquela data. Ela não representa o estado matemático atual. A demonstração completa para todo \(M\geq3\), incluindo admissibilidade uniforme e não atingibilidade no caso par, foi consolidada em [TEOREMA_GERAL_VALOR_EXATO_A_M.md](TEOREMA_GERAL_VALOR_EXATO_A_M.md). Para o estado vigente, prevalece esse teorema e o índice mestre.



Na data da auditoria, a fórmula permanecia sem demonstração geral integral neste documento. As pendências então listadas foram resolvidas no documento do teorema geral, sem apagar este registro histórico.

A nota abaixo é preservada apenas como histórico da etapa de auditoria de 10/12/2026; não deve ser usada para descrever o estado atual.

Relatório detalhado: [Auditoria matemática da fórmula geral para A_M](demonstracoes/auditoria_formula_geral_AM.md).

Pendências centrais:
- derivar e conferir todas as fórmulas de interseção e seus sinais;
- provar a ordenação estrita dos cruzamentos em cada segmento finito;
- demonstrar a admissibilidade completa da construção tangencial;
- verificar todas as diferenças angulares no caso par;
- provar a não atingibilidade no caso par.

Esta nota preserva o histórico e foi supersedida pela demonstração consolidada em 13/12/2026. A prova ainda não recebeu revisão matemática independente formal; a auditoria bibliográfica permanece preliminar.


## 10. Registros técnicos M4–M6 recuperados em 2026-12-10

- M4: demonstração detalhada de A4, incluindo família admissível, cruzamentos, funcional e não atingimento: M4/demonstracao_A4_familia_e_supremo.md. Verificador: M4/verificadores/verificar_A4.py.
- M5: construção exata com seis vértices em Q(√3), seis cruzamentos próprios, seis pontos distintos e funcional √3/2: M5/demonstracao_A5_construcao_exata.md. Verificador: M5/verificadores/verificar_A5.py.
- M6: experimento de 1.000 trajetórias inteiras e auditoria separada do candidato reportado com a(P)=0.86598: M6/experimento_1000_trajetorias_2026-12-06.md e M6/auditoria_candidato_086598.md. O experimento de 1.000 não prova A6; o candidato 0.86598 aguarda recuperação das coordenadas não arredondadas.

Esses registros não substituem os estudos anteriores; acrescentam proveniência, detalhes de verificação e classificação epistemológica. Ver também os READMEs locais de M4, M5 e M6.


## 11. Teorema combinatório geral — construção explícita cúbica (2026-12-10)

Separadamente do problema angular definido na Seção 1, está provado que, para todo M≥3, existe uma trajetória inteira com o número máximo combinatório de cruzamentos próprios distintos:
\[
Q(M)=\frac{(M-1)(M-2)}2.
\]
A construção usa os pontos
\[
C_k=\left(k,k^2+\frac{k^3}{10M^3}\right),\quad k=0,\ldots,M,
\]
visitados na ordem dos índices pares seguida dos ímpares. Após escala, as coordenadas inteiras são
\[
X_k=10M^3k,\qquad Y_k=10M^3k^2+k^3.
\]
A prova combina convexidade estrita, alternância das extremidades e exclusão exata da concorrência tripla. No determinante normalizado, os casos D₀=0 e D₀≠0 são tratados, respectivamente, por identidade racional positiva nos gaps dos extremos e pela estimativa |D₂|≤16M⁵. A demonstração integral está em M3_M30_construcoes_maximas/demonstracao_geral_existencia_M_todo.md.

**Escopo:** esse teorema resolve a existência combinatória explícita com coordenadas de tamanho O(M⁵). Não resolve nem implica a fórmula angular A_M da Seção 2; as duas otimizações permanecem problemas distintos.


## 12. Refinamento da construção combinatória — coordenadas O(M^(9/2)) (2026-12-10)

A construção explícita da Seção 11 admite parâmetro mais econômico. Tomando n=ceil(5M^(5/2)) e lambda=1/n, a estimativa |D2|<=16M^5 implica |lambda^2 D2|<=16/25<1, impedindo o cancelamento do termo principal quando D0!=0. Para D0=0, permanece a identidade D2>0 válida para todo lambda>0. As coordenadas inteiras são X_k=nk, Y_k=nk^2+k^3, e crescem no máximo como O(M^(9/2)). Isso melhora o limite O(M^5) da Seção 11, sem provar optimalidade. Demonstração detalhada: M3_M30_construcoes_maximas/refinamento_coordenadas_O_M_9_2.md.


## 13. Refinamento da constante de escala (2026-12-10)

A desigualdade q=u²+uv+v²<=3M², junto de ps=uv(u+v)<=2M³, melhora |D2|<=16M^5 para |D2|<=12M^5. Logo n=ceil(4M^(5/2)) já basta para impedir cancelamento no caso D0!=0, pois |D2|/n²<=3/4<1. As coordenadas permanecem X_k=nk, Y_k=nk²+k³ e o expoente máximo continua 9/2. A prova completa e os limites estão em M3_M30_construcoes_maximas/refinamento_coordenadas_O_M_9_2.md.
