# M12 — família-limite para A12 = 1/2 e status da atingibilidade

## Resultado certificado pela família-limite
A construção abaixo, se considerada junto à cota superior pelos seis segmentos ímpares, sustenta o candidato \(A_{12}=1/2\). A prova de não atingibilidade, porém, não está estabelecida: a obstrução anterior confunde colinearidade consecutiva com sobreposição colinear, que são condições distintas.

## Família
O parâmetro \(\varepsilon\) é medido em radianos. Defina
\[
\theta_{2k+1}=k\pi/6,\qquad
\theta_{2k+2}=k\pi/6+\varepsilon,\quad k=0,\ldots,5.
\]
Use retas \(L_i:-\sin\theta_i x+\cos\theta_i y=c_i\), com offsets fixos
\[
(0,-1249949/125000,5000399/500000,-9999313/1000000,
500001/50000,-9999207/1000000,5000429/500000,
-9999153/1000000,1999849/200000,-2500021/250000,
10000193/1000000,17089/1000000).
\]
Os vértices são as interseções de retas consecutivas.

## Margens internas
Para os dez segmentos internos, as 180 margens orientadas de cruzamento são funções analíticas para epsilon positivo pequeno. O cálculo exato de seus termos dominantes em epsilon tendendo a zero mostra coeficientes estritamente positivos. Logo todas as margens são positivas para epsilon suficientemente pequeno.

## Segmentos extremos
As vinte distâncias orientadas dos vértices extremos às interseções não adjacentes têm termos dominantes \(1249949/(125000\varepsilon)\) (primeira extremidade) e \(155986/(15625\varepsilon)\) (segunda). Ambos os coeficientes são menores que 11. Estenda cada segmento extremo, no sentido oposto à cadeia, por comprimento \(11/\varepsilon\). Todas as interseções ficam estritamente no interior dos segmentos extremos para epsilon suficientemente pequeno.

## Não concorrência tripla
Os 220 determinantes de triplas são funções analíticas e seus termos dominantes são constantes não nulas. Portanto, para epsilon suficientemente pequeno, não há concorrência tripla; os 55 pontos de cruzamento são distintos. As retas consecutivas têm direções distintas para \(0<\varepsilon<\pi/6\), logo os segmentos não degeneram nem se sobrepõem colinearmente.

## Funcional
Para epsilon positivo suficientemente pequeno, a menor separação projetiva entre direções de segmentos não consecutivos é \(\pi/6-\varepsilon\), realizada por S1 e S12. Assim
\[
a(P_\varepsilon)=\sin(\pi/6-\varepsilon)\to1/2.
\]
Com a cota superior, conclui-se \(A_{12}=1/2\), desde que todas as desigualdades da família sejam satisfeitas para um mesmo intervalo \(0<\varepsilon<\varepsilon_0\). A igualdade não é atingida por nenhuma trajetória admissível, conforme a obstrução geométrica independente em `obstrucao_nao_atingibilidade_um_meio.md`.

O verificador associado confirma os sinais dos coeficientes dominantes. A finitude das listas de desigualdades fornece um epsilon_0 comum; o script não otimiza uma estimativa numérica para esse limiar.
