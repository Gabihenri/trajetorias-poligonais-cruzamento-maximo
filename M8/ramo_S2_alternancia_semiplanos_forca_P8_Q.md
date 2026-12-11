# Ramo S2 colapsado — alternância de semiplanos imposta por S1

## Hipóteses

Considere uma sequência de trajetórias admissíveis de oito segmentos no ramo em que somente \(S_2\) colapsa, no regime angular rígido já estudado. Use a parametrização limite, com \(Q=(0,0)\):
\[
\begin{aligned}
P_0^*&=(\alpha,0),&P_1^*&=P_2^*&=(0,0),\\
P_3^*&=(\beta,\beta),&P_4^*&=(0,0),&
P_5^*&=(0,\gamma),\\
P_6^*&=(0,0),&P_7^*&=(\delta,-\delta),&
P_8^*&=(\eta,-\eta),
\end{aligned}
\]
onde \(\alpha,\beta,\gamma,\delta\ne0\). O segmento \(S_1^*\) é não degenerado, portanto \(\alpha\ne0\).

## Lema — alternância de lados

Em cada trajetória finita, a reta-suporte de \(S_1\) separa estritamente os extremos de cada segmento \(S_j\), para todo \(j=3,4,5,6,7,8\), pois todos esses pares são não consecutivos a \(S_1\) e devem cruzar propriamente.

Defina
\[
\sigma_n(R)=\operatorname{sgn}\det(P_1^{(n)}-P_0^{(n)},R-P_0^{(n)}).
\]
Então
\[
\sigma_n(P_{j-1}^{(n)})=-\sigma_n(P_j^{(n)})
\quad(j=3,4,5,6,7,8).
\]
Logo os sinais dos vértices de índices 2,4,6,8 são iguais entre si, e os sinais dos vértices de índices 3,5,7 são iguais entre si, sempre que considerados em cada trajetória finita.

## Corolário — restrições estritas nos parâmetros-limite

Os determinantes-limite dos vértices 3, 5 e 7 em relação à reta-suporte de \(S_1^*\) são:
\[
\begin{aligned}
\det(P_1^*-P_0^*,P_3^*-P_0^*)&=-\alpha\beta,\\
\det(P_1^*-P_0^*,P_5^*-P_0^*)&=-\alpha\gamma,\\
\det(P_1^*-P_0^*,P_7^*-P_0^*)&=\alpha\delta.
\end{aligned}
\]
Como \(\alpha,\beta,\gamma,\delta\) são não nulos, esses sinais são estáveis para n suficientemente grande. A alternância anterior força os três determinantes a terem o mesmo sinal. Portanto:
\[
\boxed{\operatorname{sgn}(\beta)
=\operatorname{sgn}(\gamma)
=-\operatorname{sgn}(\delta).}
\]
Em particular,
\[
\boxed{\beta\gamma>0,\qquad \gamma\delta<0,\qquad \beta\delta<0.}
\]
\(\square\)

## Restrição adicional para P8

Se \(\eta\ne0\), o mesmo argumento inclui o vértice \(P_8^*\), cujo determinante-limite é \(\alpha\eta\). Seu sinal deve ser oposto ao dos vértices 3, 5 e 7. Isso dá
\[
\operatorname{sgn}(\eta)=-\operatorname{sgn}(\beta),
\]
equivalentemente \(\delta\eta>0\) usando a relação já obtida? Não: como \(\operatorname{sgn}(\delta)=-\operatorname{sgn}(\beta)\), resulta \(\operatorname{sgn}(\eta)=\operatorname{sgn}(\delta)\), portanto
\[
\boxed{\delta\eta>0\quad(\eta\ne0).}
\]
Esse sinal é compatível com a condição de que \(Q\in[P_7^*,P_8^*]\) somente se os parâmetros \(\delta,\eta\) tiverem sinais opostos. Assim, para \(\eta\ne0\), as duas condições são incompatíveis. Consequentemente,
\[
\boxed{\eta=0.}
\]

## Teorema — o extremo P8 também é forçado a Q

Sob as hipóteses do ramo, necessariamente
\[
\boxed{P_8^*=Q.}
\]

### Prova

Já sabemos que \(Q\in S_8^*=[P_7^*,P_8^*]\), o que, na parametrização sobre a reta de direção \((1,-1)\), exige \(\delta\eta\le0\). Se \(\eta\ne0\), a alternância de lados em relação a \(S_1\) exige \(\delta\eta>0\), contradição. Logo \(\eta=0\), isto é, \(P_8^*=Q\). \(\square\)

## Consequência

O esqueleto do ramo S2 fica ainda mais rígido:
\[
P_1^*=P_2^*=P_4^*=P_6^*=P_8^*=Q,
\]
com
\[
S_3^*=S_4^*,\qquad S_5^*=S_6^*,\qquad S_7^*=[Q,P_7^*],\quad S_8^*=[P_7^*,Q].
\]
Assim, também \(S_7^*=S_8^*\): o último par consecutivo retraceia o mesmo segmento.

## Classificação lógica

- Alternância de semiplanos para os cruzamentos de \(S_1\): **exata em cada trajetória finita**.
- Relação de sinais \(\operatorname{sgn}(\beta)=\operatorname{sgn}(\gamma)=-\operatorname{sgn}(\delta)\): **provada**.
- Necessidade de \(P_8^*=Q\): **provada**, combinando alternância e inclusão \(Q\in S_8^*\).
- Existência/impossibilidade de perturbação admissível do esqueleto resultante: **em aberto**.
