# M8 — construção-limite admissível: A8 = sqrt(2)/2, sem atingir o supremo

## Teorema

Para trajetórias poligonais admissíveis com oito segmentos, vale:
\[
\boxed{A_8=\frac{\sqrt2}{2},\qquad
\text{o supremo não é atingido}.}
\]

A cota superior e a não atingibilidade já haviam sido demonstradas na investigação anterior. Este documento fecha a cota inferior por uma família explícita, com certificado simbólico de todas as condições de admissibilidade.

## Família racional

Defina:
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i,
\qquad 0<\varepsilon<\varepsilon_0,
\]
com
\[
\begin{array}{c|c|c}
i&P_i^*&U_i\\\hline
0&(1,0)&(0,0)\\
1&(0,0)&(-1992569/10^6,\ 37917/62500)\\
2&(0,0)&(1993079/10^6,\ 122911/200000)\\
3&(-1,-1)&(-329531/250000,\ -50951/250000)\\
4&(0,0)&(1162313/10^6,\ 835379/500000)\\
5&(0,-1)&(1438493/10^6,\ -11183/200000)\\
6&(0,0)&(-42393/62500,\ 37361/25000)\\
7&(1,-1)&(59073/125000,\ -900847/10^6)\\
8&(-1,1)&(1226553/10^6,\ 348117/500000)
\end{array}
\]

O esqueleto-limite tem as quatro classes de direções:
\[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)
\pmod\pi.
\]
O segmento S2 colapsa em Q=(0,0), enquanto os outros sete têm limites não degenerados. A correção decisiva é \\(U_{2,y}=U_{1,y}\\), de modo que \\(S_2(\\varepsilon)=(3985648\\varepsilon/10^6,0)\\) é exatamente horizontal para todo \\(\\varepsilon>0\\).

## Certificado das 21 interseções próprias

Para cada par não consecutivo \((i,j)\), com \(1\le i<j\le8\) e \(j-i\ge2\), defina:
\[
\begin{aligned}
a_1&=\det(P_i-P_{i-1},P_{j-1}-P_{i-1}),\\
a_2&=\det(P_i-P_{i-1},P_j-P_{i-1}),\\
b_1&=\det(P_j-P_{j-1},P_{i-1}-P_{j-1}),\\
b_2&=\det(P_j-P_{j-1},P_i-P_{j-1}).
\end{aligned}
\]
O cruzamento é próprio exatamente quando \(a_1a_2<0\) e \(b_1b_2<0\).

Há 21 pares e 42 produtos. Para a família acima, o primeiro termo não nulo de cada um dos 42 polinômios-produto em \(\varepsilon\) tem coeficiente estritamente negativo. Logo, existe \(\varepsilon_1>0\) tal que os 42 produtos são negativos simultaneamente para todo \(0<\varepsilon<\varepsilon_1\). Isso prova os 21 cruzamentos próprios.

## Distinção dos cruzamentos e ausência de concorrências triplas

Os pontos de interseção são funções racionais de \(\varepsilon\). A verificação simbólica confirma:
- para cada um dos 210 pares de pontos de cruzamento, ao menos uma coordenada da diferença tem numerador polinomial não identicamente nulo;
- para cada um dos 126 casos formados por um cruzamento e uma terceira reta-suporte, o determinante de colinearidade tem numerador polinomial não identicamente nulo.

Consequentemente, para todo epsilon positivo suficientemente pequeno:
- os 21 pontos de cruzamento são dois a dois distintos;
- nenhuma terceira reta-suporte passa por qualquer ponto de cruzamento de um par não consecutivo;
- em particular, não há concorrência de três ou mais segmentos nos pontos de cruzamento.

Além disso:
- os oito segmentos são não degenerados;
- os sete pares consecutivos têm determinante de direções não identicamente nulo, portanto não são colineares para epsilon suficientemente pequeno;
- não há sobreposição colinear de segmentos consecutivos.

Todas essas afirmações são simultâneas porque há apenas um número finito de polinômios a controlar. Cada polinômio relevante tem primeiro coeficiente não nulo; reduzindo \(\varepsilon_0\), se necessário, todos mantêm o sinal ou permanecem não nulos em \((0,\varepsilon_0)\).

## Limite do funcional angular

As direções dos oito segmentos convergem, módulo pi, a:
\[
0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4.
\]
Como cada classe aparece em um par de segmentos consecutivos, todo par não consecutivo tem classes-limite distintas. Assim:
\[
\lim_{\varepsilon\to0^+}a(P(\varepsilon))
=\min\{\sin(\pi/4),\sin(\pi/2)\}
=\frac{\sqrt2}{2}.
\]
Logo:
\[
A_8\ge\frac{\sqrt2}{2}.
\]
Com a cota superior anterior \(A_8\le\sqrt2/2\), conclui-se:
\[
\boxed{A_8=\sqrt2/2.}
\]
A não atingibilidade já provada implica que o valor é um supremo não máximo.

## Reprodutibilidade

O verificador exato em SymPy está em:
\texttt{M8/verificadores/verificar\_familia\_limite\_A8.py}.

Ele verifica simbolicamente:
- 42 produtos estritos de cruzamento;
- 210 testes de distinção dos pontos;
- 126 testes de não passagem de uma terceira reta por um ponto de cruzamento;
- 7 testes de não colinearidade de pares consecutivos;
- não degenerescência dos segmentos.

O verificador não depende de aproximações de ponto flutuante. Ele também verifica explicitamente que \\(S_2\\) é exatamente horizontal. A versão anterior tinha uma pequena inclinação residual em \\(S_2\\), que reduzia o limite angular; essa versão corrigida substitui a anterior.

## Classificação

- Cota superior \(A_8\le\sqrt2/2\): **provada anteriormente**.
- Família admissível para todo epsilon suficientemente pequeno: **provada por certificado polinomial exato**.
- Cota inferior \(A_8\ge\sqrt2/2\): **provada pela família corrigida**.
- Valor \(A_8=\sqrt2/2\): **provado**.
- Atingibilidade: **não atingido**, pela prova anterior.
