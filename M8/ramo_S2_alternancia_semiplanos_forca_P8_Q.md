# Ramo S2 colapsado — alternância de semiplanos imposta por S1

## Hipóteses

Considere uma sequência de trajetórias admissíveis de oito segmentos no ramo em que somente S2 colapsa, no regime angular rígido já estudado. Use a parametrização limite, com Q=(0,0):
\[
\begin{aligned}
P_0^*&=(\alpha,0),&P_1^*&=P_2^*=(0,0),\\
P_3^*&=(\beta,\beta),&P_4^*&=(0,0),&
P_5^*&=(0,\gamma),\\
P_6^*&=(0,0),&P_7^*&=(\delta,-\delta),&
P_8^*&=(\eta,-\eta),
\end{aligned}
\]
onde alpha,beta,gamma,delta são não nulos.

## Lema — alternância de lados

Em cada trajetória finita, a reta-suporte de S1 separa estritamente os extremos de cada segmento Sj, para j=3,4,5,6,7,8, pois todos esses pares são não consecutivos a S1 e devem cruzar propriamente.

Defina
\[
\sigma_n(R)=\operatorname{sgn}\det(P_1^{(n)}-P_0^{(n)},R-P_0^{(n)}).
\]
Então
\[
\sigma_n(P_{j-1}^{(n)})=-\sigma_n(P_j^{(n)})
\quad(j=3,4,5,6,7,8).
\]
Consequentemente, os sinais dos vértices P3,P5,P7 são iguais entre si em cada trajetória finita; os sinais de P4,P6,P8 também são iguais entre si.

## Corolário — restrições estritas nos parâmetros-limite

Os determinantes-limite dos vértices 3, 5 e 7 em relação à reta-suporte de S1* são:
\[
\begin{aligned}
d_3&=\det(P_1^*-P_0^*,P_3^*-P_0^*)=-\alpha\beta,\\
d_5&=\det(P_1^*-P_0^*,P_5^*-P_0^*)=-\alpha\gamma,\\
d_7&=\det(P_1^*-P_0^*,P_7^*-P_0^*)=\alpha\delta.
\end{aligned}
\]
Como esses três valores são não nulos, seus sinais são estáveis para n suficientemente grande. A alternância força os três a terem o mesmo sinal. Portanto:
\[
\boxed{\operatorname{sgn}(\beta)=\operatorname{sgn}(\gamma)
=-\operatorname{sgn}(\delta).}
\]
Em particular,
\[
\boxed{\beta\gamma>0,\quad \gamma\delta<0,\quad \beta\delta<0.}
\]

## Restrição para P8

Se eta é não nulo, o determinante-limite de P8 é
\[
d_8=\det(P_1^*-P_0^*,P_8^*-P_0^*)=\alpha\eta.
\]
Como P8 tem paridade oposta a P7, d8 tem sinal oposto a d7. Logo
\[
\operatorname{sgn}(\eta)=-\operatorname{sgn}(\delta),
\]
isto é,
\[
\boxed{\delta\eta<0\quad(\eta\ne0).}
\]
Mas a inclusão já demonstrada Q em S8*=[P7*,P8*] também exige delta eta <= 0. Portanto, para eta não nulo, as condições são compatíveis; não há contradição e não se pode concluir que eta=0.

Se eta=0, o determinante-limite d8 é zero e a alternância de lados de P8 precisa ser decidida por termos de ordem superior.

## Consequência

A única restrição nova obtida por esse argumento é
\[
\boxed{\operatorname{sgn}(\beta)=\operatorname{sgn}(\gamma)
=-\operatorname{sgn}(\delta),}
\]
e, se eta não nulo,
\[
\boxed{\delta\eta<0.}
\]
A segunda coincide com a condição de inclusão de Q em S8*. O argumento não força P8*=Q.

## Classificação lógica

- Alternância de semiplanos para os cruzamentos de S1: **exata em cada trajetória finita**.
- Relação de sinais entre beta, gamma e delta: **provada**.
- Condição delta eta<0 quando eta não nulo: **provada**.
- Necessidade de eta=0: **não provada**.
- Existência/impossibilidade de perturbação admissível do esqueleto: **em aberto**.
