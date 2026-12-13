# M8 — Caso B: condição de equilíbrio longitudinal e transversal

## Configuração

Considere:
\[
u_1=(a_n,\varepsilon_n),\quad u_2=(-b_n,\eta_n),
\quad a_n\to a>0,\ b_n\to b>0,
\quad \varepsilon_n,\eta_n\to0.
\]
Para j=4,...,8, os cruzamentos próprios com S1 e S2 dão:
\[
X_{1j}=P_1-\alpha_{j,n}u_1,\quad
X_{2j}=P_1+\beta_{j,n}u_2,
\quad 0<\alpha_{j,n},\beta_{j,n}<1.
\]
Escreva X2j−X1j=(Ljn,Tjn), onde:
\[
L_{j,n}=\alpha_{j,n}a_n-\beta_{j,n}b_n,\quad
T_{j,n}=\alpha_{j,n}\varepsilon_n+\beta_{j,n}\eta_n.
\]

## Relação angular

Como X2j−X1j é paralelo a Sj, e a direção-limite θj não é horizontal:
\[
L_{j,n}/T_{j,n}\to\cot\theta_j.
\]
No padrão correto de M=8:
- j=4: θ4=π/4, logo L/T→1;
- j=5,6: θ=π/2, logo L/T→0;
- j=7,8: θ=3π/4, logo L/T→−1.

Portanto:
\[
L_{j,n}=(c_j+o(1))T_{j,n},
\]
com c4=1, c5=c6=0 e c7=c8=−1.

Em particular, extraindo subsequência em que αj,n→αj e βj,n→βj:
\[
a\alpha_j=b\beta_j.
\]
Assim os dois parâmetros-limite são simultaneamente zero ou simultaneamente positivos, e os dois pontos X1j,X2j convergem ao mesmo Qj∈L.

## Limitação

A relação não determina as escalas quando αj,n,βj,n→0, nem exclui o Caso B. É condição necessária, não suficiente.
