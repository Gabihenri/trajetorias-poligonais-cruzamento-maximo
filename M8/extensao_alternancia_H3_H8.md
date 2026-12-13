# M8 — extensão da alternância ao segmento S4

## Correção e extensão

A condição de interior dos pontos Xj,Yj deve ser aplicada também a S4, pois S4 cruza propriamente S1 e S2 (os pares (1,4) e (2,4) são não consecutivos).

No sistema de coordenadas:
Xj=(-sj,0), Yj=(-qj cosδ,qj sinδ),
e H=y/sinδ, os parâmetros dos extremos P_{j-1},P_j são H_{j-1}/qj e Hj/qj.

Como Xj,Yj são interiores ao segmento Sj, os parâmetros dos extremos ficam estritamente em lados opostos do intervalo [0,1]. Portanto:
min(H_{j-1},Hj)<0,
max(H_{j-1},Hj)>qj.

Para j=4, isso fornece:
min(H3,H4)<0, max(H3,H4)>q4.
Logo H3 e H4 têm sinais opostos.

Aplicando para j=5,6,7,8:
H4,H5 têm sinais opostos;
H5,H6 têm sinais opostos;
H6,H7 têm sinais opostos;
H7,H8 têm sinais opostos.

Conclui-se:
sgn(H3)=-sgn(H4)=sgn(H5)=-sgn(H6)=sgn(H7)=-sgn(H8).

## Condições completas de magnitude

Para cada j=4,...,8, não basta a alternância de sinais. Também é necessário que o extremo positivo ultrapasse qj:
se H_{j-1}<0<Hj, então Hj>qj;
se Hj<0<H_{j-1}, então H_{j-1}>qj.

## Alcance

A alternância agora abrange os seis vértices P3,...,P8. Trata-se de condição necessária para a posição interior dos cruzamentos de cada Sj com S1 e S2.

Ainda não há contradição: as magnitudes H_i e q_j precisam ser combinadas com as fórmulas de incidência entre suportes e com os cruzamentos não consecutivos entre S4,...,S8.

## Próxima etapa

Usar a alternância H3,...,H8 junto das incidências P3∈S3∩S4 e P7∈S7∩S8. A incidência em P3 introduz a direção de S3, e pode restringir a magnitude/sinal de H3 em relação a H4; a incidência em P7 restringe H7,H8.
