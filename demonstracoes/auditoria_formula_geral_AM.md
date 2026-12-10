# Auditoria matemática da fórmula geral para A_M

Data da auditoria documental: 10/12/2026  
Objeto: afirmação do Documento Mestre
\[
A_M=\sin\!\left(\frac{\pi}{\lceil M/2\rceil}\right),\qquad M\ge3,
\]
com máximo atingido para M ímpar e supremo não atingido para M par.

## 1. Escopo e critério

Esta auditoria verifica se o texto atualmente versionado contém uma demonstração completa e reproduzível da fórmula. Ela não substitui uma auditoria independente de toda a literatura nem declara a fórmula falsa. A distinção central é entre:
- validade de um argumento parcial;
- existência de uma construção descrita;
- prova de que a construção satisfaz todas as condições de admissibilidade;
- conclusão do valor ótimo, combinando limite superior e limite inferior.

## 2. Definições que precisam permanecer fixas

Uma trajetória tem vértices P_0,...,P_M e segmentos S_i=P_{i-1}P_i. A admissibilidade exige:
1. segmentos não degenerados;
2. para todo par |i-j|>=2, S_i e S_j se intersectam em um ponto interior de ambos;
3. todos esses pontos são distintos;
4. nenhuma tripla de segmentos é concorrente;
5. não há sobreposição colinear.

O funcional é
\[
a(P)=\min_{|i-j|\ge2}|\sin(\theta_i-\theta_j)|,
\qquad A_M=\sup_{P\in\mathcal C_M}a(P).
\]
As direções são consideradas módulo pi. Esta convenção deve ser explicitada em toda prova, assim como a distinção entre reta suporte e segmento finito.

## 3. Auditoria do limite superior

O argumento registrado seleciona os segmentos de índices ímpares:
\[
S_1,S_3,S_5,\ldots
\]
Eles são dois a dois não consecutivos. Portanto, para uma trajetória admissível, suas direções são distintas módulo pi: se duas fossem paralelas, não poderiam se cruzar propriamente em um ponto finito.

Há n=ceil(M/2) direções distintas no círculo de direções de comprimento pi. Ordenando-as ciclicamente, a soma dos n intervalos consecutivos é pi; logo algum intervalo tem comprimento <=pi/n. Como
\[
|\sin(\theta_i-\theta_j)|
\]
é a função seno do menor ângulo não orientado entre as direções, conclui-se
\[
a(P)\le\sin(\pi/n)
\]
quando pi/n<=pi/2, isto é, n>=2. Para M>=3, n>=2. O argumento fornece o limite superior proposto.

**Pontos que a redação final deve explicitar:** (i) por que direções coincidentes módulo pi contradizem cruzamento próprio; (ii) por que o menor intervalo circular controla o menor ângulo não orientado; (iii) por que o seno é crescente no intervalo [0,pi/2].

Classificação desta parte: argumento matemático essencialmente completo, com pequenos detalhes de redação a formalizar.

## 4. Auditoria da construção tangencial registrada

O Documento Mestre considera
\[
L_i:\ -\sin\theta_i\,x+\cos\theta_i\,y=(-1)^i
\]
e a parametrização
\[
X_i(t)=(-1)^i(-\sin\theta_i,\cos\theta_i)
+t(\cos\theta_i,\sin\theta_i).
\]

A equação define retas tangentes à circunferência unitária porque o vetor normal unitário tem produto escalar com o ponto de tangência igual a (-1)^i. Para direções distintas módulo pi, duas retas tangentes distintas se intersectam em um ponto finito. Três tangentes distintas a uma circunferência não podem passar por um mesmo ponto: um ponto exterior tem no máximo duas tangentes, e pontos interiores não têm tangentes reais.

O texto registra fórmulas para os parâmetros t_ij e afirma que a monotonicidade de tan e cot ordena os cruzamentos. Contudo, para constituir prova da trajetória poligonal, ainda é necessário apresentar, sem saltos:

1. derivação algébrica das fórmulas de t_ij a partir de X_i(t)=X_j(s);
2. tratamento separado dos casos j>i e j<i, incluindo os sinais de (-1)^i;
3. prova de que, em cada segmento interno i, todos os parâmetros dos cruzamentos obrigatórios ficam em uma ordem linear compatível;
4. definição explícita dos dois extremos do segmento S_i e demonstração de que os cruzamentos exigidos ficam estritamente entre eles;
5. demonstração de que os pontos de cruzamento de pares distintos são distintos — a ausência de concorrência tripla é suficiente para triplas de retas distintas, mas deve ser conectada formalmente à lista de pares não consecutivos;
6. prova de que o encadeamento dos segmentos escolhidos produz uma única trajetória P_0,...,P_M, sem segmentos degenerados.

A frase “a monotonicidade das funções cotangente e tangente fornece a ordenação” não substitui a tabela completa de intervalos e desigualdades para cada par de índices. Ela precisa ser expandida em um lema com demonstração.

Classificação desta parte: construção candidata bem especificada; admissibilidade geral ainda não está demonstrada integralmente no conjunto documental consultado.

## 5. Caso M ímpar

Para M=2n-1, o texto toma
\[
h=\frac{\pi}{2n},\qquad\theta_i=(i-1)h.
\]
A diferença entre direções de segmentos não consecutivos é pelo menos 2h módulo pi, e o conjunto de diferenças efetivas inclui o extremo complementar. A avaliação do mínimo angular deve ser apresentada com cuidado, pois as direções são tomadas módulo pi e o funcional usa seno absoluto.

O cálculo de valor do funcional para a configuração de direções é compatível com
\[
\sin(2h)=\sin(\pi/n).
\]
Mas isso só fornece a realização do valor se a construção tangencial satisfizer as condições de segmentos finitos da Seção 4. Portanto, o argumento de valor angular e o argumento de admissibilidade devem ser tratados separadamente.

Classificação: cálculo angular simples; realização admissível depende do lema de ordenação/interioridade ainda a escrever.

## 6. Caso M par

Para M=2n, o texto usa
\[
\delta=\frac{\pi}{n},\quad 0<\varepsilon<\delta,
\]
\[
\theta_{2k-1}=(k-1)\delta,\qquad
\theta_{2k}=(k-1)\delta+\varepsilon.
\]
A afirmação
\[
a(P_\varepsilon)=\sin(\delta-\varepsilon)
\]
exige verificar todas as diferenças entre índices não consecutivos, não apenas a diferença entre os pares de direções mais próximos. Essa verificação deve ser explicitada em uma tabela por paridade e distância dos índices, considerando a distância circular módulo pi.

Mesmo que o cálculo angular esteja correto, para provar que o valor é aproximado por trajetórias admissíveis é necessário aplicar o lema de admissibilidade tangencial para cada epsilon. Para provar não atingimento, o limite superior isoladamente não basta: é preciso mostrar que a igualdade no limite superior forçaria uma configuração incompatível com as restrições de cruzamento próprio/ordenação, ou fornecer argumento equivalente. O texto atual afirma “não é atingido”, mas não apresenta essa prova de impossibilidade.

Classificação: família angular registrada; cálculo global de a(P_epsilon) e prova de não atingimento precisam de demonstração explícita.

## 7. Inconsistências documentais detectadas

1. O README afirma que a documentação separa resultados demonstrados, computacionais e conjecturas, mas o Documento Mestre declara a fórmula geral como demonstrada sem apontar para uma prova completa e auditada.
2. O próprio Documento Mestre diz que a consolidação editorial da prova completa e dos detalhes de admissibilidade ainda deve ser feita.
3. O arquivo de auditoria de M=7 mantém pendências sobre cobertura global de tipos de ordem, interioridade e componentes. Isso não refuta a fórmula geral, mas impede usar os resultados parciais de M=7 como se fossem prova independente da exaustividade global.
4. M4 e M5 ainda não têm, nos READMEs consultados, demonstrações completas arquivadas com todos os dados geométricos necessários.
5. O registro de M=5 diz que as coordenadas completas precisam ser recuperadas do registro original; portanto, não se deve preencher esse dado por reconstrução aproximada.

## 8. Correção editorial necessária

Até que o lema geral de admissibilidade e o caso par de não atingimento estejam demonstrados em arquivos dedicados, a fórmula deve ser rotulada no índice como **resultado geral registrado, com prova ainda pendente de consolidação e auditoria documental**. Não se deve apagá-la nem rebaixá-la silenciosamente a conjectura: a ação correta é preservar a afirmação histórica e tornar explícito o estado da prova disponível no repositório.

## 9. Plano de fechamento da prova

- [ ] Derivar t_ij diretamente das equações das retas e verificar simbolicamente os quatro casos de paridade/ordem.
- [ ] Produzir tabela geral de sinais e intervalos dos parâmetros t_ij para cada segmento interno.
- [ ] Provar o lema de ordenação estrita e escolher os extremos P_0 e P_M.
- [ ] Provar ausência de concorrência tripla e distinção de todos os cruzamentos exigidos.
- [ ] Verificar o mínimo angular para M ímpar.
- [ ] Verificar o mínimo angular para M par, cobrindo todos os pares não consecutivos.
- [ ] Provar que o supremo par não é atingido.
- [ ] Conferir separadamente M=3, M=4 e M=5 como casos-base.
- [ ] Conectar a prova geral aos arquivos particulares sem duplicar argumentos nem ocultar hipóteses.

## 10. Conclusão da auditoria

O limite superior tem uma demonstração curta e recuperável. O Documento Mestre contém uma construção tangencial explícita e fórmulas de interseção, mas a demonstração de admissibilidade dos segmentos finitos está resumida em uma afirmação de monotonicidade, sem a análise completa de sinais e intervalos. A não atingibilidade no caso par também está afirmada sem prova no texto consultado.

**Conclusão documental:** a fórmula geral está registrada como resultado histórico, mas o repositório consultado ainda não contém, nos documentos auditados, uma prova completa e autocontida de todas as suas partes. É necessário completar a demonstração antes de classificar a prova geral como integralmente auditada.
