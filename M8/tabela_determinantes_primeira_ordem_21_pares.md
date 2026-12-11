# M=8 — tabela completa de determinantes na primeira escala

**Classificação:** expansão simbólica dos coeficientes de primeira ordem dos quatro determinantes de cruzamento para os 21 pares, sob as restrições direcionais do esqueleto-limite representativo. A tabela é um sistema de condições necessárias, não uma prova de viabilidade ou inviabilidade.

## 1. Parametrização de primeira ordem

Escrevemos (P_i(epsilon)=P_i^*+epsilon u_i+O(epsilon^2)), com o esqueleto
\[
(P_0^*,\ldots,P_8^*)=
((-1,0),(1,0),(0,0),(2,2),(0,0),(0,0),(0,0),(1,-1),(-1,1)).
\]
As restrições direcionais impõem:
- (y_0=y_1=y_2=h), para (S_1,S_2) horizontais;
- (y_3-x_3=y_2-x_2=y_4-x_4=q), para (S_3,S_4) de inclinação (+1);
- (x_4=x_5=x_6=a), para (S_5,S_6) verticais;
- (x_6+y_6=x_7+y_7=x_8+y_8=r), para (S_7,S_8) de inclinação (-1).

Para abreviar, a tabela usa ainda (b=x_2) e (c=y_5). As variáveis (x_3,x_7,x_8) não aparecem nos coeficientes listados: seus efeitos nessa ordem são tangenciais às retas-limite correspondentes.

## 2. Convenção

Para cada par ((i,j)), a linha lista os coeficientes de (epsilon) em
\[
([P_{i-1},P_i,P_{j-1}], [P_{i-1},P_i,P_j],
[P_{j-1},P_j,P_{i-1}], [P_{j-1},P_j,P_i]).
\]
Para cruzamento próprio, o produto dos dois primeiros e o produto dos dois últimos coeficientes devem ser negativos quando ambos os coeficientes dominantes são não nulos. Se um coeficiente listado é zero, a primeira ordem não decide aquela condição: é obrigatório expandir para ordem superior.

## 3. Tabela dos 21 pares

| Par | Quatro coeficientes de primeira ordem |
|---|---|
| (1,3) | (0,\ 4,\ 2,\ -2) |
| (1,4) | (4,\ 2(a-h+q),\ -2,\ 2) |
| (1,5) | (2(a-h+q),\ 2(c-h),\ -a-q+c,\ a+q-c) |
| (1,6) | (2(c-h),\ 2(-a-h+r),\ -a+r-c,\ a-r+c) |
| (1,7) | (2(-a-h+r),\ -2,\ -1,\ 1) |
| (1,8) | (-2,\ 2,\ 2,\ -2) |
| (2,4) | (-2,\ -a+h-q,\ 2,\ 2(-h+q+b)) |
| (2,5) | (-a+h-q,\ h-c,\ a+q-c,\ -( -a+b)(-a-q+c)) |
| (2,6) | (h-c,\ a+h-r,\ a-r+c,\ (-a+b)(a-r+c)) |
| (2,7) | (a+h-r,\ 1,\ 1,\ h-r+b) |
| (2,8) | (1,\ -1,\ -2,\ -2(h-r+b)) |
| (3,5) | (2(-h+q+b),\ 2(-a-h+b+c),\ -(-a+b)(-a-q+c),\ -2(-a-q+c)) |
| (3,6) | (2(-a-h+b+c),\ 2(-2a-h+r+b),\ (-a+b)(a-r+c),\ 2(a-r+c)) |
| (3,7) | (2(-2a-h+r+b),\ -4,\ h-r+b,\ 4) |
| (3,8) | (-4,\ 4,\ -2(h-r+b),\ -8) |
| (4,6) | (2(a+q-c),\ 2(2a+q-r),\ 2(a-r+c),\ 0) |
| (4,7) | (2(2a+q-r),\ 4,\ 4,\ 2a+q-r) |
| (4,8) | (4,\ -4,\ -8,\ -2(2a+q-r)) |
| (5,7) | (0,\ a+q-c,\ 2a+q-r,\ a-r+c) |
| (5,8) | (a+q-c,\ -a-q+c,\ -2(2a+q-r),\ -2(a-r+c)) |
| (6,8) | (a-r+c,\ -a+r-c,\ -2(a-r+c),\ 0) |

## 4. Consequências imediatas e limites

1. Os pares ((1,3)), ((4,6)), ((5,7)) e ((6,8)) contêm coeficientes dominantes nulos. Neles, a primeira ordem é incompleta e não pode ser usada como certificado de cruzamento.
2. Para ((4,7)), a condição de lado exige (2a+q-r<0). O par ((4,8)) exige a mesma desigualdade. Portanto, esses dois pares são compatíveis entre si nessa ordem.
3. Para ((1,8)), os sinais já são estritamente alternados, sem impor restrição adicional aos parâmetros.
4. A tabela não fecha o sistema: várias condições são quadráticas (produtos de expressões lineares), e os casos com coeficiente zero exigem expansões de segunda ordem que dependem dos termos (O(\epsilon^2)) dos vértices.

## 5. Próxima etapa

Resolver o sistema semilinear completo com as condições de sinal dos 21 pares, mantendo as expansões de ordem superior para as linhas degeneradas. Uma busca numérica pode sugerir câmaras de sinais, mas qualquer exclusão deve vir de desigualdades exatas ou certificado algébrico verificável.
