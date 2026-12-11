# Ramo S2 colapsado — auditoria combinada das alternâncias de S1, S5 e S7

## Configuração-limite

\[
\begin{aligned}
P_0^*&=(\alpha,0),&P_1^*&=P_2^*=(0,0),\\
P_3^*&=(\beta,\beta),&P_4^*&=(0,0),&
P_5^*&=(0,\gamma),\\
P_6^*&=(0,0),&P_7^*&=(\delta,-\delta),&
P_8^*&=(\eta,-\eta),
\end{aligned}
\]
com \(\alpha,\beta,\gamma,\delta\ne0\).

## Restrições obtidas

1. Pela reta de S1, a cadeia S3,...,S8 tem alternância de lados. Como os determinantes-limite em P3, P5 e P7 são não nulos:
\[
\beta\gamma>0,\qquad \beta\delta<0.
\]
Equivalente a \(\operatorname{sgn}\beta=\operatorname{sgn}\gamma=-\operatorname{sgn}\delta\).

2. Pela reta de S5, os cinco segmentos S1,S2,S3,S4,S7,S8? Atenção: para a cadeia usada na prova de \(\alpha\beta<0\), somente S1,S2,S3 são necessários. Eles formam três alternâncias consecutivas, ligando P0 a P3. Os determinantes-limite são \(-\alpha\gamma\) em P0 e \(-\beta\gamma\) em P3. Logo:
\[
\alpha\beta<0.
\]

3. Pela reta de S7, os segmentos S1,S2,S3,S4,S5 cruzam S7. São cinco alternâncias consecutivas, ligando P0 a P5. Os determinantes-limite são \(\alpha\delta\) e \(\gamma\delta\). Logo:
\[
\alpha\gamma<0.
\]

4. Se \(\eta\ne0\), a reta de S1 também força \(\delta\eta<0\). A inclusão \(Q\in[P_7^*,P_8^*]\) já exige \(\delta\eta\le0\).

## Redundância — não há nova obstrução

A condição obtida com S7 não é independente:
\[
\alpha\beta<0,\quad \beta\gamma>0
\quad\Longrightarrow\quad
\alpha\gamma<0.
\]
Portanto, a alternância relativa a S7 confirma a consistência do sistema, mas não o restringe mais.

Um sistema mínimo de sinais necessário, até aqui, é:
\[
\boxed{
\alpha\beta<0,\qquad
\beta\gamma>0,\qquad
\gamma\delta<0
}
\]
e, quando \(\eta\ne0\),
\[
\boxed{\delta\eta<0.}
\]
Essas desigualdades são compatíveis. Por exemplo, a atribuição formal de sinais
\((\alpha,\beta,\gamma,\delta,\eta)=(+,-,-,+,-)\)
satisfaz todas, mas não constitui uma trajetória nem prova que exista perturbação admissível.

## Correção de escopo

A afirmação “S5 cruza S1,S2,S3,S4,S7,S8” é verdadeira, mas a prova de \(\alpha\beta<0\) usa apenas a cadeia S1,S2,S3. Não se inferem sinais para vértices cujos determinantes-limite são zero.

## Estado lógico

- As desigualdades acima são condições necessárias **provadas** para este ramo.
- A condição de S7 é **redundante**.
- Não foi encontrada contradição de sinais.
- A existência de uma perturbação finita que satisfaça simultaneamente os 21 cruzamentos próprios, a distinção dos pontos de cruzamento e a ausência de concorrências triplas continua **em aberto**.
