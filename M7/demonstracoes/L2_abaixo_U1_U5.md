# Comparações de L2 com U1 e U5 — M=7

## Contexto

Considere
[
L_2=\frac{a(v-q)+h(r-v)}{r-q},\quad
U_1=\frac{bv}{s},\quad
U_5=\frac vp,
]
com (0<p<1<q<r<s<v). As condições já demonstradas incluem
[
W=a(q-s)+b(r-q)+h(s-r)>0 quad (\mathrm{C4:456}),
]
[
hr-aq>0 quad (\mathrm{C1:145}),
]
[
h(r-p)-a(q-p)-(r-q)>0 quad (\mathrm{C2:245}).
]

Todos os denominadores usados abaixo são positivos.

## 1. Prova de L2 < U1

O numerador de (U_1-L_2), após multiplicação pelo denominador positivo (s(r-q)), é
[
N_{21}=aqs-asv-bqv+brv-hrs+hsv.
]
A identidade exata
[
N_{21}=vW+(v-s)(hr-aq)
]
mostra que (N_{21}>0), pois (v>0), (W>0), (v-s>0) e (hr-aq>0). Portanto
[
\boxed{L_2<U_1}.
]

## 2. Prova de L2 < U5

O numerador de (U_5-L_2), após multiplicação pelo denominador positivo (p(r-q)), é
[
N_{25}=apq-apv-hpr+hpv-qv+rv.
]
Reescrevendo,
[
N_{25}=p(aq-hr)+v[(r-q)+p(h-a)].
]
A condição C2:245 equivale a
[
(r-q)+p(h-a)<hr-aq.
]
Como (hr-aq>0) pela C1:145, segue que
[
N_{25}<p(aq-hr)+v(hr-aq)
=(v-p)(hr-aq)>0.
]
Logo
[
\boxed{L_2<U_5}.
]

## Estado atualizado

As comparações automáticas já demonstradas para L2 são
[
L_2<U_1,quad L_2<U_4,quad L_2<U_5,quad L_2<U_6,quad L_2<U_7.
]
Permanecem para auditoria:
[
\boxed{L_2<U_2,\qquad L_2<U_3.}
]
Não se afirma ainda que estas duas últimas sejam automáticas ou impossíveis; exigem demonstração ou contraexemplo admissível.
