# M24 — resultado exato demonstrado

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Resultado

\[
\boxed{A_{24}=\sin(\pi/12)}
\]
O supremo não é atingido.

## Família perturbativa

Para \(k=0,\ldots,11\):
\[
\theta_{2k+1}(\varepsilon)=k\pi/12,\qquad
\theta_{2k+2}(\varepsilon)=k\pi/12+\varepsilon.
\]
Os offsets racionais fixos estão listados em M24/teorema_A24_sin_pi_12.md. Os suportes consecutivos são intersectados para formar os vértices internos; os extremos usam \(t=-30\) nos dois suportes terminais.

A configuração-limite \(\varepsilon=0\) tem:
- 2024/2024 determinantes de triplas não nulos; margem mínima 0.000320522746712134;
- 462/462 desigualdades finitas de ordem interior estritas; margem mínima 22.5582211653308;
- 44/44 desigualdades de extremos estritas; margem mínima 6.89756371557053;
- 12/12 diferenças de offsets dos pares quase paralelos negativas.

Por continuidade, existe \(\varepsilon_0>0\) tal que a família é admissível para \(0<\varepsilon<\varepsilon_0\). A menor distância angular projetiva entre segmentos não consecutivos é \(\pi/12-\varepsilon\), realizada pelo par de extremos \(S_{24},S_1\). Portanto o limite funcional é \(\sin(\pi/12)\).

A cota superior vem dos 12 segmentos ímpares. A prova combinatória de não atingibilidade segue a mesma estrutura de M22: fase diferente produz 24 pares de direções cruzadas próximas, mas só existem 23 pares consecutivos; fase coincidente força emparelhamento adjacente e contradição com o cruzamento próprio de \(S_4\) com \(S_1,S_2\).

## Verificador e execução

- Verificador: M24/verificadores/verificar_M24_limite_parametrico.py
- CI Python 3.13: https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064745180
- Teorema completo: M24/teorema_A24_sin_pi_12.md

Nenhuma alteração em main; arquivos na branch integracao/quarto-publicacoes.
