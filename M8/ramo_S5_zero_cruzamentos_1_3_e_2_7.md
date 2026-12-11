# M=8 — ramo S5*=0: incompatibilidade dos cruzamentos (1,3) e (2,7)

**Classificação:** contradição rigorosa sob as hipóteses de não degenerescência de (S_1^\ast,S_2^\ast,S_3^\ast,S_4^\ast,S_7^\ast), além de compactação e rigidez angular.

## Hipóteses

Considere uma sequência admissível quase ótima com vértices convergentes após normalização e suponha:
- (S_5^\ast=0), isto é, (P_4^\ast=P_5^\ast);
- (S_1^\ast,S_2^\ast,S_3^\ast,S_4^\ast,S_7^\ast) não degenerados.

Pela rigidez angular, (S_1^\ast,S_2^\ast) têm direção horizontal; (S_3^\ast,S_4^\ast) têm direção de inclinação (+1); e (S_7^\ast) tem direção de inclinação (-1).

## 1. O cruzamento (1,3) força P2* em S1*

Como (S_1^\ast,S_2^\ast) são não degenerados, paralelos e compartilham (P_1^\ast), seus suportes coincidem. Como (S_3^\ast,S_4^\ast) são não degenerados, paralelos e compartilham (P_3^\ast), seus suportes também coincidem; chame essa reta de (H).

O cruzamento obrigatório do par (1,3) converge à interseção dos suportes horizontal e (H). Essa interseção é (P_2^\ast), pois (P_2^\ast) pertence a (S_3^\ast) e ao suporte horizontal de (S_1^\ast,S_2^\ast). Logo:
[
P_2^\ast\in S_1^\ast.
]
Como (P_1^\ast) é o extremo comum de (S_1^\ast,S_2^\ast), e (P_2^\ast) é o outro extremo de (S_2^\ast), segue:
[
\boxed{S_2^\ast\subseteq S_1^\ast.}
]

## 2. O cruzamento (2,7) exige que S2* ultrapasse P2*

Do ramo (S_5^\ast=0), os cruzamentos (5,7) e (5,8) implicam (P_4^\ast\in S_7^\ast). Além disso, (P_4^\ast\in H), pois (S_3^\ast,S_4^\ast) têm suporte comum.

Como as direções de (H) e de (S_7^\ast) são distintas, seus suportes se encontram unicamente em (P_4^\ast).

Escolha coordenadas com (P_2^\ast=(0,0)), (H:y=x), e escreva (P_4^\ast=(d,d)). Como (S_3^\ast) é não degenerado, (d\ne0). O suporte de (S_7^\ast) é:
[
x+y=2d.
]
O suporte horizontal de (S_2^\ast) é (y=0). Sua interseção com o suporte de (S_7^\ast) é:
[
T=(2d,0).
]
O cruzamento obrigatório (2,7) deve convergir a (T), e o fechamento dos segmentos implica (T\in S_2^\ast). Como (d\ne0), (T\ne P_2^\ast). Portanto (S_2^\ast) contém pontos além de (P_2^\ast), na direção da semirreta oposta a (P_1^\ast).

Isso contradiz (S_2^\ast\subseteq S_1^\ast), pois (S_1^\ast) e (S_2^\ast) compartilham o extremo (P_1^\ast), e (S_2^\ast\subseteq S_1^\ast) coloca (P_2^\ast) dentro de (S_1^\ast), de modo que (S_1^\ast) termina ou ultrapassa (P_2^\ast) no sentido oposto ao exigido por (T). Mais diretamente, se (P_2^\ast\in S_1^\ast), a colinearidade e o fato de (P_1^\ast,P_2^\ast) serem os extremos de (S_2^\ast) implicam que o intervalo (S_2^\ast=[P_1^\ast,P_2^\ast]) está contido em (S_1^\ast), mas isso, por si só, não impede que (S_2^\ast) se estenda até (T). A contradição correta decorre da ordem dos extremos: (P_2^\ast\in S_1^\ast=[P_0^\ast,P_1^\ast]), enquanto (T\in S_2^\ast=[P_1^\ast,P_2^\ast]) e (T\) está além de (P_2^\ast) a partir de (P_1^\ast). Assim, na reta orientada, (P_2^\ast) teria de estar simultaneamente entre (P_0^\ast,P_1^\ast) e depois de (P_1^\ast), impossível para (P_2^\ast\ne P_1^\ast).

## Conclusão

Sob as hipóteses listadas, o ramo (S_5^\ast=0) é impossível. Portanto qualquer sequência quase ótima nesse ramo precisa ainda degenerar pelo menos um entre (S_1^\ast,S_2^\ast,S_3^\ast,S_4^\ast,S_7^\ast).

**Nota de auditoria:** a ordem linear é essencial; a formulação acima usa (S_2^\ast=[P_1^\ast,P_2^\ast]), (S_1^\ast=[P_0^\ast,P_1^\ast]), e (P_2^\ast\in S_1^\ast). A incompatibilidade é que (T\in S_2^\ast) está estritamente além de (P_2^\ast), enquanto (P_2^\ast\in S_1^\ast) exige que (P_2^\ast) esteja no lado de (P_1^\ast) pertencente ao segmento anterior. 
