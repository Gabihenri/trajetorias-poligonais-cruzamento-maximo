# Auditoria e pendências

## M=7 geral — normalização por tipos de ordem

### Concluído no nível algébrico
- [x] Construir as 35 expressões determinantes a partir da definição.
- [x] Validar as 25 expressões das cinco cadeias.
- [x] Validar as dez expressões fora das cadeias.
- [x] Resolver individualmente as nove desigualdades das cadeias que dependem de \(c\).
- [x] Confirmar os sinais dos coeficientes e denominadores sob \(0<p<1<q<r<s<v\).
- [x] Resolver as seis desigualdades externas que dependem de \(c\), com os sinais das assinaturas explicitados.
- [x] Formular o critério de intervalo aberto para \(c\), com os demais parâmetros fixos.

Arquivos centrais:
- [35 determinantes](../M7/determinantes/35_determinantes_normalizacao.md)
- [limites das cadeias](../M7/determinantes/limites_c_cadeias.md)
- [dez determinantes externos](../M7/determinantes/10_determinantes_externos.md)
- [sistema conjunto de intervalos](../M7/determinantes/sistema_conjunto_intervalos_c.md)
- [comparações das 14 diferenças](../M7/determinantes/comparacoes_limites_cadeias.md)
- [sistemas semialgébricos por assinatura](../M7/determinantes/sistemas_semialgebricos_assinaturas.md)
- [gerador de sistemas por assinatura](../M7/verificadores/classificar_sistemas_assinaturas.py)
- [teste estrutural das assinaturas](../M7/testes/test_assinaturas_estrutura.py)
- [verificador das comparações](../M7/verificadores/comparar_limites_cadeias.py)
- [demonstração algébrica detalhada](../M7/demonstracoes/determinantes_normalizacao_tipos_ordem.md)

### Pendências matemáticas
- [x] Derivar e fatorar as 14 diferenças entre os dois limites inferiores e os sete superiores das cadeias; verificar as identidades com SymPy.
- [x] Construir simbolicamente os sistemas de limites e condições constantes para as 1024 assinaturas externas (geração estrutural, sem decisão de viabilidade).
- [x] Reproduzir em sessão SymPy as autoverificações estruturais do construtor e enumerar as 1024 assinaturas: 20 condições constantes e 15 limites por assinatura.
- [x] Registrar a distribuição combinatória das quantidades de limites e as 49.664 comparações cruzadas geradas.
- [ ] Executar os arquivos verificadores diretamente na raiz do repositório e integrar sua saída ao registro reprodutível.
- [x] Otimizar o gerador por pré-computação dos termos, coeficientes e partes constantes.
- [x] Alterar o teste para chamar diretamente as funções do gerador versionado.
- [ ] Executar o pytest no ambiente do repositório; a reprodução local em sessão SymPy não substitui essa execução. 
- [x] Corrigir no teste a comparação dos coeficientes externos para reutilizar os símbolos SymPy importados (evita objetos Symbol incompatíveis por hipóteses distintas).\n- [x] Reproduzir em sessão SymPy a conferência dos seis coeficientes, dos 16 termos constantes, dos quatro externos independentes e da enumeração estrutural.
- [x] Eliminar a combinação de sinais a>0,b<0 (equivalentemente sgn(E135),sgn(E136)=(-,+)) por contradição direta com C3:356; restam no máximo 768 assinaturas.\n- [x] Derivar b>a no setor a>0,b>0 a partir de C3:356 e da ordem r<s.
- [x] Derivar que E136>0 força simultaneamente E135>0 e E146>0; teto combinatório reduzido a 640 assinaturas.
- [x] Provar que E146<0 implica E246<0 usando C2:124; verificar três testemunhas racionais para os demais pares de sinais nas 16 condições constantes.
- [x] Provar as ordens R147>R247 e R157>R257 e as implicações correspondentes entre sinais dos determinantes.
- [x] Enumerar a interseção combinatória das quatro regras necessárias: 288 vetores de sinais sobreviventes (não é classificação de viabilidade).
- [x] Derivar E137>0 implica E147>0 e as implicações condicionais entre E157 e E357 conforme o sinal de E135; interseção combinatória atual: 185 vetores (sem classificação de viabilidade).
- [x] Comparar R147 com U1=bv/s: R147-U1=vE146/(qs), logo E147<0 implica E146<0 e, consequentemente, E246<0; filtro combinatório acumulado: 80 vetores (não é classificação de viabilidade).
- [x] Usar E146=hs-qb>0 quando b<0 para forçar E135>0 e E146>0 no setor E136>0; reduzir o teto combinatório para 640 assinaturas.\n- [ ] Determinar a satisfatibilidade conjunta das condições de cada assinatura e obter certificados de viabilidade/inviabilidade.
- [ ] Eliminar ou parametrizar os oito parâmetros restantes sob as desigualdades.
- [ ] Classificar quais assinaturas dos dez determinantes externos são realizáveis.
- [ ] Incorporar as 20 condições de interioridade dos segmentos internos.
- [ ] Provar a correspondência entre as condições algébricas e os cruzamentos próprios nos segmentos finitos.
- [ ] Distinguir assinaturas, regiões semialgébricas e componentes conexas.
- [ ] Não declarar que 126 é o total global.

## M=7 simétrico

- [ ] Recuperar auditoria_M7_M7.zip e conferir os três artefatos.
- [ ] Reexecutar as 1024 assinaturas com código versionado.
- [ ] Validar as 63 testemunhas racionais de cada orientação global.
- [ ] Validar os 961 certificados de inviabilidade.
- [ ] Confirmar que as condições de interioridade correspondem exatamente à geometria dos segmentos.
- [ ] Distinguir o número de assinaturas da contagem de componentes conexas.

## Outros resultados

- [ ] Consolidar a construção completa de M=5 com todas as coordenadas.
- [ ] Arquivar a família de M=4 e a verificação direta de admissibilidade.
- [x] Escrever prova completa do resultado geral em arquivo dedicado: `M3_M30_construcoes_maximas/demonstracao_geral_existencia_M_todo.md` foi substituída pela construção explícita cúbica, com exclusão algébrica dos casos D₀=0 e D₀≠0.
- [ ] Criar testes automatizados independentes para determinantes, cruzamentos próprios e ausência de concorrência tripla.

## Regra de preservação

Qualquer correção deve preservar o histórico: registrar a fórmula anterior, a fórmula corrigida, a causa do erro e o teste que detectou a divergência. Toda demonstração completa e toda derivação intermediária devem ser versionadas no diretório temático correspondente.



## Atualização — normalização geral M=7: classificação dos 35 sinais

Em 2026-12-10, foi concluída uma redução algébrica mais forte para a normalização
\(0<p<1<q<r<s<v\).

- O verificador M7/verificadores/reconstruir_regras_sinais_externos.py contém 15 implicações necessárias, com enumeração cumulativa:
  \(1024\to640\to512\to384\to288\to240\to215\to185\to157\to137\to125\to97\to80\to69\to68\to63\).
- As três últimas regras usam as identidades de ordenação de raízes:
\[
R_{247}-R_{257}=\frac{v-p}{(q-p)(r-p)}C_{2:245}>0,
\]
\[
R_{147}-R_{157}=\frac{v}{qr}C_{1:145}>0,
\]
\[
R_{257}-R_{357}=\frac{r-v}{(r-p)(r-1)}C_{3:235}<0.
\]
- Foram arquivadas 63 testemunhas racionais em M7/63_assinaturas_racionais.csv. Cada linha foi validada com aritmética exata: as 25 expressões orientadas das cadeias são positivas e os dez determinantes externos têm a assinatura indicada. A conferência do CSV versionado confirmou 63/63 linhas.
- As 63 assinaturas testemunhadas coincidem exatamente com os 63 vetores que sobrevivem às 15 regras. Assim, a classificação dos padrões de sinais dos 35 determinantes está completa **dentro desta normalização**.

### Errata preservada

A antiga implicação \(E_{247}<0\Rightarrow E_{146}<0\), derivada incorretamente de \(R_{247}-U_4\), é falsa e foi removida do verificador. A relação correta é
\[
R_{247}-U_2=\frac{v-p}{(q-p)(s-p)}E_{246},
\]
que prova \(E_{247}<0\Rightarrow E_{246}<0\). O contraexemplo racional e a correção estão registrados em M7/determinantes/sistemas_semialgebricos_assinaturas.md.

### Pendências que permanecem

- provar que a normalização \(0<p<1<q<r<s<v\) cobre todos os tipos de ordem globais relevantes;
- integrar as 20 condições de interioridade dos segmentos internos e provar a equivalência com cruzamentos próprios nos segmentos finitos;
- classificar regiões semialgébricas e componentes conexas, não apenas assinaturas;
- executar os scripts e pytest diretamente em checkout do repositório.

Portanto, **63 é a classificação completa de assinaturas na normalização estudada**, não uma afirmação de que existam exatamente 63 componentes globais de trajetórias admissíveis.


## Auditoria das 63 testemunhas racionais — 2026-12-10

Foi criado o verificador M7/verificadores/verificar_63_testemunhas.py, que lê o CSV e verifica com fractions.Fraction:
- a ordem estrita \(0<p<1<q<r<s<v\);
- os 25 termos orientados das cinco cadeias;
- os dez sinais externos declarados em cada assinatura;
- ausência de assinaturas externas repetidas.

Na conferência independente dos dados atuais do CSV, as 63 linhas têm IDs e assinaturas distintos, satisfazem a ordem estrita e os 35 determinantes (25 termos de cadeia e dez externos) têm exatamente os sinais declarados, sem zeros.

**Escopo estrito:** isto valida as testemunhas no sistema algébrico de determinantes da normalização. Não prova que as 25 desigualdades correspondam, sem hipótese adicional, a todas as condições de interioridade dos segmentos finitos; essa correspondência geométrica precisa ser explicitada e demonstrada. Também não prova que a normalização cubra todos os tipos de ordem, nem que as 63 assinaturas sejam a classificação global de componentes.

Pendências atualizadas:
- [x] Conferir exatamente as 63 linhas do CSV contra os 35 determinantes.
- [ ] Executar o verificador verificar_63_testemunhas.py no ambiente do repositório.
- [ ] Executar pytest em ambiente limpo.
- [ ] Derivar formalmente a correspondência entre as cinco cadeias e a interioridade de cada segmento S2,...,S6, incluindo o segmento ainda não explicitamente coberto.
- [ ] Verificar a cobertura da normalização e a classificação global de componentes.


## Atualização — interioridade geométrica M=7 — 2026-12-10

- [x] Avaliar exatamente as 20 condições de interioridade por testemunha, para os segmentos internos S2,...,S6.
- [x] Resultado independente: 1.260/1.260 condições estritas satisfeitas pelas 63 testemunhas racionais.
- [x] Criado verificadores/verificar_interioridade_63.py com fractions.Fraction.
- [x] Registrada a demonstração da dualidade ponto-reta e da escolha dos extremos livres em M7/demonstracoes/interioridade_geometrica_63_testemunhas.md.
- [ ] Executar o verificador no checkout do repositório e registrar a saída.
- [ ] Executar pytest em ambiente limpo.
- [ ] Demonstrar cobertura global da normalização por tipos de ordem.
- [ ] Investigar a conectividade/componentes do espaço geométrico; 63 assinaturas não implicam 63 componentes.

**Conclusão local:** cada uma das 63 testemunhas é geometricamente realizável sob a dualidade declarada; a exaustividade global e a classificação de componentes continuam abertas.


## 2026-12-10 — auditoria da cobertura das ordens de inclinação

- [x] Demonstrado que as sete inclinações duais são distintas, pois todos os pares de retas se intersectam em pontos finitos.
- [x] Fixada a orientação por t1<t3 e normalizados t1=0, t3=1, existem 7!/2=252 ordens relativas possíveis.
- [x] Identificado que a classe 0=t1<t2<t3=1<t4<t5<t6<t7, estudada na análise das 63 assinaturas, é apenas uma dessas classes.
- [ ] Determinar quais das 252 ordens são compatíveis com as condições de interioridade dos segmentos.
- [ ] Cobrir as classes restantes e só então discutir exaustividade global das assinaturas.

Detalhamento em `M7/demonstracoes/cobertura_ordens_inclinacoes_252.md`. O número 252 é combinatório, não uma afirmação de que todas as ordens sejam geometricamente realizáveis.


## Correção de contagem — 2026-12-10

A contagem anterior de 252 ordens estava errada por um fator 10. O número correto é \(7!/2=5040/2=2520\). A condição \(t_1<t_3\) seleciona metade das 7! permutações. Portanto, são 2.520 classes de ordem após fixar a orientação e normalizar \(t_1=0,t_3=1\). Esta correção substitui toda ocorrência de 252 como contagem global.


## Certificados universais com gaps variáveis — atualização de 2026-12-10

Registro detalhado: [M7/auditorias/certificados_gordan_variaveis_gaps_lote_230.md](../M7/auditorias/certificados_gordan_variaveis_gaps_lote_230.md).

- [x] Registrar o escopo do sistema: 50 desigualdades estritas em sete variáveis z, sendo 40 condições de interioridade e dez sinais externos.
- [x] Registrar a parametrização das inclinações por seis gaps positivos.
- [x] Registrar o mecanismo de certificado: escalas polinomiais positivas q_i(d) e vetor racional constante mu não negativo com mu^T B(d) identicamente nulo.
- [x] Registrar as contagens comunicadas: 230 certificados exatos, 213 com suporte 4 e 17 com suporte 6; 93 pares permanecem sem certificado por este procedimento.
- [ ] Incorporar o CSV completo dos 230 certificados.
- [ ] Incorporar o script exato usado para gerar/racionalizar os candidatos.
- [ ] Incorporar um verificador independente para os 230 certificados.
- [ ] Comparar formalmente as chaves dos 230 certificados com o CSV dos 72 anteriores.
- [ ] Confirmar a contagem de certificados realmente novos; não assumir 158 antes da comparação.
- [ ] Executar o verificador em checkout limpo e registrar versão das dependências, comando, saída e hashes dos artefatos.
- [ ] Atualizar o inventário dos 323 pares com estado individual: certificado universal, testemunha, ou ainda não classificado.

**Nota epistemológica:** os 93 pares sem certificado não são, por isso, classificados como viáveis. O resultado dos 230 só cobre os pares efetivamente presentes no conjunto de dados original da execução.


## 2026-12-10 — redução do crescimento das coordenadas da construção combinatória

- [x] Substituir lambda=1/(10M^3) por lambda=1/ceil(5M^(5/2)), mantendo a exclusão de concorrência nos casos D0=0 e D0!=0.
- [x] Obter coordenadas inteiras X_k=nk, Y_k=nk^2+k^3, com n=ceil(5M^(5/2)).
- [x] Demonstrar crescimento máximo O(M^(9/2)), melhor que O(M^5).
- [ ] Investigar se o limite de |D2| pode ser reduzido usando a estrutura das cordas mutuamente cruzantes.
- [ ] Investigar se é possível obter expoente menor que 9/2 ou provar uma cota inferior para o tamanho das coordenadas.

A melhoria é um corolário demonstrado, não uma alegação de optimalidade. Ver refinamento_coordenadas_O_M_9_2.md.


## 2026-12-10 — refinamento da constante de D2

- [x] Melhorar a estimativa universal para |D2|<=12M^5 usando 0<=q<=3M² e 0<=ps<=2M³.
- [x] Reduzir n de ceil(5M^(5/2)) para ceil(4M^(5/2)); a razão do termo quadrático fica <=3/4.
- [ ] Encontrar uma estimativa condicional de |D2| em função de |D0| que reduza o expoente das coordenadas.


## 2026-12-10 — contraexemplo a uma cota condicional quadrática para D₂

Foi encontrada uma família exata de gaps positivos para três cordas mutuamente cruzantes, com extremos distintos:
\[
(x,y,z,w,v)=(1,t,t+1,1,2t^2+3t+1),\quad t\ge1.
\]
Nela, \(D_0=-1\), \(D_2=(2t+3)(4t^5+18t^4+32t^3+25t^2+t-8)\), e o comprimento do intervalo é \(M=2t^2+5t+4\). Portanto \(|D_2|/(M^2|D_0|)\to\infty\). Isso refuta uma cota universal \(|D_2|\le C M^2|D_0|\) para todas as triplas mutuamente cruzantes, sem hipóteses adicionais.

- [x] Construir família integral com \(|D_0|=1\).
- [x] Calcular exatamente \(D_2\) e o comprimento M.
- [x] Demonstrar que a razão normalizada cresce sem limite.
- [ ] Buscar cotas condicionais com hipóteses específicas das arestas da permutação par/ímpar.
- [ ] Investigar outras ordens de crescimento para \(|D_2|\) em função de M e \(|D_0|\).

**Limite da conclusão:** não foi provada uma cota alternativa, nem a optimalidade do expoente 9/2 das coordenadas. O contraexemplo limita a estratégia de usar apenas cruzamento mútuo das três cordas. Detalhes e fórmula fechada em M3_M30_construcoes_maximas/contraexemplo_cota_condicional_D2_M2.md.
