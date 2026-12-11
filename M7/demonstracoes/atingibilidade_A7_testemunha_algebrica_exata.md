# M7 — atingibilidade de A7 = sqrt(2)/2 por testemunha algébrica

## Teorema

Existe uma trajetória admissível com sete segmentos e a(P)=sqrt(2)/2. Com a cota superior já demonstrada pelos quatro segmentos ímpares, conclui-se que A7=sqrt(2)/2 e o máximo é atingido.

## Construção

Considere os ângulos, em graus, (0, 11.25, 45, 67.5, 90, 112.5, 135). As retas suporte são Li: -sin(theta_i)x+cos(theta_i)y=c_i, onde c=(0,79/5,9999/100,1903/25,10003/100,7595/100,4999/50). Defina Pi=Li interseção L(i+1), para i=1,...,6, P0=P1-(1000,0) e P7=P6+1000(-sqrt(2)/2,sqrt(2)/2). Logo, cada segmento Si está contido em Li. Os extremos livres têm comprimento 1000 e as direções 0 e 135 graus.

## Certificação dos cruzamentos

Para cada par 1<=i<j<=7 com j-i>=2, seja Xij=Li interseção Lj. Parametrize Xij=P(i-1)+uij(Pi-P(i-1))=P(j-1)+uji(Pj-P(j-1)). Há exatamente 15 pares. A avaliação simbólica exata no corpo de números algébricos gerado pelos senos e cossenos dos ângulos acima verifica, para todos os 30 parâmetros, 1/1000 < uij < 999/1000. Portanto, todos os cruzamentos exigidos ocorrem estritamente no interior dos dois segmentos correspondentes.

## Ausência de concorrência tripla

Escreva Li como ai x+bi y+di=0, com (ai,bi,di)=(-sin(theta_i),cos(theta_i),-c_i). Para cada uma das 35 triplas i<j<k, o determinante das três linhas é não nulo por avaliação algébrica exata. A tabela de sinais contém 15 positivos e 20 negativos. Assim, não há três retas concorrentes. Consequentemente, os 15 pontos de cruzamento são distintos.

## Não degenerescência

Os segmentos extremos têm comprimento 1000. Se algum segmento interno fosse degenerado, três retas consecutivas seriam concorrentes no vértice comum, contradizendo a não nulidade do determinante da respectiva tripla. As direções consecutivas também são distintas, logo não há sobreposição colinear de segmentos consecutivos. Segmentos não consecutivos têm direções distintas e, pela certificação dos parâmetros, cruzam propriamente.

## Valor do funcional

As direções ímpares são 0, pi/4, pi/2 e 3pi/4. As direções pares escolhidas são pi/16, 3pi/8 e 5pi/8. A distância angular projetiva mínima entre quaisquer duas direções de segmentos não consecutivos é pi/4: as quatro direções ímpares realizam essa distância, e as direções pares não introduzem separação menor. Portanto a(P)=sin(pi/4)=sqrt(2)/2. Com a cota superior universal A7<=sqrt(2)/2, segue a igualdade e a atingibilidade.

## Reprodutibilidade e escopo

O verificador associado reconstrói a configuração e confere simbolicamente as 30 desigualdades racionais dos parâmetros e os 35 determinantes não nulos. A classificação global das 2520 ordens de inclinação continua sendo uma investigação distinta; não é necessária para provar o valor de A7 quando já existe esta testemunha e a cota superior universal.