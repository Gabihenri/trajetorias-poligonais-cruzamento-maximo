# M=8 — linearização e sinais de segunda ordem no esqueleto S5*=S6*=0

**Classificação:** cálculo local exato dos determinantes para quatro pares críticos; testemunha de compatibilidade de sinais nesses pares, não construção admissível global.

## 1. Configuração-limite representativa

Usamos O=(0,0) e
\[
\begin{aligned}
&P_0=(-1,0),\ P_1=(1,0),\ P_2=P_4=P_5=P_6=O,\\
&P_3=(2,2),\ P_7=(1,-1),\ P_8=(-1,1).
\end{aligned}
\]
Isso representa o esqueleto em que S1,S2 estão na horizontal, S3,S4 coincidem na diagonal y=x, S5=S6={O}, e S7 está contido em S8 na diagonal y=-x.

Escrevemos
\[
P_k(\varepsilon)=P_k^*+\varepsilon(x_k,y_k)+O(\varepsilon^2).
\]
Para segmentos AB e CD, os quatro determinantes de cruzamento próprio são
\[
[A,B,C],\ [A,B,D],\ [C,D,A],\ [C,D,B],
\]
e os produtos do primeiro com o segundo e do terceiro com o quarto devem ser estritamente negativos.

## 2. Restrição angular que não pode ser omitida

Como S5 e S6 têm direção-limite vertical e seus comprimentos são da ordem de ε neste ramo, seus deslocamentos horizontais de primeira ordem devem coincidir:
\[
\boxed{x_4=x_5=x_6=:a.}
\]
Não seria legítimo escolher deslocamentos horizontais independentes para P4,P5,P6 e depois afirmar que as direções continuam próximas da vertical.

Sob essa restrição, os determinantes que tinham termo linear nulo passam a ter os seguintes coeficientes quadráticos:
\[
[P_4,P_5,P_2]_{\varepsilon^2}
=(x_2-a)(y_4-y_5),
\]
\[
[P_5,P_6,P_2]_{\varepsilon^2}
=(x_2-a)(y_5-y_6).
\]
Os termos são geralmente não nulos. Logo, a análise correta é quadrática, não necessariamente cúbica.

## 3. Testemunha racional para quatro pares

Escolha
\[
x_2=-1,\quad a=x_4=x_5=x_6=0,
\]
\[
y_2=0,\quad y_4=1,\quad y_5=-1,\quad y_6=2,
\]
e escolha y0,y1 de modo que y0+y1=0.

Os coeficientes dominantes dos quatro determinantes, na ordem indicada na seção 1, são:

| Par | Quatro coeficientes dominantes | Produtos |
|---|---|---|
| (1,5) | (2, -2, -2, 2) | -4 e -4 |
| (1,6) | (-2, 4, 3, -3) | -8 e -9 |
| (2,5) | (-1, 1, 2, -2) | -1 e -4 |
| (2,6) | (1, -2, -3, 3) | -2 e -9 |

Todos os produtos são negativos, como exigido para cruzamento próprio. A igualdade x4=x5=x6 respeita a direção vertical-limite de S5 e S6 ao primeiro nível de escala.

## 4. O que foi e não foi demonstrado

**Demonstrado:** não há obstrução de sinais, nesses quatro pares, até a ordem dominante calculada. Em particular, os termos quadráticos de (2,5) e (2,6) podem ter os sinais necessários simultaneamente, mesmo impondo a restrição angular dos segmentos que colapsam.

**Não demonstrado:** compatibilidade com os outros pares obrigatórios; ausência de concorrências triplas; distinção dos 21 pontos de cruzamento; interioridade dos parâmetros em todos os segmentos; e existência de uma trajetória admissível para ε>0.

A testemunha é local e parcial. Não determina A8 nem prova que o ramo excepcional seja realizável.

## 5. Próxima etapa

Completar as desigualdades dominantes para os demais pares usando a mesma parametrização, incluindo os pares que envolvem S3,S4,S7,S8. Só se o sistema completo for viável devemos construir uma família polinomial/racional e verificar todas as condições estritas.
