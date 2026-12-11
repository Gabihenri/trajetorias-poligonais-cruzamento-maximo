# M=8 — limite superior angular e rigidez no caso de igualdade

**Data:** 11/12/2026  
**Classificação:** teorema de limite superior, rigidez necessária na igualdade e teorema separado de não atingibilidade. O valor do supremo permanece em aberto.

## 1. Funcional

Para oito segmentos, seja
[
a(P)=min_{1\le i<j\le8,\ j-i\ge2}|\sin(\theta_i-\theta_j)|.
]
Use a distância projetiva
[
d_\pi(\theta_i,\theta_j)=\min_{k\in\mathbb Z}|\theta_i-\theta_j-k\pi|\in[0,\pi/2].
]
Defina (\alpha=\arcsin(a(P))). Então toda dupla não consecutiva satisfaz (d_\pi\ge\alpha).

## 2. Limite superior por paridade

Considere os quatro segmentos ímpares (O=(1,3,5,7)). Todos os pares são não consecutivos, logo suas quatro direções no círculo projetivo de circunferência angular (\pi) têm separação circular mínima pelo menos (\alpha).

Ordenando as quatro direções ao redor do círculo, os quatro intervalos consecutivos entre pontos somam (\pi). Cada intervalo é pelo menos (\alpha), portanto (4\alpha\le\pi). O mesmo argumento vale para (E=(2,4,6,8)).

Conclui-se
[
\alpha\le\frac\pi4,
\qquad
\boxed{A_8\le\sin\frac\pi4=\frac{\sqrt2}{2}.}
]

A prova não depende de posições dos vértices, apenas das restrições angulares impostas pelos pares não consecutivos.

## 3. Rigidez necessária se a igualdade angular ocorrer

Suponha que uma trajetória admissível satisfaça (a(P)=\sqrt2/2). Então (\alpha=\pi/4). Para o conjunto ímpar, os quatro intervalos circulares somam (\pi) e cada um é pelo menos (\pi/4); logo todos são exatamente (\pi/4). Portanto, módulo uma rotação e uma reflexão,
[
\theta_1=0,\quad
\theta_3=\frac\pi4,\quad
\theta_5=\frac\pi2,\quad
\theta_7=\frac{3\pi}4
\pmod\pi.
]
O conjunto par também precisa ser uma partição equiespaçada:
[
\{\theta_2,\theta_4,\theta_6,\theta_8\}
=\left\{\phi,\phi+\frac\pi4,\phi+\frac\pi2,\phi+\frac{3\pi}4\right\}
\pmod\pi.
]

As restrições cruzadas refinam a fase. Com a normalização ímpar acima:
- (S_2), não consecutivo a (S_5,S_7), deve estar a distância pelo menos (\pi/4) de (\pi/2,3\pi/4), logo (\theta_2\in[0,\pi/4]);
- (S_4), não consecutivo a (S_1,S_7), dá (\theta_4\in[\pi/4,\pi/2]);
- (S_6), não consecutivo a (S_1,S_3), dá (\theta_6\in[\pi/2,3\pi/4]);
- (S_8), não consecutivo a (S_1,S_3,S_5), fica forçado a (\theta_8=3\pi/4).

Como as quatro direções pares também têm de estar equiespaçadas, segue necessariamente
[
\theta_2=0,\quad
\theta_4=\frac\pi4,\quad
\theta_6=\frac\pi2,\quad
\theta_8=\frac{3\pi}4
\pmod\pi.
]
Assim, no caso de igualdade, os oito segmentos ficam distribuídos em quatro classes direcionais, cada uma repetida por um par consecutivo:
[
\theta_1\equiv\theta_2,\quad
\theta_3\equiv\theta_4,\quad
\theta_5\equiv\theta_6,\quad
\theta_7\equiv\theta_8
\pmod\pi.
]

Esta rigidez é uma condição necessária, não uma contradição por si só. Para provar não atingibilidade, seria preciso combinar a colinearidade dos pares consecutivos com os cruzamentos próprios exigidos pelos outros segmentos e com a proibição de sobreposição colinear.

## 4. Estado e pendências

**Demonstrado:**
[
\boxed{A_8\le\sqrt2/2.}
]
Se uma trajetória atingir esse valor, as direções terão exatamente o padrão em quatro classes descrito acima.

**Não demonstrado:**
1. existência de uma família admissível com (a(P)\to\sqrt2/2);
2. se o supremo é atingido;
3. se existe uma família admissível quase ótima que mostre (A_8=\\sqrt2/2), ou se vale uma cota superior estritamente menor;
4. qualquer fórmula geral para (A_M) baseada apenas nos casos anteriores.

A não atingibilidade da igualdade está demonstrada em [nao_atingibilidade_limite_sqrt2_2.md](nao_atingibilidade_limite_sqrt2_2.md). Próximo passo: estudar a existência de famílias quase ótimas, permitindo degenerações e coalescência de cruzamentos no limite.
