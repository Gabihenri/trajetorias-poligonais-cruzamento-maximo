# Propagação pelos vértices no padrão {1,3,5} — M6

**Data:** 10/12/2026  
**Classificação:** consequência geométrica demonstrada; não é contradição.

## 1. Hipóteses

Considere sequência admissível M6 normalizada por diâmetro, com
\[
a(P^{(n)})\to\sqrt3/2,\qquad |S_1|,|S_3|,|S_5|\to0,
\]
e a configuração-limite anterior: os seis vértices P0,...,P5 convergem a um mesmo ponto C.

## 2. Segmentos pares intermediários também degeneram

Pela definição da trajetória, S2=P1P2 e S4=P3P4. Como P1,P2,P3,P4 convergem a C,
\[
|S_2|=|P_2-P_1|\to0,\qquad |S_4|=|P_4-P_3|\to0.
\]
Portanto,
\[
\boxed{|S_1|,|S_2|,|S_3|,|S_4|,|S_5|\to0.}
\]

## 3. Consequência da normalização

Como o diâmetro do conjunto de vértices é 1 e P0,...,P5 convergem todos a C, necessariamente |P6-C|→1 (após normalização e subsequência). Em particular, |S6|=|P6-P5|→1. Assim, S6 é o único segmento que pode carregar a escala macroscópica.

## 4. Colapso dos parâmetros de cruzamento em S6

S6 cruza propriamente cada um de S1,S2,S3,S4. Denote os cruzamentos por X_i6. Como cada S_i (i≤4) colapsa em C, X_i6→C. Escrevendo
\[
X_{i6}=P_5+t_{i6}(P_6-P_5),\qquad 0<t_{i6}<1,
\]
e usando P5→C e |P6-P5|→1, obtemos
\[
t_{i6}=\frac{|X_{i6}-P_5|}{|P_6-P_5|}\to0.
\]
Logo, os quatro cruzamentos obrigatórios de S6 com S1,S2,S3,S4 ficam concentrados junto de sua extremidade inicial P5, embora permaneçam estritamente interiores em cada trajetória finita.

## 5. O que não se pode concluir

Não há contradição apenas porque quatro parâmetros interiores tendem a zero: a admissibilidade exige 0<t<1 em cada n, não uma margem uniforme. Tampouco a convergência de S1,...,S5 a C contradiz o diâmetro 1, pois P6 pode permanecer distante.

A obstrução restante deve usar as posições relativas dos quatro cruzamentos sobre S6 e as direções quase paralelas dos pares consecutivos, juntamente com os cruzamentos entre os segmentos curtos. Uma análise apenas de comprimentos e limites não resolve o caso.

## 6. Conclusão

No padrão mínimo {1,3,5}, a geometria força os cinco primeiros segmentos a degenerar e concentra os quatro cruzamentos de S6 com S1,...,S4 junto de P5. É um refinamento demonstrado, mas não exclui o padrão nem determina A6.
