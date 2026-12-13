# Auditoria crítica — M8: a família local S3–S8 não satisfaz o padrão angular-limite

## Erro identificado

A família registrada em:
- `caso_B_familia_assintotica_retorno_local.md`;
- `correcao_realizacao_vetorial_sistema_local.md`;
- `correcao_extensao_local_S7_S8_exemplo_racional.md)

foi usada como se representasse o padrão angular ótimo do Caso B. Isso é falso.

No padrão de igualdade do limite superior para M=8, após rotação/reflexão:
[
(\theta_1,\ldots,\theta_8)
=(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi.
]
Em particular, as direções de (S_3,S_4) devem tender a (pi/4), e as de (S_5,S_6) a (pi/2).

Mas na família usada:
[
u=P_3-P_2=(1,0),\quad
e=P_4-P_3=(-1/2,-t),
]
[
v=P_5-P_4=(0,1),\quad
w=P_6-P_5=(t,-1-t).
]
Logo:
[
\theta_3\to0,quad\theta_4\to0,quad
\theta_5=\pi/2,quad\theta_6\to\pi/2.
]
A separação projetiva entre (S_3) e (S_5) tende a (pi/2), enquanto o padrão exige (pi/4). Uma rotação global não corrige diferenças angulares.

Além disso, no exemplo racional para S7,S8:
[
P_7-P_6=(-7/100,8/100),\
P_8-P_7=(30/100,-28/100),
]
ambos têm direções projetivas tendendo aproximadamente a (3\pi/4) apenas no regime t→0 se forem integrados numa família apropriada; o exemplo isolado t=3/100 não prova convergência angular.

## Consequência

Os cálculos de cruzamentos próprios apresentados para os vetores escolhidos podem estar corretos como geometria local, mas não servem para testar a igualdade assintótica de (A_8\le\sqrt2/2), pois falham já na condição angular de S3/S5.

Portanto:
1. revogar a interpretação da família como aproximação do padrão ótimo M8;
2. manter somente os cálculos de incidência como exemplos locais independentes;
3. refazer a parametrização respeitando desde o início as direções-limite de todos os oito segmentos.

## Parametrização correta a usar daqui em diante

Fixe por rotação:
[
d_1=d_2=(1,0),\
d_3=d_4=(1,1)/\sqrt2,\
d_5=d_6=(0,1),\
d_7=d_8=(-1,1)/\sqrt2
]
como direções não orientadas. As orientações dos vetores de deslocamento podem ser positivas ou negativas em cada par, conforme a trajetória e o ramo geométrico.

Qualquer construção quase ótima deve ter:
[
\operatorname{dist}_\pi(\theta_i,\theta_i^*)\to0
]
para todos i, não apenas satisfazer cruzamentos selecionados.

## Status corrigido

O Caso B continua aberto. A extensão anterior para S7,S8 não é evidência a favor nem contra (A_8=\sqrt2/2). É apenas um exemplo de incidências locais com direções-limite erradas para o problema M8.
