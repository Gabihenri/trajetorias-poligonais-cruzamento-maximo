# M8 — Caso A3b: fórmula determinantal para a ordem de X57 e X58

## Configuração

Em cada trajetória finita, sejam:
[
e=P_5-P_4,\
v_7=P_7-P_6,\
v_8=P_8-P_7,\
r=P_7-P_4.
]
Use o determinante planar [u,v]=u_xv_y-u_yv_x.

Os cruzamentos próprios de S5 com S7 e S8 têm parâmetros t7,t8∈(0,1) na parametrização P4+t e de S5.

## Parâmetros exatos

Resolvendo P4+t7 e=P6+s v7 e P4+t8 e=P7+s'v8:
[
t_7=\frac{[r,v_7]}{[e,v_7]},\qquad
t_8=\frac{[r,v_8]}{[e,v_8]}.
]
Os denominadores são não nulos porque os respectivos segmentos se cruzam propriamente.

Logo:
[
t_7-t_8=
\frac{[r,v_7][e,v_8]-[r,v_8][e,v_7]}
{[e,v_7][e,v_8]}.
]
Pela identidade de determinantes em dimensão dois, o numerador é:
[
[e,r][v_7,v_8].
]
Portanto:
[
\boxed{
t_7-t_8=
\frac{[e,r][v_7,v_8]}{[e,v_7][e,v_8]}.
}
]

## Interpretação geométrica

- [e,r] mede a orientação do triângulo P4,P5,P7;
- [v7,v8] mede a orientação da mudança de direção entre S7 e S8;
- os denominadores registram as orientações relativas de S5 com S7 e S8.

Assim, a ordem X57 antes/depois de X58 sobre S5 é determinada pelo sinal desse produto quociente.

Como X57 e X58 são distintos (ausência de concorrência tripla S5,S7,S8), o numerador é não nulo. Em particular:
[
[e,r]\ne0,\qquad [v_7,v_8]\ne0.
]
A primeira desigualdade diz que P4,P5,P7 não são colineares. A segunda diz que S7 e S8 não são colineares. Se S7 e S8 fossem colineares, seus suportes coincidiriam e, como ambos cruzam S1 propriamente, haveria um ponto comum a S1,S7,S8, proibido pela ausência de concorrência tripla.

## Limite no Caso A3b

No limite, S5 degenera em Q, e S7*,S8* têm o mesmo suporte. Consequentemente:
[
[e,r]\to0,qquad [v_7,v_8]\to0
]
quando os vetores são considerados sem normalização e convergem aos vetores-limite correspondentes. O sinal do produto para cada n, porém, pode permanecer positivo ou negativo; a anulação no limite não determina a ordem dos parâmetros.

## Conclusão

A fórmula determinantal é exata e substitui a comparação abstrata dos parâmetros por orientações de triângulos. Ainda não exclui A3b. A próxima tentativa deve combinar os sinais de [e,r] e [v7,v8] com a condição de que X46 seja próprio e com a ordem extrema de X58 entre X48 e X68.
