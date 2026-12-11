# M8 — auditoria da tentativa de estender a testemunha de S2 às 21 incidências

## Família testada

A testemunha local anterior para os cruzamentos S2 x S4,...,S8 foi ajustada para que P2 saia da reta-limite de S1:
\[
\begin{aligned}
P_0&=(-1,0),&P_1&=(0,0),&P_2&=(\varepsilon,-\varepsilon/10),\\
P_3&=(1,1),&P_4&=(3\varepsilon/10,-2\varepsilon/10),&
P_5&=(0,1),\\
P_6&=(6\varepsilon/10,-2\varepsilon/10),&
P_7&=(-1+\varepsilon/4,1),&
P_8&=(1+\varepsilon/4,-1).
\end{aligned}
\]

## Critério usado

Para i<j-1, defina:
\[
A_{ij}=\operatorname{or}(P_{i-1},P_i,P_{j-1})
\operatorname{or}(P_{i-1},P_i,P_j),
\]
\[
B_{ij}=\operatorname{or}(P_{j-1},P_j,P_{i-1})
\operatorname{or}(P_{j-1},P_j,P_i),
\]
onde \(\operatorname{or}(A,B,C)=\det(B-A,C-A)\).
O cruzamento próprio exige simultaneamente \(A_{ij}<0\) e \(B_{ij}<0\).

## Resultado exato

Para os pares envolvendo S1:
\[
\begin{array}{c|c|c}
(i,j)&A_{ij}&B_{ij}\\\hline
(1,3)&-\varepsilon/10&11\varepsilon(6\varepsilon+5)/50\\
(1,4)&-\varepsilon/5&\varepsilon(7\varepsilon+10)/20\\
(1,5)&-\varepsilon/5&3\varepsilon(\varepsilon+2)/20\\
(1,6)&-\varepsilon/5&3\varepsilon(4\varepsilon+5)/25\\
(1,7)&-\varepsilon/5&\varepsilon(\varepsilon+2)(\varepsilon+8)(\varepsilon+10)/400\\
(1,8)&-1&\varepsilon(\varepsilon+4)/4
\end{array}
\]
Assim, embora o primeiro teste de separação seja negativo nos seis pares, o segundo é positivo em todos eles. **S1 não cruza propriamente nenhum dos segmentos S3,...,S8 nesta família.**

Para S2:
\[
\begin{array}{c|c|c}
(i,j)&A_{ij}&B_{ij}\\\hline
(2,4)&-187\varepsilon^3/1000&-\varepsilon^2(17\varepsilon+60)/200\\
(2,5)&-17\varepsilon^3/100&-3\varepsilon^2(17\varepsilon+70)/1000\\
(2,6)&-7\varepsilon^3/50&-3\varepsilon^2(7\varepsilon+20)/250\\
(2,7)&-7\varepsilon^3(\varepsilon+36)/2000&-\varepsilon^2(\varepsilon+8)(23\varepsilon+100)/4000\\
(2,8)&\varepsilon^2(\varepsilon^2-1296)/1600&-13\varepsilon^2/20
\end{array}
\]
Para \(0<\varepsilon<1/2\), ambos produtos são negativos nos cinco pares. Portanto, os cinco cruzamentos de S2 anteriormente certificados permanecem próprios nesta variante.

Falhas adicionais:
- (3,5) e (3,6): ambos os produtos são positivos para epsilon>0.
- (3,7), (3,8): os dois produtos são negativos para epsilon suficientemente pequeno (por exemplo 0<epsilon<1/2).
- (4,6): ambos negativos.
- (4,7), (4,8), (5,7), (5,8): ambos positivos para 0<epsilon<1/2.
- (6,8): o primeiro produto é negativo para epsilon suficientemente pequeno; o segundo é positivo para 0<epsilon<1/2.

## Conclusão e correção de escopo

A família é uma testemunha local para as cinco incidências de S2, não uma extensão para a trajetória completa. A alteração de P2 preserva esses cinco cruzamentos, mas não resolve as incidências de S1: só o primeiro teste de separação fica negativo; o teste recíproco é positivo.

Também falham várias incidências entre os segmentos restantes. Não há, portanto, construção admissível de oito segmentos nesta família.

Este resultado não demonstra impossibilidade do ramo S2. Ele apenas identifica precisamente por que esta tentativa particular não funciona.
