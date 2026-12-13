# M8 — eliminacao do sinal de L e cota inferior no ramo p<0

## 1. Dados e desigualdades

Mantemos
[
q=-\lambda\rho X,\quad \lambda>1,\quad X,\rho,a,b>0,
]
e
[
L=pb+\lambda\rho Xa,quad
T=\rho X[p+\lambda(1-X)].
]
Do cruzamento proprio (1,3):
[
p>\lambda(X-1).
]
Do cruzamento proprio (1,4), em particular:
[
TL>0.
]

## 2. Sinal de T

Como
[
p>\lambda(X-1),
]
temos
[
p+\lambda(1-X)>0.
]
Como ρX>0:
[
oxed{T>0.}
]
A condicao (TL>0) implica, portanto:
[
oxed{L>0.}
]
Isto elimina a ambiguidade de sinal do denominador de (1,4), em ambos os ramos de p. Consequentemente, as quatro condicoes do cruzamento (1,4) reduzem-se a
[
oxed{N>0,quad L-N>0,quad T>0,quad L-T>0.}
]

## 3. Ramo p>0

Aqui
[
L=pb+\lambda\rho Xa>0
]
ja era automatico. A condicao (L>0) nao acrescenta restricao. As demais condicoes sao:
[
b(p+1-X)+a\rho X(\lambda-1)>0,
]
[
b(X-1)+a\rho X>0,
]
[
pb+\rho X[\lambda(a+X-1)-p]>0.
]
A segunda pode ser escrita
[
X>\frac{b}{b+a\rho}
]
e deve ser combinada com a condicao previa (X>1-a). Nao ha contradicao imediata.

## 4. Ramo p<0

Escreva (h=1-a-X>0). A classificacao anterior fornece
[
p<-h<0,qquad p>\lambda(X-1).
]
Como (L>0):
[
pb+\lambda\rho Xa>0
quad\Longrightarrowquad
\boxed{
\rho>\frac{|p|b}{\lambda Xa}
>\frac{b(1-a-X)}{\lambda Xa}.
}
]
Esta e uma cota inferior genuina para ρ no ramo (p<0).

Por outro lado, de (2,4)/(2,5):
[
\rho<\frac{b}{1-a}.
]
Combinando:
[
\frac{b(1-a-X)}{\lambda Xa}
<\rho<\frac b{1-a}.
]
Cancelando b>0, uma condicao necessaria para o ramo e
[
\boxed{
(1-a)(1-a-X)<\lambda Xa.
}
]
A desigualdade pode ser satisfeita para X suficientemente proximo de (1-a); portanto nao elimina o ramo inteiro.

## 5. Conclusao

Resultado estrutural novo: o sinal do denominador de (1,4) nao e livre. A propria incidencia (1,3) garante T>0, e a condicao (TL>0) forca L>0.

No ramo (p<0), isso produz uma cota inferior para ρ e uma condicao necessaria explicita. Ainda nao ha contradicao, pois a condicao necessaria pode ser satisfeita perto de (X=1-a).

No ramo (p>0), L>0 e automatico e a cota inferior nao aparece por este argumento.

## 6. Proximo passo

No ramo (p<0), combinar a nova cota inferior com (L-N>0), (L-T>0) e com as restricoes centrais sobre a,b,A,B. No ramo (p>0), usar (N>0) e (L-T>0) para obter limites independentes.
