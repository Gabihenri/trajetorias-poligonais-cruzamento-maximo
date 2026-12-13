# M8 — Caso A3b: ordem correta de X17 e X27 sobre S7

## Notação e parâmetros

Em cada trajetória finita:
[
u_1=P_1-P_0,\
u_2=P_2-P_1,\
w_7=P_7-P_6,\
a_7=P_0-P_6,\
r_7=P_1-P_6=a_7+u_1.
]
Use [a,b]=a_xb_y−a_yb_x.

Resolvendo as interseções:
[
t_{17}=\frac{[a_7,u_1]}{[w_7,u_1]},qquad
t_{27}=\frac{[r_7,u_2]}{[w_7,u_2]}.
]
Os parâmetros pertencem a (0,1), pois os cruzamentos são próprios.

## Fatoração exata

[
t_{17}-t_{27}=
\frac{[a_7,u_1][w_7,u_2]-[a_7+u_1,u_2][w_7,u_1]}
{[w_7,u_1][w_7,u_2]}.
]
Expandindo [a7+u1,u2] e aplicando a identidade de Plücker em dimensão dois:
[
[a_7,u_1][w_7,u_2]-[a_7,u_2][w_7,u_1]
=[a_7,w_7][u_1,u_2],
]
obtemos:
[
\begin{aligned}
&[a_7,w_7][u_1,u_2]-[u_1,u_2][w_7,u_1]\\
&=[u_1,u_2]([a_7,w_7]+[u_1,w_7])\\
&=[u_1,u_2][a_7+u_1,w_7].
\end{aligned}
]
Como a7+u1=r7:
[
\boxed{
t_{17}-t_{27}=
\frac{[r_7,w_7][u_1,u_2]}
{[w_7,u_1][w_7,u_2]}.
}
]

## Observação sobre a auditoria anterior

A versão anterior estava errada ao escrever t17 com numerador [r7,u1]. A versão corretiva seguinte também foi excessivamente restritiva ao concluir que a fatoração não existia. A fatoração acima é válida com os dois numeradores ancorados corretamente.

## Limite lógico

A identidade determina a ordem pelo sinal do quociente. Ela não fixa isoladamente o sinal no limite A3b, pois [r7,w7] e [u1,u2] podem tender a zero. A análise assintótica ainda precisa controlar suas taxas e os denominadores.
