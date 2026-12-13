# M=8 — não atingibilidade do limite angular

**Estado atualizado em 13/12/2026.** Este documento prova que nenhuma trajetória admissível de oito segmentos atinge \(\sqrt2/2\). Com a família admissível aproximante de construcao_limite_A8_raiz2_sobre_2_nao_atingido.md (ou, equivalentemente, com o teorema geral), isso estabelece que \(A_8=\sqrt2/2\) é um supremo não atingido.

## Enunciado

Nenhuma trajetória admissível com oito segmentos satisfaz
\[
a(P)=\frac{\sqrt2}{2}.
\]

## Prova

Suponha, por contradição, que \(a(P)=\sqrt2/2\). O empacotamento angular dos quatro índices ímpares e dos quatro pares, junto às restrições cruzadas, força, módulo \(\pi\) e a menos de rotação/reflexão,
\[
(\theta_1,\ldots,\theta_8)
=(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4).
\]
Em particular, \(S_1\) e \(S_2\) têm a mesma reta-suporte e compartilham o vértice \(P_1\). Como a admissibilidade proíbe sobreposição colinear consecutiva, seus interiores são disjuntos.

O segmento \(S_4\) é não consecutivo tanto a \(S_1\) quanto a \(S_2\), logo deve cruzar propriamente ambos. Entretanto, a reta-suporte de \(S_4\) encontra a reta-suporte comum de \(S_1,S_2\) em um único ponto. Para cruzar propriamente os dois segmentos, esse ponto teria de pertencer simultaneamente aos interiores disjuntos de \(S_1\) e \(S_2\), o que é impossível. Contradição.

Portanto, toda trajetória admissível satisfaz
\[
a(P)<\frac{\sqrt2}{2}.
\]

## Consequência para o supremo

A desigualdade estrita para cada trajetória não implica, sozinha, que o supremo seja estritamente menor. A família admissível aproximante documentada em construcao_limite_A8_raiz2_sobre_2_nao_atingido.md fornece \(a(P_\varepsilon)\to\sqrt2/2\). A cota superior fornece \(A_8\le\sqrt2/2\). Logo
\[
\boxed{A_8=\frac{\sqrt2}{2},\qquad\text{o supremo não é atingido}.}
\]
A conclusão também é o caso \(M=8\) do teorema geral em ../TEOREMA_GERAL_VALOR_EXATO_A_M.md.

A prova acima é um argumento matemático registrado no repositório; ainda não passou por revisão matemática independente formal.
