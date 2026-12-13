# M8 — parametros dos cruzamentos de S1 com S4, S5 e S6

## 1. Coordenadas

Na base ((v_3,v_5)), ponha
[
v_2=(-X,\rho X),quad v_3=(1,0),quad
v_4=(-a,-b),quad v_5=(0,1),quad
v_6=(-A,-B),
]
com (X,\rho,a,b,A,B>0) na configuracao considerada. Escreva o vetor inicial como
[
v_1=(p,q).
]
Como a direcao-limite de (v_1) e horizontal e a de (v_5) e vertical, ([v_1,v_5]=p\ne0) em configuracoes suficientemente proximas do limite.

Para (j=4,5,6), seja (R_{1j}=P_{j-1}-P_0=v_1+cdots+v_{j-1}). Os parametros do cruzamento sao
[
s_{1j}=\frac{[R_{1j},v_j]}{[v_1,v_j]},
qquad
t_{1j}=\frac{[R_{1j},v_1]}{[v_1,v_j]}.
]
A incidencia propria equivale a (0<s_{1j},t_{1j}<1).

## 2. Cruzamento (1,4)

Temos
[
R_{14}=(p-X+1,q+\rho X),quad
D_{14}=[v_1,v_4]=qa-pb.
]
Logo
[
s_{14}=\frac{-b(p-X+1)+a(q+\rho X)}{qa-pb},
]
[
t_{14}=\frac{q(1-X)-p\rho X}{qa-pb}.
]
As duas fracoes devem pertencer a (0,1). O sinal de (D_{14}) nao e fixado a priori.

## 3. Cruzamento (1,5)

Agora
[
R_{15}=(p-X+1-a,q+\rho X-b),quad
[v_1,v_5]=p.
]
Assim:
[
s_{15}=\frac{p-X+1-a}{p},
]
[
t_{15}=\frac{q(1-X-a)}p-\rho X+b.
]
A condicao propria exige (p\ne0) e (0<s_{15},t_{15}<1). Em particular, (s_{15}<1) e (s_{15}>0) equivalem a
[
\min(0,p)<p-X+1-a<\max(0,p),
]
forma que preserva os dois sinais possiveis de p. Como (p\to0) ou nao depende da normalizacao da base, nao se deve multiplicar desigualdades por p sem fixar seu sinal.

## 4. Cruzamento (1,6)

Temos
[
R_{16}=(p-X+1-a,q+\rho X-b+1),
quad D_{16}=[v_1,v_6]=qA-pB.
]
Portanto:
[
s_{16}=\frac{-B(p-X+1-a)+A(q+\rho X-b+1)}{qA-pB},
]
[
t_{16}=\frac{q(p-X+1-a)-p(q+\rho X-b+1)}{qA-pB}.
]
Novamente, (0<s_{16},t_{16}<1).

## 5. Nao concorrencia tripla

Os cruzamentos (1,4), (1,5), (1,6) ocorrem todos sobre S1. A ausencia de concorrencia tripla implica que os tres parametros medidos em S1 sao dois a dois distintos:
[
oxed{s_{14}\ne s_{15},quad s_{14}\ne s_{16},quad s_{15}\ne s_{16}.}
]
Isto e uma restricao exata adicional. Nao determina, sem mais informacao, qual parametro e maior.

## 6. Conclusao

As formulas explicitam como ρ entra nos cruzamentos de S1 com os segmentos centrais. Entretanto, ainda nao fornecem uma cota inferior para ρ: isso exigiria controlar (p,q,X) e os sinais dos denominadores usando tambem os cruzamentos (1,3), (1,7), (1,8) e os demais pares. A proxima reducao deve usar as tres desigualdades (0<s_{14},s_{15},s_{16}<1) e a separacao dos parametros, sem presumir sinal para p ou (qA-pB).
