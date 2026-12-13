# M22 — resultado exato demonstrado

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Resultado

\[
\boxed{A_{22}=\sin\left(\frac{\pi}{11}\right)}
\]
O supremo não é atingido por nenhuma trajetória admissível.

A cota superior e a prova de não atingibilidade continuam válidas. O limite inferior, que antes dependia apenas de uma testemunha isolada, foi fechado por uma família perturbativa admissível.

## Família que atinge o supremo no limite

Para \(k=0,\ldots,10\):
\[
\theta_{2k+1}(\varepsilon)=\frac{k\pi}{11},\qquad
\theta_{2k+2}(\varepsilon)=\frac{k\pi}{11}+\varepsilon.
\]
Os offsets \(c_1,\ldots,c_{21}\) são os racionais listados no teorema M22; \(c_{22}(\varepsilon)=6\varepsilon\). Os suportes são
\[
L_i:\ -\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]
Os vértices internos são as interseções consecutivas \(P_i=L_i\cap L_{i+1}\), e os extremos são os pontos de parâmetro \(t=-11\) nos suportes \(L_1,L_{22}\).

A configuração-limite em \(\varepsilon=0\) foi certificada por aritmética racional intervalar:
- 1540/1540 determinantes de triplas excluem zero; margem inferior mínima \(0.00292169326083632\);
- 380/380 desigualdades de ordem interior finitas são estritas; margem mínima \(10.5236759506091\);
- 40/40 desigualdades de extremos são estritas; margem mínima \(0.260236857527945\);
- nos 11 pares quase paralelos, \(c_{2k+2}(0)-c_{2k+1}(0)<0\), de modo que o parâmetro de seu cruzamento tende a \(+\infty\) quando \(\varepsilon\to0^+\).

As desigualdades finitas persistem por continuidade. A divergência dos vértices dos pares quase paralelos completa a prova de que existe \(\varepsilon_0>0\) tal que a trajetória é admissível para todo \(0<\varepsilon<\varepsilon_0\).

A menor distância angular projetiva entre segmentos não consecutivos é \(\pi/11-\varepsilon\), atingida pelo par não consecutivo de extremos \(S_{22},S_1\). Assim,
\[
a(P_\varepsilon)=\sin\left(\frac{\pi}{11}-\varepsilon\right)
\longrightarrow\sin\left(\frac{\pi}{11}\right).
\]

## Não atingibilidade

A igualdade na cota angular superior forçaria os conjuntos de direções dos segmentos ímpares e pares a coincidirem. O emparelhamento adjacente único força \(S_1,S_2\) a terem a mesma reta-suporte. Isso contradiz a exigência de que \(S_4\) cruze propriamente ambos com pontos de cruzamento distintos. Portanto o supremo não é máximo.

## Documentos e reprodução

- Demonstração completa: M22/teorema_A22_sin_pi_11.md
- Verificador do limite perturbativo: M22/verificadores/verificar_M22_limite_parametrico.py
- Execução aprovada (Python 3.13): https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064347525

A saída do CI confirma as 1540, 380 e 40 desigualdades acima. O valor de \(\varepsilon_0\) não foi explicitado numericamente; sua existência é consequência rigorosa das margens estritas finitas e da continuidade.
