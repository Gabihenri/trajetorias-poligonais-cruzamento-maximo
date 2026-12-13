# M8 — comparacao do limiar rho0 com as cotas de (2,5) e (1,5)

## 1. Limiar de sinal

Foi estabelecido:
[
\rho_0=\frac{(1-b)(1-d)}{dX}>0,
\quad C_y<0\iff\rho<\rho_0.
]
As condicoes corrigidas de (2,5) dao:
[
0<\rho<\frac b{1-a}.
]
A comparacao e:
[
\rho_0<\frac b{1-a}
\iff (1-a)(1-b)(1-d)<bdX.
]
Sem outra relacao, o sinal dessa diferenca nao e fixado.

## 2. Cota adicional de (1,5) quando H<0

No ramo p>0, (h=X-1+a>0), e
[
H=1-\frac{\lambda h}{p}.
]
Se (p<\lambda h), a condicao (t_{15}>0) fornece:
[
\rho<\rho_{15}:=
\frac{(1-b)p}{X(\lambda h-p)}.
]
Comparando com rho0:
[
\rho_0<\rho_{15}
\iff
\frac{1-d}{d}<\frac p{\lambda h-p}
\iff
\boxed{p>(1-d)\lambda h.}
]
Portanto:

- Se (p\le(1-d)\lambda h), entao (ho_{15}\le\rho_0); toda solucao que satisfaz (1,5) tem (\rho<\rho_0), logo (C_y<0) (a igualdade dos limites ainda produz rho estritamente menor).
- Se ((1-d)\lambda h<p<\lambda h), entao (ho_{15}>\rho_0); a cota de (1,5) nao elimina o regime (C_y>0), embora tambem nao o prove viavel.
- Se (p\ge\lambda h), (H\ge0), e (t_{15}>0) nao fornece essa cota superior de rho; a comparacao com rho0 permanece em aberto.

## 3. Combinacao das cotas

Defina
[
\rho_{\max}=
\min\left(\frac b{1-a},\rho_{15}\right)
]
quando (p<\lambda h). Se (\rho_{\max}\le\rho_0), entao o estrato (C_y\ge0) e eliminado para aqueles parametros centrais. Se (\rho_{\max}>\rho_0), o estrato positivo permanece apenas possivel, nao provado.

Quando (p\ge\lambda h), usar apenas (b/(1-a)) e quaisquer outras cotas superiores independentes ja demonstradas.

## 4. Estado logico

A comparacao com (1,5) fornece um criterio adicional exato, em termos de p,d,lambda,h. Nao ha eliminacao universal: o ramo intermediario ( (1-d)\lambda h<p<\lambda h) pode deixar uma faixa acima de rho0.

O proximo passo e combinar a cota de (1,6), quando ativa,
[
\rho<
\frac{p(1-b)(1-d)}
{dX[p-\lambda(h+A)]},
quad p>\lambda(h+A),
]
com rho0. Como (A>0), a condicao de ativacao e mais forte que (p>\lambda h); nesse caso comparar as duas cotas diretamente.
