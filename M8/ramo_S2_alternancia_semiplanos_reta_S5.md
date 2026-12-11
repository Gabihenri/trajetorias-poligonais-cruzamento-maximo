# Ramo S2 colapsado — alternância em relação à reta de S5

## Hipóteses e parametrização

Considere a sequência admissível no ramo de colapso único S2, com configuração-limite normalizada por Q=(0,0):
\[
\begin{aligned}
P_0^*&=(\alpha,0),&P_1^*&=P_2^*&=(0,0),\\
P_3^*&=(\beta,\beta),&P_4^*&=(0,0),&
P_5^*&=(0,\gamma),\\
P_6^*&=(0,0),&P_7^*&=(\delta,-\delta),&
P_8^*&=(\eta,-\eta),
\end{aligned}
\]
com \(\alpha,\beta,\gamma,\delta\ne0\). O segmento S5 tem limite não degenerado e direção vertical.

## Lema — cadeia de alternância

Para cada n, defina a função orientada em relação à reta de S5:
\[
\tau_n(R)=\det(P_5^{(n)}-P_4^{(n)},R-P_4^{(n)}).
\]
Se Sj cruza propriamente S5, então os valores de \(\tau_n\) em seus dois extremos têm sinais estritamente opostos.

Os segmentos S1, S2 e S3 são todos não consecutivos a S5. Logo:
\[
\begin{aligned}
\operatorname{sgn}\tau_n(P_0^{(n)})
&=-\operatorname{sgn}\tau_n(P_1^{(n)}),\\
\operatorname{sgn}\tau_n(P_1^{(n)})
&=-\operatorname{sgn}\tau_n(P_2^{(n)}),\\
\operatorname{sgn}\tau_n(P_2^{(n)})
&=-\operatorname{sgn}\tau_n(P_3^{(n)}).
\end{aligned}
\]
Com três alternâncias, os sinais em P0 e P3 são opostos.

## Teorema — relação entre alpha e beta

No limite, como \(P_5^*-P_4^*=(0,\gamma)\), temos:
\[
\begin{aligned}
\tau_*(P_0^*)&=\det((0,\gamma),(\alpha,0))=-\alpha\gamma,\\
\tau_*(P_3^*)&=\det((0,\gamma),(\beta,\beta))=-\beta\gamma.
\end{aligned}
\]
Ambos são não nulos, de modo que seus sinais coincidem com os sinais dos determinantes correspondentes para n suficientemente grande. Como a cadeia acima força sinais opostos:
\[
(-\alpha\gamma)(-\beta\gamma)<0.
\]
Portanto:
\[
\boxed{\alpha\beta<0.}
\]
\(\square\)

## Compatibilidade com a condição obtida usando S1

A análise anterior de S1 forneceu:
\[
\beta\gamma>0,\qquad \gamma\delta<0.
\]
A nova condição acrescenta:
\[
\alpha\beta<0.
\]
As três desigualdades são simultaneamente compatíveis. Por exemplo, os sinais formais
\[
(\alpha,\beta,\gamma,\delta)=(+,-,-,+)
\]
satisfazem todas elas. Este exemplo é apenas uma atribuição de sinais, não uma construção geométrica admissível.

## O que não foi concluído

A cadeia de alternância relativa a S5 não produz, por si só, contradição com as condições de S1. Também não decide o sinal de \(\eta\) quando \(\eta=0\). As condições de ordem superior e a distinção dos 21 cruzamentos continuam pendentes.

## Classificação

- \(\alpha\beta<0\): **provado** sob as hipóteses do ramo.
- Compatibilidade das condições de sinais já obtidas: **verificada**.
- Existência ou impossibilidade de perturbação admissível: **em aberto**.
