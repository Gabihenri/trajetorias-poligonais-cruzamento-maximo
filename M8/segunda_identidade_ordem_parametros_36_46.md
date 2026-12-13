# M8 — segunda identidade exata para os cruzamentos 35, 36 e 46

## 1. Contexto

Mantemos (u=v_3), (v=v_5), (w=v_6) e os parametros
[
a=1-s_{35}, b=t_{35}, c=1-s_{36},d=t_{36}, e=1-s_{46}, f=t_{46},
]
todos em (0,1). As tres incidencias proprias fornecem:
[
E=-au-bv,qquad E=-cu-v-dw,qquad eE+v+fw=0.
]
A independencia linear de (u,v) vale porque suas direcoes-limite sao distintas.

## 2. Duas expressoes para w

Substituindo a primeira expressao de E na terceira:
[
w=-\frac{ea}{f}u-\frac{1-eb}{f}v. 	ag{A}
]
Subtraindo as duas primeiras expressoes de E:
[
dw=-(c-a)u-(1-b)v,
]
portanto
[
w=-\frac{c-a}{d}u-\frac{1-b}{d}v. 	ag{B}
]
Como (u,v) sao linearmente independentes, os coeficientes em (A) e (B) coincidem.

## 3. Sistema de identidades

Obtemos simultaneamente:
[
\boxed{dea=f(c-a)} 	ag{I}
]
e
[
\boxed{d(1-eb)=f(1-b).} 	ag{II}
]
A primeira ja estava registrada. A segunda e nova.

Como (b,e\in(0,1)), temos (1-eb>1-b>0), logo:
[
\boxed{f>d.}
]
Equivalentemente,
[
\boxed{f-d=\frac{b(1-e)}{1-b}\,d>0.}
]
Assim, em toda configuracao do nucleo, o parametro (t_{46}) e estritamente maior que (t_{36}).

## 4. Consequencias assintoticas

Como (b,e\to0), a identidade (II) implica:
[
\frac fd=\frac{1-eb}{1-b}\longrightarrow1.
]
Portanto (f/d\to1), alem de (f>d) em cada membro da sequencia.

As duas identidades podem ser combinadas em:
[
c-a=\frac{dea}{f}
=\frac{ea(1-b)}{1-eb}.
]
Logo:
[
\boxed{\frac{c-a}{a}=\frac{e(1-b)}{1-eb}.}
]
Esta forma elimina (d,f) e mostra que a diferenca relativa entre (c) e (a) e determinada apenas por (b,e).

## 5. Auditoria logica

A deducao exige apenas:
- os tres cruzamentos proprios (35), (36), (46);
- (u,v) nao paralelos;
- parametros afins interiores.

Nao usa a condicao de pontos de cruzamento distintos nem os outros 18 pares. Nao e uma contradicao: (f>d) e compatível com (d,f\to1), e (c>a) e compatível com (a,c\to0).

## 6. Proxima direcao

A relacao (II) ordena duas coordenadas de cruzamento sobre (S_6). O passo seguinte e verificar se a condicao de cruzamento de (S_2\times S_6) ou (S_4\times S_8), junto com a nao concorrencia tripla, impõe uma ordem oposta para os mesmos pontos/parametros.
