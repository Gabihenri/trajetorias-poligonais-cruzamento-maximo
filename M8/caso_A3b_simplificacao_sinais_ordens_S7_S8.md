# M8 — Caso A3b: simplificação dos sinais das ordens em S7 e S8

## Hipóteses de limite

No Caso A3b, as direções-limite de S1 e S2 coincidem como vetores orientados da trajetória. As direções-limite de S7 e S8 pertencem à mesma reta, transversal à direção-limite de S1,S2. Logo, para n suficientemente grande, cada segmento final é transversal a ambos os segmentos iniciais e os dois determinantes com o mesmo vetor final têm o mesmo sinal.

## Fórmulas

Com:
[
u_1=P_1-P_0,\
u_2=P_2-P_1,\
w_7=P_7-P_6,quad r_7=P_1-P_6,\
w_8=P_8-P_7,quad r_8=P_1-P_7,
]
as identidades exatas são:
[
\Delta_7=t_{17}-t_{27}
=
\frac{[r_7,w_7][u_1,u_2]}
{[w_7,u_1][w_7,u_2]},
]
[
\Delta_8=t_{18}-t_{28}
=
\frac{[r_8,w_8][u_1,u_2]}
{[w_8,u_1][w_8,u_2]}.
]

Como u1,u2 têm a mesma direção-limite e cada wk tem limite transversal a essa direção:
[
[w_7,u_1][w_7,u_2]>0,qquad
[w_8,u_1][w_8,u_2]>0
]
para n suficientemente grande.

Assim:
[
\operatorname{sgn}(\Delta_7)
=\operatorname{sgn}([r_7,w_7][u_1,u_2]),
]
[
\operatorname{sgn}(\Delta_8)
=\operatorname{sgn}([r_8,w_8][u_1,u_2]).
]

Como [u1,u2] é não nulo:
[
\boxed{
\operatorname{sgn}(\Delta_7\Delta_8)
=\operatorname{sgn}([r_7,w_7][r_8,w_8]).
}
]

## Alcance

A redução elimina os denominadores da comparação entre as ordens sobre S7 e S8. Ela não determina o sinal do produto dos dois determinantes restantes. No limite A3b, ambos tendem a zero; seus sinais de primeira ordem ainda precisam ser relacionados às condições de cruzamento próprio e às demais incidências.

## Classificação

Identidades algébricas exatas combinadas com estabilidade do sinal dos denominadores perto da configuração-limite. Não é uma exclusão do Caso A3b.
