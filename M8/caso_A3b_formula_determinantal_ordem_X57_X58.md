# M8 — Caso A3b: fórmula determinantal corrigida para a ordem de X57 e X58

## Configuração

Em cada trajetória finita, sejam:
[
e=P_5-P_4,\
v_7=P_7-P_6,\
v_8=P_8-P_7,\
r=P_7-P_4.
]
Use [u,v]=u_xv_y−u_yv_x.

Os cruzamentos próprios de S5 com S7 e S8 têm parâmetros t7,t8∈(0,1) na parametrização P4+t e.

## Parâmetros exatos

Resolvendo as interseções:
[
t_7=\frac{[r,v_7]}{[e,v_7]},\qquad
t_8=\frac{[r,v_8]}{[e,v_8]}.
]
Os denominadores são não nulos pela transversalidade dos cruzamentos próprios.

Subtraindo:
[
t_7-t_8=
\frac{[r,v_7][e,v_8]-[r,v_8][e,v_7]}
{[e,v_7][e,v_8]}.
]
A identidade correta do numerador é:
[
[r,e][v_7,v_8].
]
Portanto:
[
\boxed{
t_7-t_8=
\frac{[r,e][v_7,v_8]}{[e,v_7][e,v_8]}.
}
]
A versão anterior escreveu [e,r] no numerador; isso tinha o sinal trocado e fica corrigido aqui.

## Não anulação

Como X57 e X58 são distintos pela ausência de concorrência tripla S5,S7,S8, t7≠t8 e o numerador é não nulo. Assim:
[
[r,e]\ne0,\qquad [v_7,v_8]\ne0.
]
A primeira condição exclui colinearidade de P4,P5,P7. A segunda exclui colinearidade dos suportes de S7 e S8: se coincidissem, os dois cruzamentos próprios com S1 seriam o mesmo ponto, produzindo concorrência tripla S1,S7,S8.

## Limite no Caso A3b

No limite, S5 degenera em Q e S7*,S8* têm o mesmo suporte. Portanto [r,e] e [v7,v8] tendem a zero nas coordenadas convergentes, mas seus sinais em cada trajetória finita não são determinados pelo limite.

## Conclusão

A fórmula com sinal corrigido é exata. Não exclui A3b. O sinal de t7−t8 depende dos dois determinantes de primeira ordem e dos denominadores, que ainda precisam ser relacionados às demais condições de cruzamento.
