# M8 — classificacao assinada da ordem dos cruzamentos S1/S4 em S7 e S8

## 1. Contexto e identidade

No ramo (p>0), temos
[
[v_1,v_4]=-pb-a\lambda\rho X<0.
]
Para (j=7,8), os cruzamentos (X_j=S_1\cap S_j) e (Y_j=S_4\cap S_j) sao proprios e internos. Escreva
[
X_j=\alpha_{1j}v_1,\qquad
Y_j=O+y_jv_4,
]
com (O=S_1\cap S_4), (y_j=\gamma_{4j}-u_0). A identidade vetorial
[
Y_j-X_j=(\beta_{4j}-\alpha_{1j})v_j
]
fornece
[
\boxed{\beta_{4j}-\alpha_{1j}
=\frac{(\gamma_{4j}-u_0)[v_1,v_4]}{[v_1,v_j]}}.
]

## 2. Nao anulacao

Como (S_1,S_4,S_j) nao podem ser concorrentes, (Y_j\ne O), portanto
[
\boxed{\gamma_{4j}-u_0\ne0.}
]
Os cruzamentos proprios (S_1\cap S_j) implicam ([v_1,v_j]\ne0). Assim, a diferenca dos parametros e nao nula, como tambem exige a ausencia de concorrencia tripla.

## 3. Regra exata de ordem

Como ([v_1,v_4]<0),
[
\operatorname{sgn}(\beta_{4j}-\alpha_{1j})
=-\operatorname{sgn}((\gamma_{4j}-u_0)[v_1,v_j]).
]
Logo:
- (α_{1j}<β_{4j}) se e somente se ((\gamma_{4j}-u_0)[v_1,v_j]<0);
- (β_{4j}<α_{1j}) se e somente se ((\gamma_{4j}-u_0)[v_1,v_j]>0).

Em coordenadas:
[
[v_1,v_7]=pn+\lambda\rho Xm,
\qquad
[v_1,v_8]=ps+\lambda\rho Xr.
]
Portanto os quatro estratos de ordem equivalem aos quatro pares de sinais:
[
\big(\operatorname{sgn}((\gamma_{47}-u_0)(pn+\lambda\rho Xm)),
\operatorname{sgn}((\gamma_{48}-u_0)(ps+\lambda\rho Xr))\big)
\in\{(+,+),(+,-),(-,+),(-,-)\}.
]
O sinal positivo em cada componente corresponde a (β<α); o negativo corresponde a (α<β).

## 4. O que foi e nao foi provado

Foi obtida uma equivalencia exata entre a ordem dos cruzamentos e sinais de expressoes escalares. Nenhum dos quatro estratos foi eliminado. Em particular, (u_0>0) nao determina o sinal de (γ_{4j}-u_0), e os sinais de (pn+\lambda\rho Xm) e (ps+\lambda\rho Xr) ainda dependem dos vetores (v_7,v_8).

## 5. Proximo passo

Substituir as expressoes de (γ_{47},γ_{48}) e as condicoes internas dos cruzamentos (1,7),(1,8),(4,7),(4,8), para obter desigualdades diretamente em (m,n,r,s). A meta e testar cada estrato sem impor sinais nao demonstrados.
