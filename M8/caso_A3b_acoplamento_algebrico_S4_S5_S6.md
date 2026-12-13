# M8 — Caso A3b: acoplamento algébrico de S4, S5 e S6

## Coordenadas e notação

Em cada trajetória finita, escolha coordenadas afins (τ,d) com a reta suporte de S8 dada por d=0. Como S4, S5 e S6 cruzam propriamente S8, cada um pode ser escrito como gráfico afim:
[
\tau_i(d)=x_i+m_i d,\qquad i=4,5,6.
]
Aqui x_i é a coordenada longitudinal do cruzamento de S_i com a reta d=0. Denote por d_k a coordenada transversal do vértice P_k.

Os segmentos consecutivos compartilham:
- P4, extremo de S4 e S5;
- P5, extremo de S5 e S6.

## Identidades nos vértices compartilhados

A igualdade das coordenadas longitudinais em P4 fornece:
[
x_4+m_4d_4=x_5+m_5d_4,
]
portanto:
[
x_5-x_4=(m_4-m_5)d_4.
]

Em P5:
[
x_5+m_5d_5=x_6+m_6d_5,
]
portanto:
[
x_6-x_5=(m_5-m_6)d_5.
]

Somando:
[
x_6-x_4=(m_4-m_5)d_4+(m_5-m_6)d_5.
]

## Cruzamento S4∩S6

As retas suporte de S4 e S6 se cruzam quando:
[
x_4+m_4d=x_6+m_6d.
]
Se m4≠m6, a coordenada transversal do cruzamento é:
[
\boxed{
d_{46}=\frac{(m_4-m_5)d_4+(m_5-m_6)d_5}{m_4-m_6}
}.
]

Como m4−m6=(m4−m5)+(m5−m6), também se pode escrever:
[
d_{46}=\frac{A d_4+B d_5}{A+B},
\quad A=m_4-m_5,\quad B=m_5-m_6.
]

## Condição geométrica adicional

O cruzamento é próprio se, e somente se, d46 pertence simultaneamente aos intervalos abertos:
[
d_{46}\in(\min(d_3,d_4),\max(d_3,d_4))
\cap
(\min(d_5,d_6),\max(d_5,d_6)).
]
Além disso, a coordenada longitudinal comum deve corresponder ao interior dos dois segmentos, o que é equivalente à condição transversal acima quando ambos são gráficos sobre d e o cruzamento está na faixa aberta de d de cada segmento.

## Limite lógico

Os sinais alternados d3,d5 de um lado e d4,d6 do outro garantem que os três segmentos cruzam d=0. Entretanto, não determinam os sinais de A e B. Logo, d46 não é necessariamente uma média convexa de d4 e d5: isso só ocorreria sob condições adicionais, como A,B terem o mesmo sinal e A+B≠0.

A fórmula é uma identidade exata de acoplamento, mas ainda não produz uma contradição sem restrições adicionais sobre as inclinações m4,m5,m6 ou sobre a ordem dos cruzamentos na reta d=0.
