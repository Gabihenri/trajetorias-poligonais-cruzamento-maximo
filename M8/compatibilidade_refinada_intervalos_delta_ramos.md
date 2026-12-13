# M8 — compatibilidade refinada dos intervalos delta nos ramos opostos

## 1. Notacao comum

Defina
[
C=B+b-1=rac{(1-b)(1-d)}d>0,
quad h=X-1+a>0,
quad \ell=L/p>0.
]
No regime quase otimo, (t,k\to1) e (\ell\to0), portanto eventualmente (\ell<t) e (\ell<k).

## 2. Ramo epsilon=+1: P2 torna-se automatica

As condicoes eram
[
P1:quad m(k-t)<k(h+A)+C,
]
[
P2:quad C+mt+\ell(h+A-m)>0.
]
Se (m\le h+A), P2 e imediata, pois todos os termos sao positivos.
Se (m>h+A), entao
[
C+mt-\ell(m-h-A)
=C+mt-\ell(m-h-A)
>C+(t-\ell)m>0
]
quando (\ell<t). Logo P2 e automaticamente satisfeita no regime quase otimo.
Assim, entre as duas condicoes de nao vacuidade, a restricao efetiva e P1. A faixa de delta fica nao vazia se, alem de (P1),
[
X>(k-H)/k,
]
que e exatamente a forma anterior de P1 apos substituicao das variaveis centrais? Deve-se manter ambas as expressões equivalentes e nao contá-las como restrições independentes.

## 3. Ramo epsilon=-1: comparacao exata das cotas inferiores

Aqui (r=t-k>0), (q=a+A+m-1>0), e
[
H=k(a+A)+C-mr.
]
N1 e N2:
[
mt>C+k,qquad mr<k(h+A)+C.
]
A diferenca entre os limites superior e inferior para m e
[
rac{k(h+A)+C}{r}-rac{C+k}{t}
=
rac{k,[t(h+A-1)+C+k]}{t(t-k)}.
]
Portanto a faixa de m e nao vazia exatamente quando
[
oxed{t(h+A-1)+C+k>0.}	ag{N12}
]
Esta condicao e necessaria e suficiente para compatibilidade de N1 e N2 isoladamente. Nao incorpora N3 nem as demais incidencias.

## 4. Reescrita de N3

A condicao restante e
[
rac{HX}{q}+\ell(h+A+m)<kX+mt-C.
]
Por N1, (mt-C>k), logo o lado direito e maior que (k(X+1)). Isso nao basta para concluir N3, pois (q) pode ser pequeno e (HX/q) pode ser grande.

Uma forma equivalente, multiplicando por (q>0), e
[
oxed{
HX+\ell q(h+A+m)<q(kX+mt-C).
}	ag{N3'}
]
Essa forma polinomial/racional e mais adequada para eliminar m e comparar com N1/N2. Nao dividir por q sem registrar (q>0).

## 5. Consequencia para o ramo positivo

Como (\ell<t) eventualmente, P2 nao restringe o ramo positivo. Resta P1:
[
m(k-t)<k(h+A)+C.
]
Como (k-t\to0), essa cota nao limita m uniformemente sem controle da taxa relativa entre m e (1/(k-t)).

## 6. Conclusao

A analise dos intervalos delta reduz-se:
- epsilon=+: P1 e a condicao efetiva entre P1/P2;
- epsilon=-: N12, N3' e a compatibilidade do intervalo com (0<\delta<k).

Ainda nao ha eliminacao global. O proximo alvo e combinar N3' com (H=k(a+A)+C-m(t-k)), (q=a+A+m-1), e as cotas N1/N2. A expressao multiplicada por q evita denominadores e permite uma analise polinomial rigorosa.
