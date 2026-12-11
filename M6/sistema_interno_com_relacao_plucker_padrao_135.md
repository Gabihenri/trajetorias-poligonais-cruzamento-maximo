# Sistema interno com identidade de Plücker — padrão {1,3,5}, M6

**Data:** 11/12/2026  
**Classificação:** tradução algébrica exata dos cruzamentos internos e identidade necessária; não demonstra inviabilidade.

## 1. Notação

Mantemos P5=(0,0), S6 horizontal e
[
r_{ij}=[P_i,P_j],quad [U,V]=u_xv_y-u_yv_x.
]
Defina
[
q_1=r_{01},quad q_2=r_{12},quad q_3=r_{23},quad
h_j=r_{j4}=[P_j,P_4].
]
Para os determinantes que ainda não estão determinados por q_i,h_j, use
[
u=r_{02},quad v=r_{03},quad w=r_{13}.
]
Como P5=0, r_{i5}=0.

## 2. Cruzamento S1 com S3

Pelo critério estrito de cruzamento próprio, S1=P0P1 e S3=P2P3 cruzam se e somente se
[
oxed{(q_1+q_2-u)(q_1+w-v)<0,}
]
[
oxed{(q_3-v+u)(q_3-w+q_2)<0.}
]
Essas expressões são, respectivamente, os produtos
D(P0,P1,P2)D(P0,P1,P3) e D(P2,P3,P0)D(P2,P3,P1).

## 3. Cruzamento S1 com S4

Para S1=P0P1 e S4=P3P4, as duas desigualdades são
[
oxed{(q_1+w-v)(q_1+h_1-h_0)<0,}
]
[
oxed{(h_3-h_0+v)(h_3-h_1+w)<0.}
]

## 4. Cruzamento S2 com S4

Para S2=P1P2 e S4=P3P4:
[
oxed{(q_2+q_3-w)(q_2+h_2-h_1)<0,}
]
[
oxed{(h_3-h_1+w)(h_3-h_2+q_3)<0.}
]

Todas as desigualdades são estritas. A igualdade em qualquer fator exclui cruzamento próprio.

## 5. Identidade de Plücker

Como os P_i são vetores de R², os menores 2×2 satisfazem
[
oxed{q_1q_3-u w+v q_2=0.}
]
A identidade vale para qualquer quatro pontos/vetores P0,P1,P2,P3, sem hipótese de admissibilidade.

Portanto, u,v,w não podem ser escolhidos independentemente para satisfazer as seis desigualdades dos três cruzamentos. Qualquer análise de sinais deve impor simultaneamente essa equação.

## 6. Integração com os limites já obtidos

Do cruzamento Si∩S5, para i=1,2,3, temos
[
q_i(q_i+h_{i-1}-h_i)<0,
]
e, como h_{i-1}h_i<0,
[
operatorname{sgn}(q_i)=-operatorname{sgn}(h_{i-1}),qquad
0<|q_i|<|h_{i-1}|+|h_i|.
]
Além disso, os cruzamentos com S6 impõem y0>0,y1<0,y2>0,y3<0,y4>0.

O sistema integrado para o núcleo P0,...,P4 contém, portanto:
- as seis desigualdades acima para S1∩S3, S1∩S4 e S2∩S4;
- a identidade de Plücker;
- as três condições Si∩S5;
- os sinais alternados dos y_j e dos h_j;
- as condições de cruzamento com S6 e de distinção/ausência de concorrência tripla.

## 7. Estado lógico

A identidade de Plücker reduz os graus de liberdade algébricos, mas ainda não foi extraída dela uma contradição com as desigualdades estritas. Em particular, não se deve substituir essa análise por uma ordenação presumida dos interceptos em S5 ou S6.

**Conclusão:** sistema determinantal integrado e identidade de Plücker registrados exatamente. Nenhuma incompatibilidade assintótica foi demonstrada. A6 permanece em aberto.
