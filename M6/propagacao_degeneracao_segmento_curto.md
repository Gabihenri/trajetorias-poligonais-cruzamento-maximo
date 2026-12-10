# Propagação da degeneração de segmentos curtos — M6

**Data:** 10/12/2026  
**Classificação:** proposição demonstrada, sob as hipóteses de admissibilidade e os lemas de estabilidade/obstrução local já registrados.

## 1. Contexto

Considere uma sequência de trajetórias admissíveis com seis segmentos, normalizadas por diâmetro, e
\[
a(P^{(n)})\longrightarrow \sqrt3/2.
\]
O resultado anterior estabelece que o menor comprimento dos seis segmentos tende a zero ao longo de alguma subsequência.

A estabilidade angular fornece, nessa sequência,
\[
d_\pi(\theta_1,\theta_2),\quad
d_\pi(\theta_3,\theta_4),\quad
d_\pi(\theta_5,\theta_6)\longrightarrow0.
\]

## 2. Lema de propagação local

Sejam dois segmentos consecutivos \(U_n,V_n\), com direções cuja distância projetiva tende a zero, e uma transversal \(T_n\) que cruza propriamente ambos. Denote os cruzamentos por \(X_n,Y_n\).

Se
\[
|X_n-Y_n|\longrightarrow0,
\]
então
\[
\min\{|U_n|,|V_n|\}\longrightarrow0
\]
ao longo da sequência, desde que a classe proíba sobreposição colinear dos segmentos consecutivos.

**Demonstração.** Se a conclusão fosse falsa, existiria subsequência e \(\delta>0\) com ambos os comprimentos pelo menos \(\delta\). As direções se tornam paralelas, os cruzamentos convergem ao mesmo ponto e a transversal permanece angularmente separada das duas direções no caso M6 quase ótimo. A proposição de obstrução por separação angular então fornece contradição. Portanto o mínimo dos comprimentos tende a zero. \(\square\)

## 3. Aplicação a M6

Seja \(S_1^{(n)}\) um segmento cujo comprimento tende a zero. Como os cruzamentos próprios
\[
X_{13}=S_1\cap S_3,\quad X_{14}=S_1\cap S_4,\quad
X_{15}=S_1\cap S_5,\quad X_{16}=S_1\cap S_6
\]
pertencem todos a \(S_1\), temos
\[
|X_{13}-X_{14}|\le |S_1|\to0,
\qquad
|X_{15}-X_{16}|\le |S_1|\to0.
\]

Aplicando o lema local ao par consecutivo \((S_3,S_4)\), com transversal \(S_1\), e ao par \((S_5,S_6)\), também com transversal \(S_1\), obtemos:
\[
\boxed{\min\{|S_3|,|S_4|\}\to0,}
\]
\[
\boxed{\min\{|S_5|,|S_6|\}\to0.}
\]

Portanto, se \(S_1\) é o segmento que degenera, pelo menos um segmento de cada par \((S_3,S_4)\) e \((S_5,S_6)\) também degenera. A conclusão é simétrica por reversão da trajetória para o caso de \(S_6\) curto.

## 4. O que ainda não foi provado

- Não se concluiu que três segmentos degenerando sejam impossíveis.
- Não se concluiu que os índices degenerados tenham de ser exatamente determinados.
- Não se pode aplicar automaticamente o mesmo argumento a qualquer par: é necessário que os dois segmentos sejam consecutivos, que ambos sejam cruzados pela mesma transversal e que seus cruzamentos se aproximem.
- O resultado não prova \(A_6<\sqrt3/2\).

## 5. Próximo alvo

Classificar as possíveis combinações de índices que podem tender a comprimento zero. Para cada combinação, usar os cruzamentos obrigatórios restantes para tentar produzir uma nova aplicação do lema local ou uma contradição de ordem/interioridade.

**Dependência de definição:** a prova usa a proibição de sobreposição colinear também para segmentos consecutivos, conforme a formulação do Documento Mestre.
