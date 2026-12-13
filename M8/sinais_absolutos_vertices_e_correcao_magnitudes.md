# M8 — sinais absolutos dos vértices e correção das magnitudes

## 1. Fixação do sinal de H3

Use coordenadas P1=(0,0), P2=(-V cosδ,V sinδ), com V>0 e δ>0. A reta suporte de S1 é y=0.

O par (1,3) é não consecutivo, logo S3 cruza S1 propriamente. Como P2 é um extremo de S3 e tem y(P2)=V sinδ>0, o outro extremo P3 precisa estar no semiplano oposto:
y(P3)<0.
Com H3=y(P3)/sinδ:
H3<0.

## 2. Sinais absolutos

A condição de interior dos pontos Xj,Yj em Sj, j=4,...,8, dá sinais opostos para H_{j-1},Hj. Logo:
H3<0, H4>0, H5<0, H6>0, H7<0, H8>0.

## 3. Correção importante das condições de magnitude

Para cada j=4,...,8, a condição exata é:
min(H_{j-1},Hj)<0 e max(H_{j-1},Hj)>qj.

Como os sinais alternam e H3<0, isso resulta em:
H4>q4,
H4>q5,
H6>q6,
H6>q7,
H8>q8.

Equivalentemente:
H4>max(q4,q5),
H6>max(q6,q7),
H8>q8.

Não se exige -H5>q5 nem -H7>q7. A condição max(H_{j-1},Hj)>qj é satisfeita pelo extremo positivo do par, não pelo módulo do extremo negativo. Esta correção substitui qualquer leitura anterior que impusesse tais desigualdades aos valores negativos.

## 4. Consequência

Os vértices P4,P6,P8 estão no semiplano positivo e ultrapassam, em coordenada H, os níveis q associados aos dois segmentos adjacentes (quando ambos existem). P3,P5,P7 estão no semiplano negativo, sem limite inferior de módulo deduzido apenas desta condição.

## 5. Próxima etapa

Substituir H4,H5,H6,H7 pelas fórmulas de incidência
Hj=(sj-s_{j+1})/(rj-r_{j+1})
e usar os limites inferiores corretos para H4,H6,H8. Não usar limites inferiores para |H5| ou |H7| sem uma nova prova.
