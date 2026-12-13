# M8 — fechamento dos intervalos de delta com 0<delta<k

## 1. Identidades de partida

Defina
[
Q=1-a-A+\varepsilon m,\quad \delta=k-\rho,\quad \ell=L/p>0.
]
Temos
[
D_2/X=H+\delta Q,
]
[
D_1/p=k(X+1-Q)-H-X\delta-\ell(X-Q).
]
O domínio (ho>0) acrescenta
[
oxed{0<\delta<k}.
]
O cruzamento de S2 exige (X\delta>k-H).

## 2. Ramo epsilon=+1

Aqui (Q=1-a-A+m>0), e (D_2>0) e automatico porque (H>0), (delta>0), (Q>0).

A condicao (D_1<0) equivale a
[
\delta>T_+:=\frac{k(X+1-Q)-H-\ell(X-Q)}X.
]
Com o teste S2, a faixa exata dos tres testes e
[
oxed{\max\{0,(k-H)/X,T_+\}<\delta<k.}
]
Como (H<k), a cota ((k-H)/X) e positiva. A nao vacuidade exige em particular
[
T_+<k
iff
oxed{H+\ell(X-Q)>k(1-Q).}
]
Esta e uma nova condicao necessaria para o ramo positivo.
Se (X\le Q), o termo (\ell(X-Q)) e nao positivo, e portanto
[
H>k(1-Q)
]
e necessario (com desigualdade estrita, ou ainda mais forte quando (X<Q)). Se (X>Q), o termo corretivo e positivo e pode facilitar a condicao.

## 3. Ramo epsilon=-1

Aqui (Q=1-a-A-m<0). Escreva (q=-Q=a+A+m-1>0).

A condicao (D_2<0) exige
[
\delta>H/q.
]
A condicao de S2 exige (\delta>(k-H)/X), e D1>0 exige (\delta<T_-), onde
[
T_-:=\frac{k(X+1+q)-H-\ell(X+q)}X.
]
Logo a faixa exata e
[
oxed{
\max\left\{\frac Hq,\frac{k-H}X\right\}
<\delta<\min\{k,T_-\}.
}
]
A compatibilidade da primeira cota com (k) exige
[
oxed{H<kq=k(a+A+m-1),}
]
que recupera a condicao anterior derivada de D2 e (\delta<k).
A compatibilidade da cota de S2 com k exige (X>(k-H)/k).
A compatibilidade (T_->k) nao e necessaria: basta (T_-) superar a cota inferior. A condicao exata permanece a interseccao dos intervalos acima.

## 4. Comparacao direta no ramo negativo

Comparar (H/q) com (T_-) fornece
[
\frac Hq<T_-
iff
\boxed{\frac{HX}{q}+\ell(X+q)<k(X+1+q)-H.}
]
Esta desigualdade e a obstrucao escalar remanescente ja identificada, agora inserida no intervalo completo com (\delta<k).

Comparar ((k-H)/X) com (T_-) equivale a
[
\boxed{\ell<k},
]
pois (X+q>0). Isso e compativel com (\ell=L/p\to0).

## 5. Conclusao auditavel

A reducao completa para os tres testes S1, S2 e D2 e:
- epsilon=+1: (max{(k-H)/X,T_+}<k);
- epsilon=-1: (max{H/q,(k-H)/X}<min{k,T_-}).

Nenhuma dessas condicoes foi demonstrada contraditoria com as hipoteses centrais. Tambem nao sao suficientes para a existencia de uma trajetoria M8: os demais cruzamentos e as exclusoes de concorrencia continuam obrigatorios.

## 6. Proximo passo

Usar as condicoes exatas de (S_1\times S_4), (S_1\times S_5), (S_1\times S_6), (S_2\times S_4), (S_2\times S_5), (S_2\times S_6) para limitar (X,Q,H,\ell). Em particular, procurar uma cota para (X-Q) ou para (\ell(X-Q)); a simples convergencia (\ell\to0) nao basta.
