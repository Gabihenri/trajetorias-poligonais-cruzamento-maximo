# M8 — positividade da coordenada u0 da intersecao dos suportes S1 e S4

## 1. Formula corrigida

No ramo p>0:
[
v_1=(p,-\lambda\rho X),\quad
v_2=(-X,\rho X),\quad
v_3=(1,0),\quad v_4=(-a,-b),
]
com a,b,rho,X,p>0 e lambda>1.

A intersecao O dos suportes de S1 e S4 e escrita
[
O=t_0v_1=P_3+u_0v_4.
]
Como
[
[v_1,P_3]=\rho X(p-\lambda X+\lambda),
\quad [v_1,v_4]=-pb-a\lambda\rho X,
]
temos
[
u_0=-\frac{[v_1,P_3]}{[v_1,v_4]}
=\frac{\rho X(p-\lambda X+\lambda)}
{pb+a\lambda\rho X}.
]

## 2. Positividade

A condicao do cruzamento proprio (1,3), na parametrizacao ja estabelecida, forneceu
[
p>\lambda(X-1).
]
Logo
[
p-\lambda X+\lambda=p-\lambda(X-1)>0.
]
O denominador (pb+a\lambda\rho X) e estritamente positivo. Portanto:
[
oxed{u_0>0.}
]

## 3. Consequencia para os pontos Y7,Y8

Com a correcao anterior:
[
y_7=\gamma_{47}-u_0,\qquad
y_8=\gamma_{48}-u_0,
]
e (0<\gamma_{47},\gamma_{48}<1).

Assim:
- se (u_0\ge1), entao (y_7<0) e (y_8<0);
- se (0<u_0<1), o sinal de cada yj depende de a respectiva gamma estar acima ou abaixo de u0.

Portanto a classificacao dos sinais reduz-se primeiro aos dois casos (u_0\ge1) e (0<u_0<1), e no segundo caso a comparacoes gamma47/u0 e gamma48/u0.

Nao se afirma ainda que um dos casos seja impossivel.

## 4. Expressao para o limiar u0=1

A igualdade (u_0=1) equivale a
[
\rho X(p-\lambda h)=pb,
\qquad h=X-1+a.
]
Logo:
- se (p\le\lambda h), entao (u_0<1) automaticamente;
- se (p>\lambda h), a comparacao exige
[
u_0\ge1\iff \rho\ge\frac{pb}{X(p-\lambda h)}.
]

A condicao (1,6) (V<0), quando (p>\lambda h), e automatica, portanto nao fornece a cota superior que eliminaria este subcaso. Outras incidencias devem ser usadas.

## 5. Proximo passo

Analisar se as desigualdades de (1,7),(1,8),(4,7),(4,8) impõem cotas para gamma47,gamma48 que, junto de u0, forcem sinais incompatíveis em algum estrato.
