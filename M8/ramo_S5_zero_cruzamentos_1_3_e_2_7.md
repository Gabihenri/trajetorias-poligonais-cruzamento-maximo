# M=8 — ramo S5*=0: condições de ordem dos cruzamentos (1,3) e (2,7)

**Classificação:** condições necessárias rigorosas; não há contradição neste subcaso.

## Hipóteses

Considere uma sequência admissível quase ótima com vértices convergentes após normalização e suponha:
- (S_5^\ast=0), isto é, (P_4^\ast=P_5^\ast);
- (S_1^\ast,S_2^\ast,S_3^\ast,S_4^\ast,S_7^\ast) não degenerados;\n- para a dedução da desigualdade estrita abaixo, adicionalmente (P_4^\ast\\ne P_2^\ast).
- rigidez angular-limite: (S_1^\ast,S_2^\ast) horizontais, (S_3^\ast,S_4^\ast) de inclinação (+1), e (S_7^\ast) de inclinação (-1).

Do ramo (S_5^\ast=0), os cruzamentos (5,7) e (5,8) implicam (P_4^\ast\in S_7^\ast\cap S_8^\ast).

## 1. Cruzamento (1,3)

Como (S_1^\ast,S_2^\ast) são não degenerados, paralelos e compartilham (P_1^\ast), seus suportes coincidem. Como (S_3^\ast,S_4^\ast) são não degenerados, paralelos e compartilham (P_3^\ast), seus suportes coincidem; chame essa reta de (H).

O cruzamento obrigatório (1,3) converge à interseção do suporte horizontal com (H), que é (P_2^\ast). Pelo fechamento dos segmentos:
[
P_2^\ast\in S_1^\ast.
]
Como (P_2^\ast\ne P_1^\ast) (pois (S_2^\ast) é não degenerado), (P_2^\ast) está em (S_1^\ast=[P_0^\ast,P_1^\ast]), possivelmente em seu interior ou em (P_0^\ast). Em qualquer caso, (S_1^\ast) e (S_2^\ast=[P_1^\ast,P_2^\ast]) têm sobreposição de comprimento positivo:
[
S_2^\ast\subseteq S_1^\ast.
]
Essa sobreposição ocorre somente no limite e não é, por si só, uma contradição.

## 2. Cruzamento (2,7): condição métrica de ordem

Escolha coordenadas com (P_2^\ast=(0,0)), (H:y=x), e escreva (P_4^\ast=(d,d)). Como (S_3^\ast) é não degenerado e (P_4^\ast\ne P_2^\ast), temos (d\ne0). O suporte de (S_7^\ast) é:
[
x+y=2d.
]
O suporte horizontal de (S_2^\ast) é (y=0). A interseção é:
[
T=(2d,0).
]
O cruzamento obrigatório (2,7) converge a (T). Logo:
[
T\in S_2^\ast=[P_1^\ast,P_2^\ast].
]

Escreva (P_1^\ast=(p,0)), com (p\ne0). A pertença de (T=(2d,0)) ao segmento fechado ([(p,0),(0,0)]) equivale a:
[
\boxed{pd>0,\qquad |p|\ge 2|d|.}
]
Portanto, o cruzamento (2,7) impõe que (P_1^\ast) e (P_4^\ast) tenham coordenadas de sinal igual na normalização escolhida, e que a distância horizontal (P_1^\ast P_2^\ast) seja pelo menos o dobro de (P_2^\ast P_4^\ast) na coordenada (x).

## 3. Conclusão correta

As duas incidências não são incompatíveis. Elas produzem:
- (P_2^\ast\in S_1^\ast), logo (S_2^\ast\subseteq S_1^\ast);
- (T=(2d,0)\in S_2^\ast), equivalente a (pd>0) e (|p|\ge2|d|).

Essas condições podem ser simultaneamente satisfeitas. Assim, o argumento anterior que alegava que (T) estaria necessariamente além de (P_2^\ast), no lado oposto a (P_1^\ast), era incorreto: o sinal de (d) em relação a (p) não havia sido estabelecido.

**Status:** o ramo (S_5^\ast=0) não está excluído por esses cruzamentos. A condição de ordem acima deve ser combinada com outros pares obrigatórios para tentar obter uma obstrução.
