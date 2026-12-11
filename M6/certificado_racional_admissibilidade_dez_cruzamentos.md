# Certificado racional de admissibilidade — M6 com dez cruzamentos próprios

**Data:** 11/12/2026  
**Classificação:** construção exata verificada por determinantes racionais.

## 1. Coordenadas

Considere a trajetória (P_0,ldots,P_6):
[
egin{aligned}
P_0&=(27/4,15/2),\
P_1&=(-27/2,-27/2),\
P_2&=(63/10,9),\
P_3&=(-17/600,-1/30),\
P_4&=(0,61),\
P_5&=(0,0),\
P_6&=(-2,0).
end{aligned}
]
Todos os pontos têm coordenadas racionais e os seis segmentos (S_i=P_{i-1}P_i) são não degenerados.

A parametrização radial correspondente é
[
(y_0,ldots,y_4)=(15/2,-27/2,9,-1/30,61),
]
[
(m_0,m_1,m_2,m_3,m_4)=(9/10,1,7/10,17/20,0).
]
Logo
[
0<m_2<m_3<m_0<m_1,qquad m_4=0.
]

## 2. Verificação exata dos dez pares

Para segmentos (AB) e (CD), use
[
D(A,B,C)=det(B-A,C-A).
]
O cruzamento próprio ocorre exatamente quando os dois produtos
[
D(A,B,C)D(A,B,D),quad D(C,D,A)D(C,D,B)
]
são estritamente negativos.

A tabela apresenta os quatro determinantes na ordem
[
(D(A,B,C),D(A,B,D),D(C,D,A),D(C,D,B)).
]
Em cada linha, os sinais são (+,-,+,-) ou (-,+,-,+), portanto os dois produtos são negativos.

| Par | Quatro determinantes exatos |
|---|---|
| S1,S3 | ((-1593/40, 2041/200, 5423/400, -14589/400)) |
| S1,S4 | ((2041/200, -9801/8, -496189/1200, 986207/1200)) |
| S1,S5 | ((-9801/8, 81/8, 1647/4, -1647/2)) |
| S1,S6 | ((81/8, -255/8, -15, 27)) |
| S2,S4 | ((-14589/400, 23427/20, 986207/1200, -23159/60)) |
| S2,S5 | ((23427/20, -729/20, -1647/2, 3843/10)) |
| S2,S6 | ((-729/20, 171/20, 27, -18)) |
| S3,S5 | ((-23159/60, 9/200, 3843/10, -1037/600)) |
| S3,S6 | ((9/200, -10813/600, -18, 1/15)) |
| S4,S6 | ((-1037/600, 72203/600, 1/15, -122)) |

Esses são precisamente os dez pares não consecutivos de seis segmentos:
[
(1,3),(1,4),(1,5),(1,6),(2,4),(2,5),(2,6),(3,5),(3,6),(4,6).
]
Assim, todos os dez cruzam propriamente.

## 3. Pontos de cruzamento e ausência de concorrência tripla

Os dez pontos de cruzamento, na mesma ordem da tabela, são:
[
egin{aligned}
&(101061/80048, 36207/20012),\
&(-55539/1976528, 232667/494132),\
&(0, 1/2),\
&(-27/56, 0),\
&(-44251/1610430, 291437/161043),\
&(0, 81/44),\
&(-81/50, 0),\
&(0, 27/3797),\
&(-27/5420, 0),\
&(-1037/36620, 0).
end{aligned}
]
Os dez pontos são dois a dois distintos. Portanto não há concorrência de três ou mais segmentos em um mesmo ponto de cruzamento.

## 4. Valor do funcional nesta construção

Para esta trajetória, o menor seno absoluto entre pares não consecutivos ocorre em ((S_1,S_3)):
[
oxed{
a(P)=sqrt{rac{1601920576}{66259730417}}
approx0.1554875633.
}
]
Isto fornece uma construção racional certificada e um limite inferior explícito para (A_6). Não é uma construção próxima do melhor valor conhecido numericamente e não resolve o supremo.

## 5. Conclusão

Está demonstrada, por aritmética racional exata, a existência de uma trajetória admissível com seis segmentos e o máximo combinatório de dez cruzamentos próprios, todos distintos. A construção serve também como teste de regressão para os critérios determinantes e para a parametrização corrigida.

Não altera o limite superior (A_6lesqrt3/2), nem decide se esse limite é o supremo. O candidato numérico anterior próximo de (sqrt3/2) continua sendo uma questão separada e ainda precisa de coordenadas exatas e certificado completo.


## 6. Parâmetros afins exatos das interseções

Para tornar explícito que cada interseção está no interior dos segmentos, escrevemos
[
P_{i-1}+t(P_i-P_{i-1})=P_{j-1}+s(P_j-P_{j-1}).
]
Os parâmetros exatos obtidos por resolução racional são:

| Par | (t) no primeiro segmento | (s) no segundo segmento |
|---|---:|---:|
| (1,3) | (5423/20012) | (7965/10006) |
| (1,4) | (496189/1482396) | (2041/247066) |
| (1,5) | (1/3) | (121/122) |
| (1,6) | (5/14) | (27/112) |
| (2,4) | (986207/1449387) | (1621/53681) |
| (2,5) | (15/22) | (2603/2684) |
| (2,6) | (3/5) | (81/100) |
| (3,5) | (3780/3797) | (231590/231617) |
| (3,6) | (270/271) | (27/10840) |
| (4,6) | (1/1831) | (1037/73240) |

Todos os vinte parâmetros são estritamente entre zero e um. Portanto, cada cruzamento está no interior dos dois segmentos, não apenas nas retas-suporte. Os pontos listados na seção 3 são dois a dois distintos, completando o certificado de admissibilidade.
