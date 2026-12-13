# M8 — eliminacao rigorosa do ramo p<0 por L-N

## 1. Contexto

No ramo (p<0), escrevemos
[
P=-p>0,qquad h=1-a-X>0.
]
Logo
[
1-X=a+h,qquad 1-a=X+h.
]
Do cruzamento proprio (1,4), ja sabemos (L>0), e as condicoes (0<s_{14}<1) implicam, em particular,
[
L-N>0.
]
A fatoracao exata previamente obtida e
[
L-N=b(X-1)+a\rho X.
]

Do sistema dos cruzamentos (2,4)/(2,5), temos a cota superior
[
0<\rho<\frac{b}{1-a}=\frac{b}{X+h}.
]

## 2. Cota inferior imposta por L-N

Como (X-1=-(a+h)), a condicao (L-N>0) equivale a
[
-b(a+h)+a\rho X>0,
]
portanto
[
oxed{
\rho>\frac{b(a+h)}{aX}.
}
]
Todos os denominadores sao positivos, pois (a,b,X>0).

## 3. Contradicao com a cota superior

As duas cotas exigiriam
[
\frac{b(a+h)}{aX}<\rho<\frac{b}{X+h}.
]
Como (a,b,X,X+h>0), a existencia de tal ρ exigiria
[
(a+h)(X+h)<aX.
]
Mas
[
(a+h)(X+h)-aX=ah+Xh+h^2
=h(a+X+h)>0,
]
pois (h>0) e (a,X>0).

Logo a desigualdade necessaria e impossivel.

Assim:
[
oxed{p<0\quad\text{e impossivel}.}
]

## 4. Alcance logico

A eliminacao usa apenas:
1. o ramo (p<0), que pela combinacao de (1,3) e (1,5) implica (h=1-a-X>0);
2. a condicao (L-N>0) do cruzamento proprio (1,4);
3. a cota superior ρ<b/(1-a) derivada dos cruzamentos (2,4)/(2,5).

Nao depende das condicoes (L-T>0), (N>0), nem de aproximações assintoticas. Portanto substitui e fortalece a reducao quantitativa anterior do ramo negativo.

O ramo (p>0) permanece aberto. Esta conclusao nao elimina o estrato completo M8 e nao prova (A_8<\sqrt2/2).

## 5. Proximo passo

Concentrar a analise no ramo (p>0), usando (L-N>0) e (N>0) com (X>1-a), e depois incorporar as condicoes de (S_1\times S_6) e os cruzamentos restantes.
