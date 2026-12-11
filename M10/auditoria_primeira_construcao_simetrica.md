# M10 — auditoria da primeira construção simétrica

## Objetivo

Investigar a possibilidade de atingir a cota universal
\[
A_{10}\leq\sin(\pi/5)=\sin36^\circ.
\]
A primeira tentativa fixa dez direções igualmente espaçadas em RP1:
\[
\theta_i=(i-1)\pi/10,\quad i=1,\ldots,10,
\]
e offsets alternados \(c_i=(-1)^{i-1}\).

## Parametrização

As retas são
\[
L_i:\ -\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]
Na reta \(L_i\), a parametrização orientada é
\[
X_i(s)=c_i(-\sin\theta_i,\cos\theta_i)
+s(\cos\theta_i,\sin\theta_i).
\]
O parâmetro da interseção \(L_i\cap L_j\) é
\[
s_{ij}=\frac{c_j-c_i\cos(\theta_j-\theta_i)}
{\sin(\theta_j-\theta_i)}.
\]

## Resultado do teste

Para as oito retas internas \(L_2,\ldots,L_9\), todos os cruzamentos com retas não adjacentes ficam estritamente entre as duas interseções consecutivas que definiriam o segmento. Assim, a obstrução não está nos segmentos internos.

Na última reta, entretanto,
\[
s_{10,9}=\frac{1+\cos(18^\circ)}{\sin(18^\circ)}
=\cot(9^\circ)\approx6.3137515.
\]
Mas, por exemplo,
\[
s_{10,8}=\frac{-1-\cos(36^\circ)}{\sin(36^\circ)}
\approx-3.0776835,
\]
que fica antes do vértice de entrada na orientação do segmento \(S_{10}\). Portanto não é possível escolher o extremo final avançando na direção \(d_{10}\) de modo que esse cruzamento fique no interior do segmento.

A tentativa de estender \(S_{10}\) para a frente falha. Essa conclusão é específica dos offsets alternados \(c_i=(-1)^{i-1}\), não uma obstrução para todas as escolhas de offsets ou de direções.

## Conclusão lógica

Este teste não determina \(A_{10}\), não prova que a cota seja inalcançável e não exclui outras configurações com as mesmas direções ímpares. O problema restante é encontrar offsets que satisfaçam simultaneamente as condições de interioridade para todos os segmentos, em particular as duas condições de orientação dos segmentos extremos.

## Próxima etapa

Formular as condições de interioridade como desigualdades lineares nos offsets, para uma escolha fixa de direções. Resolver o problema de viabilidade para as direções igualmente espaçadas e, caso seja inviável, extrair um certificado de Farkas. Se viável, verificar os determinantes triplos e a distinção dos pontos de cruzamento.
