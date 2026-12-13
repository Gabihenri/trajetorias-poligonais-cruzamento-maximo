# M8 — Caso B: formulação vetorial exata das três incidências no retorno

## Objetivo

Substituir os sinais geométricos informais por condições determinantes exatas para:
[
S_3\times S_5,\qquad S_3\times S_6,\qquad S_4\times S_6.
]
As condições abaixo são necessárias para cruzamentos próprios; ainda não produzem, isoladamente, uma contradição.

## Notação local

Para cada trajetória finita, ponha:
[
A=P_3,\quad B=P_4,\quad C=P_5,\quad D=P_6,
]
[
u=P_3-P_2,\quad e=B-A,\quad v=C-B,\quad w=D-C.
]
O segmento S3 tem suporte A+tu; S4 tem suporte A+te; S5 tem extremos B,C; S6 tem extremos C,D.

Escreva [x,y] para o determinante orientado em R².

## Cruzamento S3×S5

Os extremos B,C devem estar em lados opostos da reta A+Ru:
[
\boxed{[u,e]\,[u,e+v]<0.}	ag{I}
]

## Cruzamento S3×S6

Os extremos C,D devem estar em lados opostos:
[
\boxed{[u,e+v]\,[u,e+v+w]<0.}	ag{II}
]

Multiplicando (I) e (II):
[
\boxed{[u,e]\,[u,e+v+w]>0.}	ag{III}
]
Logo, B e D estão no mesmo semiplano da reta S3 e C no semiplano oposto.

## Cruzamento S4×S6

Os extremos C,D devem estar em lados opostos da reta A+Re:
[
\boxed{[e,v]\,[e,v+w]<0.}	ag{IV}
]

Essas são condições necessárias de separação. Para equivalerem a cruzamento próprio dos segmentos, ainda é preciso impor que os parâmetros de interseção em ambas as retas estejam estritamente entre 0 e 1.

## Forma expandida

Defina:
[
\Delta=[u,e],\quad m=[u,v],\quad n=[u,w],
]
[
\Gamma=[e,v],\quad \Omega=[e,w].
]
Então (I)–(IV) tornam-se:
[
\Delta(\Delta+m)<0,
]
[
(\Delta+m)(\Delta+m+n)<0,
]
[
\Gamma(\Gamma+\Omega)<0.
]
As duas primeiras implicam:
[
\Delta(\Delta+m+n)>0.
]
Em particular, m tem sinal oposto a Δ e m+n tem o mesmo sinal que Δ. A terceira exige que Γ e Γ+Ω tenham sinais opostos.

## Relação com a configuração-limite

No retorno central, u e e tendem a direções projetivas iguais, mas orientações opostas; v e w também tendem a direções projetivas iguais, com orientações opostas. Assim:
[
[u,e]\to0,\quad [e,v]\to\text{valor não nulo em geral},\quad
[u,v]\to\text{valor não nulo em geral}.
]
A condição (I) força [u,e] e [u,e+v] a terem sinais opostos. Isso determina de que lado da reta S3 o vértice B deve estar em relação ao segmento S5, mas não determina a escala de [u,e] em comparação com [u,v].

## Conclusão rigorosa

As quatro desigualdades acima são necessárias e compatíveis em nível de sinais abstratos. Não se deve declarar contradição sem incluir:
1. os parâmetros de interseção em (0,1) nos três pares;
2. a geometria de S4×S6;
3. as incidências adicionais envolvendo S7 e S8;
4. as escalas de aproximação dos determinantes que tendem a zero.

Este documento substitui qualquer tentativa de inferir impossibilidade apenas das três condições de lado.
