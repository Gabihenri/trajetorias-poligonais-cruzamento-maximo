# M8 — recalculo de gamma48 e beta48 para orientacoes opostas de S7 e S8

## Motivacao

As formulas anteriores de gamma48 e beta48 para
[
v_7=(m,-tm),\quad v_8=(r,-kr)
]
nao podem ser transportadas diretamente para os ramos de orientacoes opostas. Recalculamos os parametros para
[
v_7=\varepsilon m(1,-t),\quad
v_8=-\varepsilon r(1,-k),
]
com (\varepsilon=\pm1) e (a,b,A,B,m,t,k,r>0).

## 1. Denominador e numerador de gamma48

Temos
[
v_4=(-a,-b),\quad
P_7-P_3=v_4+v_5+v_6+v_7
=(-a-A+\varepsilon m,1-b-B-\varepsilon tm).
]
O denominador:
[
D_{48}=[v_4,v_8]=-\varepsilon r(ak+b).
]
O numerador:
[
G_{48}=[P_7-P_3,v_8]
=\varepsilon r[1-b-B-k(a+A)+\varepsilon m(k-t)].
]
Logo:
[
\boxed{
\gamma_{48}
=\frac{k(a+A)+b+B-1-\varepsilon m(k-t)}{ak+b}.
}
]
Definindo
[
E=kA+B- m|k-t|,
]
e observando que nos ramos sobreviventes (\varepsilon(k-t)=|k-t|), obtemos:
[
\boxed{\gamma_{48}=\frac{E+ak+b-1}{ak+b}.}
]
Assim:
[
0<\gamma_{48}<1
\iff
\boxed{0<E+ak+b-1<ak+b.}
]
Em particular:
[
\boxed{1-ak-b<E<1.}
]

## 2. Numerador e denominador de beta48

Para o parametro de interseccao de S8 medido em S8:
[
D_{48}^{(\beta)}=[v_4,v_8]=-\varepsilon r(ak+b).
]
O numerador correspondente e
[
K_{48}^{(\mathrm{opp})}=[P_7-P_3,v_4]
]
com a convencao equivalente a beta no segmento S8. Calculando:
[
K_{48}^{(\mathrm{opp})}
=\varepsilon\,[a+bA-aB-\varepsilon m(at+b)].
]
Portanto:
[
\boxed{
\beta_{48}
=\frac{a+bA-aB-\varepsilon m(at+b)}{r(ak+b)}.
}
]
A condicao (0<\beta_{48}<1) equivale a:
[
\boxed{
0<a+bA-aB-\varepsilon m(at+b)<r(ak+b).
}
]
Logo, a positividade exige:
- ramo (\varepsilon=+1): (a+bA-aB>m(at+b));
- ramo (\varepsilon=-1): (a+bA-aB+m(at+b)>0).

## 3. Relacao com o teste de S3

No teste de S3, definimos
[
H=E+ak+b-1.
]
As condicoes obtidas para S3 eram:
[
0<H<k.
]
Agora (0<\gamma_{48}<1) fornece:
[
0<H<ak+b.
]
Portanto, combinando ambos:
[
\boxed{0<H<\min\{k,ak+b\}.}
]
A condicao inferior (H>0) ja e comum aos dois testes; a nova informacao e a cota superior (H<ak+b). Comparando com (H<k), a mais forte depende de (ak+b) em relacao a k.

## 4. Correcoes e alcance

Este recálculo substitui, para os ramos opostos, o uso das formulas de gamma48/beta48 deduzidas para orientacoes concordantes. Nao altera as formulas de gamma47/beta47, que dependem de v7 e permanecem calculadas com a nova orientacao quando os sinais de denominadores sao tratados explicitamente.

A faixa (1-ak-b<E<1) e coerente com a faixa ja derivada de gamma48 no caso oposto; ela nao e uma contradicao. O passo seguinte e combinar a positividade de beta48 com o sinal de K47 e as condicoes (0<\beta_{47}<1), separando (\varepsilon=+1) e (\varepsilon=-1).
