# M13 — auditoria numérica do sistema de offsets na configuração angular de igualdade

## Objetivo

Fixar as direções
\[
\theta_i=(i-1)\pi/14,\quad i=1,\ldots,13,
\]
e testar se existem offsets \(c_i\) para as retas
\[
L_i:-\sin(\theta_i)x+\cos(\theta_i)y=c_i
\]
tais que todos os cruzamentos exigidos ocorram no interior dos segmentos delimitados pelas interseções com as retas consecutivas.

## Formulação linear

Seja \(d_i=(\cos\theta_i,\sin\theta_i)\), vetor tangente unitário à reta \(L_i\). Para \(j\ne i\), denote por
\[
t_{ij}=d_i\cdot(L_i\cap L_j)
\]
a coordenada tangencial do cruzamento na reta \(L_i\). Como a interseção de duas retas com direções fixas é linear nos offsets, cada \(t_{ij}\) é uma função linear de \(c_i,c_j\).

Para cada segmento interno \(S_i\), os extremos são \(L_{i-1}\cap L_i\) e \(L_i\cap L_{i+1}\). Escolhida uma orientação \(\sigma_i\in\{-1,+1\}\), todas as interseções não consecutivas precisam satisfazer
\[
\sigma_i(t_{ij}-t_{i,i-1})>0,
\qquad
\sigma_i(t_{i,i+1}-t_{ij})>0
\]
para todo \(j\notin\{i-1,i,i+1\}\). Uma margem comum \(\delta>0\) transforma as desigualdades estritas em um problema de viabilidade linear.

## Resultado computacional

Foi resolvido o problema de programação linear para todas as
\[
2^{11}=2048
\]
escolhas de orientação dos segmentos internos \(S_2,\ldots,S_{12}\) (índices matemáticos começando em 1). Em cada caso, foi exigida margem comum estritamente positiva. Nenhuma combinação foi considerada viável.

Foi feita também uma checagem reduzida usando apenas os cruzamentos com as retas de índices \(i-2\) e \(i+2\), quando existentes. Também não houve combinação viável.

## Reprodutibilidade e limitações

A auditoria independente foi executada com scipy.optimize.linprog (HiGHS), usando coeficientes trigonométricos em ponto flutuante. Uma variável de translação foi fixada por \(c_1=0\), sem perda de generalidade, e a variável de margem foi maximizada sob as desigualdades lineares.

**Classificação: evidência numérica, não prova.** Não foi produzido certificado racional/exato de Farkas, e os coeficientes envolvem senos e cossenos de múltiplos de \(\pi/14\). Portanto, a ausência de solução numérica não deve ser anunciada como impossibilidade matemática demonstrada.

## O que permanece em aberto

1. Produzir certificado exato de inviabilidade para a configuração angular de igualdade, idealmente no campo real ciclotômico associado a \(\pi/14\).
2. Se a igualdade exata for impossível, investigar se há uma sequência de direções e offsets admissíveis convergindo para ela. A não atingibilidade não implica que a cota não seja o supremo.
3. Determinar o valor efetivo de \(A_{13}\).

## Interpretação

O sistema linear captura as condições de interioridade dos cruzamentos para os onze segmentos internos. Os segmentos extremos podem ser prolongados após a escolha dos offsets, mas isso não corrige uma falha de interioridade em qualquer segmento interno. A auditoria é, portanto, um teste necessário para a realização da configuração de igualdade, não uma solução do problema angular de M13.
