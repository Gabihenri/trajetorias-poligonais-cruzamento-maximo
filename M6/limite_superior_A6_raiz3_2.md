# M=6 — limite angular superior universal

Data: 10/12/2026  
Objeto: funcional angular
\[
a(P)=\min_{1\le i<j\le 6,\ j-i\ge2}|\sin(\theta_i-\theta_j)|.
\]

## Teorema

Para toda trajetória admissível de seis segmentos,
\[
\boxed{a(P)\le \frac{\sqrt3}{2}},
\qquad\text{e portanto}\qquad
\boxed{A_6\le \frac{\sqrt3}{2}}.
\]

## Demonstração

Considere apenas os três segmentos \(S_1,S_3,S_5\). Cada par deles é não consecutivo, de modo que os três valores
\[
|\sin(\theta_1-\theta_3)|,\quad
|\sin(\theta_1-\theta_5)|,\quad
|\sin(\theta_3-\theta_5)|
\]
são incluídos no conjunto sobre o qual se toma o mínimo que define \(a(P)\).

Uma direção de reta é um ponto do círculo projetivo \(\mathbb R/\pi\mathbb Z\), cuja circunferência tem comprimento angular \(\pi\). Para três pontos nesse círculo, pelo menos um dos três arcos circulares consecutivos entre pontos ordenados tem comprimento no máximo \(\pi/3\), pois a soma dos três arcos é \(\pi\). Logo, a distância angular projetiva de algum par é no máximo \(\pi/3\).

Se \(\delta\in[0,\pi/2]\) é a distância angular projetiva entre esse par, então
\[
|\sin(\theta_i-\theta_j)|=\sin\delta
\le\sin(\pi/3)=\frac{\sqrt3}{2}.
\]
Como esse par é um dos pares considerados na definição de \(a(P)\), segue que
\[
a(P)\le\frac{\sqrt3}{2}.
\]
Tomando o supremo sobre todas as trajetórias admissíveis, obtemos
\[
A_6\le\frac{\sqrt3}{2}.
\]
\(\square\)

## Condição necessária para igualdade

Se uma trajetória satisfizer \(a(P)=\sqrt3/2\), então cada par entre \(S_1,S_3,S_5\) precisa ter seno absoluto pelo menos \(\sqrt3/2\). Isso força as três direções projetivas a estarem separadas exatamente por \(\pi/3\), isto é, formarem um conjunto equiespaçado no círculo projetivo.

O mesmo argumento aplicado a \(S_2,S_4,S_6\) impõe a mesma condição ao trio par. Essas são condições necessárias, não uma prova de que a igualdade seja geometricamente realizável.

## O que o teorema não afirma

- Não prova que \(A_6=\sqrt3/2\).
- Não prova que o supremo seja atingido ou não atingido.
- Não valida o candidato numérico histórico reportado como \(0{,}86598\).
- Não usa nem depende da amostra aleatória de 1.000 trajetórias.

## Próximo problema

Investigar a compatibilidade geométrica das duas condições de igualdade (trio ímpar e trio par), simultaneamente com a admissibilidade: todos os pares não consecutivos devem cruzar propriamente, os pontos de cruzamento devem ser distintos e não pode haver concorrência tripla. Em paralelo, recuperar as coordenadas originais do candidato histórico de M6 para obter um limite inferior certificado.

## Classificação epistemológica

**Demonstrado:** limite superior universal \(A_6\le\sqrt3/2\) e condições necessárias para igualdade.

**Em aberto:** atingibilidade, valor exato de \(A_6\), existência de sequência admissível aproximando o limite e certificação do candidato \(0{,}86598\).
