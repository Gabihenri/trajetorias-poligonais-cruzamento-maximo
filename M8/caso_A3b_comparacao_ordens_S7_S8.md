# M8 — Caso A3b: comparação correta das ordens sobre S7 e S8

## Notação

Em cada trajetória finita, use:
[
u_1=P_1-P_0,\quad u_2=P_2-P_1,\
w_7=P_7-P_6,\quad r_7=P_1-P_6,\
w_8=P_8-P_7,\quad r_8=P_1-P_7.
]
Use [a,b]=a_xb_y−a_yb_x.

## Fórmulas corretas

Sobre S7:
[
t_{17}=\frac{[P_0-P_6,u_1]}{[w_7,u_1]},qquad
t_{27}=\frac{[r_7,u_2]}{[w_7,u_2]}.
]
Como P0−P6=r7−u1, a subtração fatoriza:
[
\boxed{
\Delta_7:=t_{17}-t_{27}
=
\frac{[r_7,w_7][u_1,u_2]}
{[w_7,u_1][w_7,u_2]}.
}
]

Sobre S8:
[
t_{18}=\frac{[P_0-P_7,u_1]}{[w_8,u_1]},qquad
t_{28}=\frac{[r_8,u_2]}{[w_8,u_2]}.
]
Como P0−P7=r8−u1:
[
\boxed{
\Delta_8:=t_{18}-t_{28}
=
\frac{[r_8,w_8][u_1,u_2]}
{[w_8,u_1][w_8,u_2]}.
}
]

## Comparação dos sinais

Como [u1,u2]≠0 sob as hipóteses de cruzamentos próprios de S7 e ausência de concorrência tripla S1,S2,S7, o fator comum pode ser cancelado:
[
\frac{\Delta_8}{\Delta_7}
=
\frac{[r_8,w_8]}{[r_7,w_7]}
\frac{[w_7,u_1][w_7,u_2]}
{[w_8,u_1][w_8,u_2]}.
]
Esta razão é exata, mas não tem sinal determinado apenas pela configuração-limite conhecida.

## Relações entre os vetores

[
r_8=r_7-w_7.
]
Logo:
[
[r_8,w_8]=[r_7,w_8]-[w_7,w_8].
]
No limite A3b, w7* e w8* são paralelos em sentidos opostos, e r7*,w7*,r8*,w8* também são colineares no suporte comum. Isso faz os determinantes relevantes tenderem a zero, mas não fixa seus sinais relativos em cada trajetória finita.

## Conclusão

As fatorações para S7 e S8 são válidas quando os pontos iniciais dos dois segmentos são tratados corretamente. A comparação reduz-se à razão acima. Ainda não há contradição: é necessário extrair condições de sinal adicionais das interseções próprias e da ordem dos cruzamentos restantes.
