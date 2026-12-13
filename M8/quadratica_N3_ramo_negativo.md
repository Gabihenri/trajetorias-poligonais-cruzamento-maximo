# M8 — forma quadratica exata da condicao N3 no ramo epsilon=-1

## 1. Substituicao

No ramo negativo, ponha
[
r=t-k>0,quad S=a+A,quad q=S+m-1>0,quad C=B+b-1>0.
]
As identidades sao
[
H=kS+C-mr,qquad X=h+1-a.
]
A condicao N3' e
[
F:=q(kX+mt-C)-HX-\ell q(h+A+m)>0.
]
Substituindo (m=q-S+1), obtemos
[
oxed{F(q)=(t-\ell)q^2+\beta q-X[t(A+a-1)+C+k],}
]
com
[
oxed{\beta=t(X-A-a+1)-C+\ell(a-h-1).}
]
Equivalentemente, (eta=t(h+2-2a-A)-C-\ell(h+1-a)).

## 2. Sinais

- (t-\ell>0) eventualmente, pois (t\to1) e (\ell\to0).
- O sinal de (eta) nao esta determinado.
- O termo constante (-X[t(A+a-1)+C+k]) tambem nao tem sinal determinado apenas por (C>0).

Se o termo constante for negativo, F tem exatamente uma raiz positiva e F>0 acima dela. Se for positivo, o sinal depende do discriminante e de (eta). Portanto nao se pode afirmar monotonicidade global.

## 3. Intervalo imposto por N1 e N2

[
m>(C+k)/t,qquad m<[k(h+A)+C]/(t-k).
]
Em q:
[
oxed{S-1+(C+k)/t<q<S-1+[k(h+A)+C]/(t-k).}
]
A condicao N3 e (F(q)>0) dentro desse intervalo.

## 4. Discriminante correto

Com (u=t-\ell>0) e (c=-X[t(A+a-1)+C+k]), o discriminante e
[
oxed{\Delta=\beta^2-4uc
=\beta^2+4(t-\ell)X[t(A+a-1)+C+k].}
]
A expressao expandida e valida mesmo quando o termo entre colchetes e negativo; nesse caso o segundo termo do discriminante e negativo.

## 5. Proximo passo

Estudar o sinal de (t(A+a-1)+C+k) sob as condicoes N12, N1, N2 e as restricoes centrais. Em seguida, intersectar explicitamente (F(q)>0) com o intervalo de q. Nao ha eliminacao global nesta etapa.
