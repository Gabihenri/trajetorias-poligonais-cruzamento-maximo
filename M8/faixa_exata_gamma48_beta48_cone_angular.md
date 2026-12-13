# M8 — faixa exata de viabilidade do cruzamento (4,8) no cone angular

## Parametrizacao

No ramo angular:
[
v_7=(m,-tm),\qquad v_8=(r,-kr),\qquad m,r,t,k>0,
]
com (t,k\to1). Mantemos (m,r) como comprimentos reais, sem normalizacao individual.

Temos:
[
D_{48}=r(b+ak)>0.
]
Os numeradores de gamma48 e beta48 sao:
[
G_{48}=r\left[k(a+A-m)+b+B-1+tm\right],
]
[
K_{48}=a+bA-aB-m(at+b).
]

## Faixa exata de gamma48

A condicao (0<\gamma_{48}=G_{48}/D_{48}<1) equivale a:
[
0<k(a+A-m)+b+B-1+tm<b+ak.
]
Reorganizando os dois lados:
[
\boxed{
kA+B-1<m(k-t)<k(a+A)+b+B-1.
}
]
A largura do intervalo e exatamente:
[
[k(a+A)+b+B-1] - [kA+B-1]=ka+b>0.
]
Portanto a faixa nao e vazia por razao puramente algebrica; sua compatibilidade depende de m(k-t) e das demais condicoes.

## Condicao beta48

A condicao (0<\beta_{48}=K_{48}/D_{48}<1) equivale a:
[
0<a+bA-aB-m(at+b)<r(b+ak).
]
Em particular:
[
\boxed{m<\frac{a+bA-aB}{at+b}}
]
e o lado direito deve ser positivo. A outra metade fornece:
[
\boxed{
r>\frac{a+bA-aB-m(at+b)}{b+ak}.
}
]

## Combinacao das duas condicoes de S8

Qualquer solucao nesse ramo deve satisfazer simultaneamente:
[
kA+B-1<m(k-t)<k(a+A)+b+B-1,
]
[
0<m<\frac{a+bA-aB}{at+b},
]
e
[
r>\frac{a+bA-aB-m(at+b)}{b+ak}.
]

A primeira faixa e uma restricao de ordem angular entre os comprimentos e as inclinacoes de S7,S8. Em particular, se (k=t), ela reduz-se a:
[
kA+B<1<k(a+A)+b+B.
]
No limite (k=t=1), isso exige:
[
A+B\le1,\qquad a+A+b+B\ge1,
]
condicoes coerentes com as restricoes limite obtidas do bloco S7, sem gerar contradicao automatica.

## Estado

Foi obtida uma faixa exata e compacta para gamma48, combinada com a cota de beta48. Ainda nao foram usadas as condicoes de (1,8), nem as exclusoes de concorrencia tripla. Logo nao ha conclusao de viabilidade global ou impossibilidade.
