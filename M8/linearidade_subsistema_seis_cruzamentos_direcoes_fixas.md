# M8 — linearidade do subsistema dos seis cruzamentos finais para direções fixas

## 1. Parâmetros e hipótese de não paralelismo

Considere (r_4,\ldots,r_8) fixados, positivos, e suponha:
[
r_j\ne r_{j+1}\quad(j=4,5,6,7),
]
e
[
r_j\ne r_k
]
para cada par não consecutivo exigido entre os seis pares ((4,6),(4,7),(4,8),(5,7),(5,8),(6,8)). Os casos de igualdade devem ser analisados separadamente: suportes paralelos distintos não se cruzam; suportes coincidentes não produzem cruzamento próprio.

As variáveis restantes são (q_4,\ldots,q_8), com (s_j=q_jr_j).

## 2. Alturas afins

Para vértices compartilhados:
[
H_j=\frac{q_jr_j-q_{j+1}r_{j+1}}{r_j-r_{j+1}},
\quad j=4,5,6,7.
]
Para os cruzamentos entre segmentos finais:
[
H_{jk}=\frac{q_jr_j-q_kr_k}{r_j-r_k}.
]
Com os (r_j) fixos, cada uma dessas expressões é linear (homogênea) em (q_4,\ldots,q_8).

## 3. Condições de cruzamento como desigualdades lineares

Os intervalos dos segmentos são:
[
I_4=(H_3,H_4),\
I_5=(H_5,H_4),\
I_6=(H_5,H_6),\
I_7=(H_7,H_6),\
I_8=(H_7,H_8).
]
Para cada par final ((j,k)), a condição de cruzamento próprio é:
[
H_{jk}\in I_j\cap I_k.
]
Isto equivale a exigir que (H_{jk}) seja maior que os dois limites inferiores e menor que os dois limites superiores. Cada comparação tem a forma (H_{jk}-H_m>0) ou (H_{jk}-H_m<0). Como ambas as alturas são lineares em (q), cada comparação é uma desigualdade linear em (q_4,\ldots,q_8), após multiplicação pelo denominador constante, com inversão do sinal quando necessário.

Assim, para direções fixas e denominadores não nulos, os 24 testes de intervalo dos seis pares finais formam um sistema de desigualdades lineares estritas em cinco variáveis.

## 4. Condições adicionais lineares

Também são lineares em (q), para (r) fixo:
- (q_j>0);
- (s_j=q_jr_j>0);
- distinção dos pontos sobre (S_1): (s_j\ne s_k), que se divide em dois ramos lineares estritos;
- distinção dos pontos sobre (S_2): (q_j\ne q_k), também separável em ramos lineares;
- inclusões (q_j\in I_j), pois (q_j,H_j,H_3) são lineares se (H_3) for tratado como dado fixo.

A última ressalva é importante: no problema completo, (H_3) é determinado pelos parâmetros anteriores da trajetória e pode depender das variáveis. A afirmação de linearidade desta seção é para o subsistema final com (r) e (H_3) fixados.

## 5. Limite da redução

Este resultado não torna linear o sistema global M8. As condições de cruzamento (S_3\cap S_j) envolvem (H_3), (V), (q_j) e produtos entre parâmetros; quando (H_3) varia com os parâmetros, surgem termos não lineares. A contribuição rigorosa aqui é mais restrita: **o subsistema dos seis cruzamentos entre (S_4,\ldots,S_8) pode ser testado por programação linear estrita para cada escolha fixa das direções e de (H_3)**.

Uma implementação pode testar viabilidade estrita maximizando uma folga comum \(\varepsilon\), impondo cada desigualdade na forma (a_i\cdot q\ge\varepsilon), com normalização de escala para evitar que a homogeneidade permita aumentar a folga indefinidamente.
