# M=8 — recálculo completo dos 84 determinantes de primeira ordem

**Status:** cálculo simbólico exato, condicionado ao esqueleto-limite e às restrições direcionais indicadas abaixo. Não é, por si só, uma prova de existência ou impossibilidade de uma trajetória admissível.

## 1. Convenções

Esqueleto:
\[
(P_0^*,\ldots,P_8^*)=
((-1,0),(1,0),(0,0),(2,2),(0,0),(0,0),(0,0),(1,-1),(-1,1)).
\]
Para cada vértice, \(P_k(\varepsilon)=P_k^*+\varepsilon U_k+O(\varepsilon^2)\). As restrições de direção no limite dão:
\[
U_0=(x_0,h),\ U_1=(x_1,h),\ U_2=(b,h),
\]
\[
U_3=(x_3,x_3+q),\ U_4=(a,a+q),\ U_5=(a,c),
\]
\[
U_6=(a,r-a),\ U_7=(x_7,r-x_7),\ U_8=(x_8,r-x_8).
\]
Fixamos as duas translações por \(x_0=h=0\). Os parâmetros restantes são
\[
(x_1,b,x_3,a,c,r,x_7,x_8,q).
\]
A orientação dos eixos já fixa a rotação do padrão-limite. Não fixamos escala adicional.

Para o par \((i,j)\), com \(j\ge i+2\), definimos
\[
\Delta_{ij}=(
[P_{i-1},P_i,P_{j-1}],
[P_{i-1},P_i,P_j],
[P_{j-1},P_j,P_{i-1}],
[P_{j-1},P_j,P_i]).
\]
A tabela informa \(\Delta_{ij}(0)\) e o coeficiente de \(\varepsilon\), isto é, \(\Delta'_{ij}(0)\). Cada linha contém quatro entradas na ordem acima. São 21 pares, portanto 84 determinantes.

## 2. Tabela integral

| Par | \(\Delta(0)\) | \(\Delta'(0)\) |
|---|---|---|
| 13 | \((0,4,2,-2)\) | \((0,2(q+x_1+x_3),2b+q+x_3,2b-q-2x_1-x_3)\) |
| 14 | \((4,0,-2,2)\) | \((2(q+x_1+x_3),2(a+q),a+2q-x_3,-a+2q+2x_1+x_3)\) |
| 15 | \((0,0,0,0)\) | \((2(a+q),2c,-a+c-q,a-c+q)\) |
| 16 | \((0,0,0,0)\) | \((2c,2(-a+r),-a-c+r,a+c-r)\) |
| 17 | \((0,-2,-1,1)\) | \((2(-a+r),2r-x_1-2x_7,a-r-x_7,-a-r+x_1+x_7)\) |
| 18 | \((-2,2,2,-2)\) | \((2r-x_1-2x_7,2r+x_1-2x_8,2r+x_7-x_8,2r-2x_1-x_7+x_8)\) |
| 24 | \((-2,0,2,0)\) | \((2b-q-2x_1-x_3,-a-q,-a+2q+2x_1+x_3,2(b+q))\) |
| 25 | \((0,0,0,0)\) | \((-a-q,-c,a-c+q,0)\) |
| 26 | \((0,0,0,0)\) | \((-c,a-r,a+c-r,0)\) |
| 27 | \((0,1,1,0)\) | \((a-r,-b-r+x_1+x_7,-a-r+x_1+x_7,b-r)\) |
| 28 | \((1,-1,-2,0)\) | \((-b-r+x_1+x_7,b-r-x_1+x_8,2r-2x_1-x_7+x_8,2(-b+r))\) |
| 35 | \((0,0,0,0)\) | \((2(b+q),-2(a-b-c),0,2(a-c+q))\) |
| 36 | \((0,0,0,0)\) | \((-2(a-b-c),2(-2a+b+r),0,2(a+c-r))\) |
| 37 | \((0,-4,0,4)\) | \((2(-2a+b+r),3b-q+2r-2x_3-4x_7,b-r,-4a+q-r+2x_3+4x_7)\) |
| 38 | \((-4,4,0,-8)\) | \((3b-q+2r-2x_3-4x_7,b+q+2r+2x_3-4x_8,2(-b+r),-2(q-r+2x_3+2x_7-2x_8))\) |
| 46 | \((0,0,0,0)\) | \((2(a-c+q),2(2a+q-r),2(a+c-r),0)\) |
| 47 | \((0,4,4,0)\) | \((2(2a+q-r),2(-a+q-r+x_3+2x_7),-4a+q-r+2x_3+4x_7,2a+q-r)\) |
| 48 | \((4,-4,-8,0)\) | \((2(-a+q-r+x_3+2x_7),2(a+q-r-x_3+2x_8),-2(q-r+2x_3+2x_7-2x_8),-2(2a+q-r))\) |
| 57 | \((0,0,0,0)\) | \((0,a-c+q,2a+q-r,a+c-r)\) |
| 58 | \((0,0,0,0)\) | \((a-c+q,-a+c-q,-2(2a+q-r),2(-a-c+r))\) |
| 68 | \((0,0,0,0)\) | \((a+c-r,-a-c+r,2(-a-c+r),0)\) |

## 3. Observações verificáveis

1. Para pares cujos quatro valores-limite são zero (15, 16, 25, 26, 35, 36, 46, 57, 58, 68), a admissibilidade em primeira ordem exige que os produtos das entradas 1·2 e 3·4 sejam estritamente negativos. Se algum coeficiente de primeira ordem também se anular, a primeira ordem não decide esse sinal: é necessário expandir até ordem superior.
2. Nos demais pares, sinais de entradas com valor-limite não nulo ficam fixados pelo esqueleto; somente entradas cujo valor-limite é zero dependem da perturbação.
3. Os pares 25, 26, 35, 36, 46 e 68 contêm pelo menos uma entrada cujo coeficiente de primeira ordem é identicamente zero sob essas restrições direcionais. Isso não significa impossibilidade: significa que a segunda ordem (ou ordem superior) é indispensável para decidir aquela orientação.
4. A tabela anterior e a obstrução global deduzida dela não devem ser usadas como prova. A presente tabela substitui a tabela de primeira ordem anterior para esta parametrização.

## 4. Limite lógico

O cálculo não cobre automaticamente outros esqueletos-limite, outras orientações/simetrias, nem ramos em que a normalização ou a ordem de aproximação difira. Também não resolve as condições de não concorrência tripla, distinção dos 21 pontos de cruzamento ou não degenerescência em cada \(\varepsilon>0\).

**Conclusão:** temos agora a expansão completa de primeira ordem dos 84 determinantes neste ramo. Ainda não há certificado de inviabilidade global nem construção admissível. A etapa seguinte é resolver as condições de sinal por câmaras e tratar separadamente as entradas que começam na segunda ordem.
