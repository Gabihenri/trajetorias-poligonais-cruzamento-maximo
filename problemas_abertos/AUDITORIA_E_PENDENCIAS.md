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
- [ ] Escrever provas completas do resultado geral em arquivo dedicado.
- [ ] Criar testes automatizados independentes para determinantes, cruzamentos próprios e ausência de concorrência tripla.

## Regra de preservação

Qualquer correção deve preservar o histórico: registrar a fórmula anterior, a fórmula corrigida, a causa do erro e o teste que detectou a divergência. Toda demonstração completa e toda derivação intermediária devem ser versionadas no diretório temático correspondente.

