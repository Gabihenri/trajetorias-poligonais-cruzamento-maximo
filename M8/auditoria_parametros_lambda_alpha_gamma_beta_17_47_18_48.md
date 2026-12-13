# M8 — auditoria e formulas exatas dos quatro parametros para j=7,8

## 1. Convencao sem ambiguidade

Para cada j=7,8, sejam:
- (X_j=S_1\cap S_j);
- (Y_j=S_4\cap S_j).

Definimos quatro parametros:
[
X_j=\lambda_{1j}v_1=P_{j-1}+\alpha_{1j}v_j,
]
[
Y_j=P_3+\gamma_{4j}v_4=P_{j-1}+\beta_{4j}v_j.
]
Assim:
- lambda e medido em S1;
- alpha e medido em Sj;
- gamma e medido em S4;
- beta e medido em Sj.

Todos estao em (0,1), pois os cruzamentos sao proprios.

A ausencia de concorrencia tripla implica:
[
\alpha_{1j}\ne\beta_{4j},\quad
\lambda_{1j}\ne t_0,\quad
\gamma_{4j}\ne u_0.
]

## 2. Formula geral por determinantes

Para (R_{1j}=P_{j-1}-P_0=\sum_{r=1}^{j-1}v_r), da equacao
[
\lambda_{1j}v_1-\alpha_{1j}v_j=R_{1j}
]
obtemos:
[
\boxed{\lambda_{1j}=\frac{[R_{1j},v_j]}{[v_1,v_j]}},
\qquad
\boxed{\alpha_{1j}=\frac{[R_{1j},v_1]}{[v_1,v_j]}}.
]

Para (R_{4j}=P_{j-1}-P_3=\sum_{r=4}^{j-1}v_r), da equacao
[
\gamma_{4j}v_4-\beta_{4j}v_j=R_{4j}
]
obtemos:
[
\boxed{\gamma_{4j}=\frac{[R_{4j},v_j]}{[v_4,v_j]}},
\qquad
\boxed{\beta_{4j}=\frac{[R_{4j},v_4]}{[v_4,v_j]}}.
]

Estas formulas exigem os denominadores nao nulos, garantidos pelos cruzamentos transversais proprios.

## 3. Aplicacao explicita

Para j=7:
[
R_{17}=v_1+\cdots+v_6,quad R_{47}=v_4+v_5+v_6.
]
Logo:
[
\lambda_{17}=\frac{[R_{17},v_7]}{[v_1,v_7]},
\quad
\alpha_{17}=\frac{[R_{17},v_1]}{[v_1,v_7]},
]
[
\gamma_{47}=\frac{[R_{47},v_7]}{[v_4,v_7]},
\quad
\beta_{47}=\frac{[R_{47},v_4]}{[v_4,v_7]}.
]

Para j=8:
[
R_{18}=v_1+\cdots+v_7,quad R_{48}=v_4+v_5+v_6+v_7.
]
Logo:
[
\lambda_{18}=\frac{[R_{18},v_8]}{[v_1,v_8]},
\quad
\alpha_{18}=\frac{[R_{18},v_1]}{[v_1,v_8]},
]
[
\gamma_{48}=\frac{[R_{48},v_8]}{[v_4,v_8]},
\quad
\beta_{48}=\frac{[R_{48},v_4]}{[v_4,v_8]}.
]

## 4. Auditoria da identidade assinada

Como (O=P_3+u_0v_4=t_0v_1), temos:
[
Y_j-X_j=(\gamma_{4j}-u_0)v_4-(\lambda_{1j}-t_0)v_1.
]
Por outro lado, pelas representacoes em Sj:
[
Y_j-X_j=(\beta_{4j}-\alpha_{1j})v_j.
]
Tomando determinante com v1:
[
-(\gamma_{4j}-u_0)[v_1,v_4]
=-(\beta_{4j}-\alpha_{1j})[v_1,v_j].
]
Portanto:
[
oxed{\beta_{4j}-\alpha_{1j}
=\frac{(\gamma_{4j}-u_0)[v_1,v_4]}{[v_1,v_j]}.}
]
A identidade assinada anterior esta correta, mas a definicao dos parametros deve ser explicitada como acima. Nao se deve escrever (X_j=\alpha_{1j}v_1): alpha e parametro em Sj; o parametro em S1 e lambda.

## 5. Resultado logico

A identidade fornece a ordem dos dois cruzamentos em Sj:
[
\operatorname{sgn}(\beta_{4j}-\alpha_{1j})
=-\operatorname{sgn}((\gamma_{4j}-u_0)[v_1,v_j]),
]
pois ([v_1,v_4]<0).

Entretanto, as condicoes (0<\lambda,\alpha,\gamma,\beta<1) sao quatro restricoes distintas. A identidade da diferenca nao substitui as cotas individuais e, isoladamente, nao elimina estrato algum.

## 6. Proximo passo

Substituir as expressoes explicitas em m,n,r,s e combinar as oito desigualdades de interioridade. Comecar por j=7, usando simultaneamente ((1,7)) e ((4,7)), antes de acoplar j=8.
