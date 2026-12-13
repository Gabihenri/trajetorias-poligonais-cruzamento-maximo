# M8 — intervalos exatos para delta a partir de D1, D2 e do teste de S2

## 1. Identidades comuns

Defina
[
Q=1-a-A+\varepsilon m,quad \delta=k-\rho>0,quad \ell=L/p>0.
]
Como
[
A+a-\varepsilon m=1-Q,
]
as identidades anteriores assumem a forma
[
\boxed{D_2/X=H+\delta Q},
]
[
\boxed{D_1/p=k(X+1-Q)-D_2/X+(\delta+\ell)(Q-X)}.
]
O teste de semirreta de S2 exige
[
\boxed{X\delta>k-H}.
]
Os sinais exigidos são (\varepsilon D_2>0) e (-\varepsilon D_1>0).

## 2. Ramo epsilon=-1

Aqui (Q=1-a-A-m<0). A condição (D_2<0) equivale a
[
H+\delta Q<0
iff
\boxed{\delta>H/(-Q)}.
]
Com o teste de S2:
[
\boxed{
\delta>
\max\left\{\frac{H}{-Q},\frac{k-H}{X}\right\}.
}
]
Por outro lado, (D_1>0) e a identidade acoplada dão
[
k(X+1-Q)-H-\delta X-\ell(X-Q)>0,
]
isto e,
[
\boxed{
\delta<
\frac{k(X+1-Q)-H-\ell(X-Q)}{X}.
}
]
Assim, uma condicao necessaria e suficiente para os tres testes escalares (sinais de D1,D2 e cruzamento de S2) e a nao vacuidade do intervalo
[
oxed{
\max\left\{\frac{H}{-Q},\frac{k-H}{X}\right\}
<
\frac{k(X+1-Q)-H-\ell(X-Q)}{X}.
}
]
Esta forma deve ser mantida sem descartar (ell(X-Q)).

Duas comparacoes parciais:
- Comparar ((k-H)/X) com o limite superior elimina H e exige
[
k-H<k(X+1-Q)-H-\ell(X-Q)
iff
\boxed{(X-Q)(k-\ell)>0}.
]
Como (X>0,Q<0), temos (X-Q>0). Logo essa comparacao equivale a (k>\ell=L/p), que e compativel com (L/p\to0).
- Comparar (H/(-Q)) com o limite superior produz
[
\boxed{
\frac{H X}{-Q}+\ell(X-Q)<k(X+1-Q)-H.
}
]
Ainda nao ha contradicao geral; essa e a desigualdade central remanescente no ramo negativo.

## 3. Ramo epsilon=+1

Aqui (Q=1-a-A+m>0), e (D_2>0) e automatico pois (H,\delta,Q>0). O teste de S2 fornece
[
\delta>(k-H)/X.
]
A condicao (D_1<0) equivale a
[
k(X+1-Q)-H-\delta X-\ell(X-Q)<0,
]
ou
[
\boxed{
\delta>
\frac{k(X+1-Q)-H-\ell(X-Q)}{X}.
}
]
Portanto, os testes de D1,D2,S2 neste ramo reduzem-se a
[
\boxed{
\delta>
\max\left\{
\frac{k-H}{X},
\frac{k(X+1-Q)-H-\ell(X-Q)}{X}
\right\}.
}
]
Nao existe limite superior para delta vindo desses tres testes. E preciso combinar com (\delta<k) (pois (\rho>0)) e com os demais cruzamentos.

## 4. Conclusao

A reducao mostra uma assimetria:
- epsilon=+1: os tres testes produzem cotas inferiores para delta;
- epsilon=-1: D2 produz cota inferior e D1 produz cota superior.

No ramo negativo, a comparacao com a cota de S2 reduz-se a (L/p<k), ja compatível com o regime limite. A obstrucao potencial esta na comparacao da cota (H/(-Q)) com o limite superior de D1. Ainda nao se provou que essa desigualdade falha.

## 5. Proximo passo

Combinar a desigualdade
[
\frac{H X}{-Q}+\frac Lp(X-Q)<k(X+1-Q)-H
]
com as cotas centrais e os cruzamentos (1,4), (1,5), (1,6), (2,4), (2,5), (2,6). Para o ramo positivo, usar (\delta<k) e testar se a cota inferior de D1 pode caber abaixo de k.
