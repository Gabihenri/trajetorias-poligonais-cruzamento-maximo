# M25 — estado inicial da investigação

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## 1. Cota superior demonstrada

Para uma trajetória admissível com 25 segmentos, os 13 segmentos ímpares
\[
S_1,S_3,\ldots,S_{25}
\]
são dois a dois não consecutivos. Suas direções são 13 pontos distintos no círculo projetivo, de comprimento angular \(\pi\). Se \(\delta\) é a menor distância angular projetiva entre direções de segmentos não consecutivos, as 13 lacunas cíclicas somam \(\pi\), portanto
\[
\delta\leq\pi/13.
\]
Como \(a(P)=\sin\delta\) no intervalo angular relevante,
\[
\boxed{A_{25}\leq\sin(\pi/13).}
\]

## 2. Candidato angular

A configuração angular equiespaçada
\[
\theta_i=(i-1)\pi/26,\quad i=1,\ldots,25
\]
tem separação angular mínima \(\pi/13\) entre pares não consecutivos. Em particular, o par terminal \((S_1,S_{25})\) tem distância projetiva \(\pi/13\).

Essa configuração é apenas candidata. Ainda não foi encontrada nem certificada uma sequência de offsets \(c_i\) que produza uma trajetória admissível com essas direções.

## 3. Condições que faltam

Para os suportes
\[
L_i:-\sin\theta_i\,x+\cos\theta_i\,y=c_i,
\]
é necessário determinar offsets e extremos tais que:

1. todos os determinantes de triplas de suportes sejam não nulos;
2. em cada suporte interno, todos os cruzamentos com suportes não consecutivos estejam estritamente entre os dois vértices adjacentes;
3. nos dois suportes terminais, os cruzamentos não consecutivos estejam estritamente entre o extremo escolhido e o vértice interno;
4. todos os pares não consecutivos cruzem propriamente e em pontos distintos.

O problema dos offsets, para direções fixas, pode ser formulado por desigualdades lineares após fixar a ordem dos dois parâmetros dos vértices adjacentes em cada suporte. Uma próxima abordagem é identificar padrões coerentes dessas ordens e resolver os sistemas de viabilidade, depois certificar a solução com aritmética racional intervalar.

## 4. Estado epistêmico

- Cota superior: demonstrada.
- Configuração angular candidata: identificada.
- Construção admissível: em aberto.
- Valor exato de A25: em aberto.
- A fórmula conjectural A25=sin(pi/13) não deve ser anunciada como teorema até existir uma construção admissível certificada.

Nenhuma alteração na branch main.
