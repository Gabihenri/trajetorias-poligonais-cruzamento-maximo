# Redução dos sinais dos cruzamentos com S5 — padrão {1,3,5}, M6

**Data:** 11/12/2026  
**Classificação:** identidade algébrica exata e consequência necessária de sinais; não é uma obstrução assintótica nem determina A6.

## 1. Configuração

Mantemos P5=(0,0), S6 sobre o eixo horizontal e Pj=(xj,yj), para j=0,...,4. Os cruzamentos próprios de S1,...,S4 com S6 impõem

`y0>0, y1<0, y2>0, y3<0, y4>0.`

Para vetores U=(u_x,u_y), V=(v_x,v_y), escreva [U,V]=u_xv_y-u_yv_x. Para três pontos, use D(A,B,C)=[B-A,C-A].

## 2. Critério compacto para Si cruzar S5

Fixe i em {1,2,3}, A=P_{i-1}, B=P_i e C=P4. O segmento S5 é P4P5, com P5=0. Pelo critério de cruzamento próprio, Si e S5 cruzam se, e somente se,

[
D(A,B,C)D(A,B,0)<0,qquad
D(C,0,A)D(C,0,B)<0.
]

As identidades exatas são

[
D(A,B,0)=[A,B],quad
D(C,0,A)=[A,C],quad D(C,0,B)=[B,C].
]

Logo a condição equivale a

[
oxed{D(P_{i-1},P_i,P_4)[P_{i-1},P_i]<0}
	ag{I_i}
]
e
[
oxed{[P_{i-1},P_4][P_i,P_4]<0.}
	ag{II_i}
]

A equivalência não usa aproximações nem hipóteses de escala.

## 3. Consequência nova: alternância de lados em relação à reta S5

Defina h_j=[P_j,P4], para j=0,...,4. Como h4=[P4,P4]=0, as três condições (II_i) dizem

[
h_0h_1<0,quad h_1h_2<0,quad h_2h_3<0.
]

Portanto h0,h1,h2,h3 são todos não nulos e seus sinais alternam:

[
operatorname{sgn}(h_0),operatorname{sgn}(h_1),
operatorname{sgn}(h_2),operatorname{sgn}(h_3)
=(sigma,-sigma,sigma,-sigma)
]
para algum sigma em {+1,-1}.

Em termos geométricos, P0,P1,P2,P3 alternam estritamente os semiplanos determinados pela reta-suporte P4P5. Isso é uma segunda alternância, independente da alternância y0>0,y1<0,y2>0,y3<0,y4>0 imposta por S6.

## 4. O que ainda falta

As condições (I_i) continuam necessárias e estritas. Elas controlam a posição de P4 em relação à reta-suporte de cada Si e não decorrem da alternância h_j. Também permanecem as condições dos cruzamentos (1,3), (1,4), (2,4), (2,5), (3,5), a distinção de todos os pontos de cruzamento e a ausência de concorrência tripla.

A dupla alternância, isoladamente, é compatível com muitas configurações de pontos e não prova impossibilidade. O próximo passo é combinar os sinais h_j com os determinantes (I_i) e com os cruzamentos internos, introduzindo as escalas relativas dos vértices que convergem a P5.

## 5. Conclusão

O sistema para o padrão {1,3,5} ganha uma descrição de sinais mais econômica: os três cruzamentos de S1,S2,S3 com S5 forçam a alternância de lados de P0,...,P3 em relação à reta P4P5. Esta é uma consequência exata para cada trajetória finita admissível. Não foi obtida contradição no limite e A6 permanece em aberto.
