# M8 — simplificacao das condicoes de existencia dos intervalos delta por ramo

## 1. Variaveis

No ramo (p>0), temos
[
h=X-1+a>0,quad p>h,quad
\ell=L/p>0.
]
Para os dois ramos do ultimo segmento:
[
E=kA+B-m|k-t|,quad H=E+ak+b-1,quad 0<H<k.
]
Defina
[
Q=1-a-A+\varepsilon m,quad \delta=k-\rhoin(0,k).
]
A condicao do intervalo de delta exige:
- epsilon=+: ((k-H)/X<k) e (T_+<k);
- epsilon=-: (H/q<k) e ((k-H)/X<k), com (q=-Q=a+A+m-1>0).

## 2. Ramo epsilon=+1

Aqui (t<k), (m>A), (Q=1-a-A+m), e
[
X-Q=h+A-m,quad 1-Q=a+A-m.
]

A condicao ((k-H)/X<k) equivale a (kX+H-k>0). Substituindo H:
[
oxed{k(h+A)+B+b-1-m(k-t)>0.}	ag{P1}
]

A condicao (T_+<k), isto e,
[
H+\ell(X-Q)>k(1-Q),
]
simplifica exatamente para
[
oxed{B+b-1+mt+\ell(h+A-m)>0.}	ag{P2}
]

Como (B=(1-b)/d), com (0<d<1), temos (B+b-1=(1-b)(1-d)/d>0). Portanto:
- se (mle h+A), (P2) e automaticamente satisfeita;
- se (m>h+A), (P2) equivale a
[
\boxed{\ell(m-h-A)<B+b-1+mt.}
]
A condicao (P1) tambem pode ser escrita
[
m(k-t)<k(h+A)+B+b-1.
]
Nenhuma contradicao segue de (m>A) e (t<k) apenas.

## 3. Ramo epsilon=-1

Aqui (t>k), (Q=1-a-A-m=-q), (q=a+A+m-1>0), e
[
X+q=h+A+m,quad X+1+q=h+1+A+m.
]

A condicao (H/q<k) equivale a (H<kq). Simplificando:
[
oxed{mt>B+b+k-1.}	ag{N1}
]

A condicao ((k-H)/X<k) equivale a (kX+H-k>0), isto e,
[
oxed{k(h+A)+B+b-1-m(t-k)>0.}	ag{N2}
]

Finalmente, a comparacao (H/q<T_-) (a cota inferior de D2 abaixo da cota superior de D1) e
[
rac{HX}{q}+\ell(X+q)<k(X+1+q)-H.
]
Usando (q=a+A+m-1) e a expressao de H, o lado direito simplifica para (kX+mt+1-B-b). Assim:
[
oxed{
rac{HX}{a+A+m-1}+\ell(h+A+m)
<
kX+mt+1-B-b.
}	ag{N3}
]

As condicoes (N1)-(N3) sao necessarias para o intervalo negativo ser nao vazio. N1 e uma restricao nova forte: o produto (mt) precisa superar (B+b+k-1).

## 4. Leitura comparativa

- Ramo positivo: requer (m(k-t)) limitado superiormente por (P1); se m excede (h+A), tambem requer controle de (\ell(m-h-A)). A condicao (m>A) nao basta para decidir.
- Ramo negativo: requer simultaneamente (mt>B+b+k-1) e (m(t-k)) limitado superiormente por (N2). N3 controla ainda a cota inferior de delta contra a superior de D1.

A combinacao N1-N2 pode ser explorada eliminando m:
[
m>rac{B+b+k-1}{t},qquad
m<rac{k(h+A)+B+b-1}{t-k}.
]
Como (t>k), a faixa exige
[
rac{B+b+k-1}{t}
<
rac{k(h+A)+B+b-1}{t-k}.
]
Essa comparacao e equivalente a
[
oxed{
(B+b+k-1)(t-k)
<
t,[k(h+A)+B+b-1].
}
]
Nao simplificar para contradicao sem considerar que todos os termos sao positivos e t,k podem variar. N3 ainda precisa ser imposta.

## 5. Estado

Estas sao reducoes algébricas exatas das condicoes de nao vacuidade dos intervalos de delta. Nao demonstram viabilidade global nem eliminam os ramos. A proxima etapa e combinar N1-N3 no ramo negativo e P1-P2 no positivo com as restricoes centrais de (a,b,A,B,d,e,f), sem substituir (B) por 1: (B=(1-b)/d) e estritamente maior que (1-b), mas nao necessariamente igual a 1.
