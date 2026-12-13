# M8 — reconstrução algébrica correta dos cruzamentos

## Definições

Defina (s_j=q_jr_j). Para denominadores não nulos:
[
H_j=\frac{s_j-s_{j+1}}{r_j-r_{j+1}},
\qquad
H_{jk}=\frac{s_j-s_k}{r_j-r_k}.
]
O cruzamento próprio exige que (H_{jk}) pertença estritamente à interseção dos intervalos verticais dos segmentos completos:
[
\max(L_j,L_k)<H_{jk}<\min(U_j,U_k).
]

## Diferença correta entre a altura de cruzamento e um vértice

A identidade geral é
[
H_{jk}-H_j=
\frac{(s_j-s_k)(r_j-r_{j+1})-(s_j-s_{j+1})(r_j-r_k)}
{(r_j-r_k)(r_j-r_{j+1})}.
]
Esta expressão compara (H_{jk}) com o vértice compartilhado (H_j). Em geral, ela não se reduz a uma comparação simples entre (q_j) e (q_k).

## Aplicação ao par (5,7)

Os intervalos corretos são
[
I_5=(H_5,H_4),\qquad I_7=(H_7,H_6).
]
Logo, o cruzamento próprio exige as quatro desigualdades:
[
H_{57}>H_5,\quad H_{57}>H_7,\quad
H_{57}<H_4,\quad H_{57}<H_6.
]
Em termos de (s,r):
[
\frac{s_5-s_7}{r_5-r_7}>
\frac{s_5-s_6}{r_5-r_6},
]
[
\frac{s_5-s_7}{r_5-r_7}>
\frac{s_7-s_8}{r_7-r_8},
]
[
\frac{s_5-s_7}{r_5-r_7}<
\frac{s_4-s_5}{r_4-r_5},
]
[
\frac{s_5-s_7}{r_5-r_7}<
\frac{s_6-s_7}{r_6-r_7}.
]
As desigualdades são mantidas na forma racional para não perder a informação dos sinais dos denominadores.

## Estado lógico e próximos passos

Esta formulação corrige as inferências anteriores que comparavam (H_{jk}) diretamente com (q_j) ou (q_k) como se fossem extremos dos segmentos. Não se conclui ainda uma ordem entre (q_5,q_7) e (r_5,r_7).

O próximo passo é escrever as quatro condições análogas para cada um dos outros cinco pares finais, depois substituir (s_j=q_jr_j) e testar a viabilidade conjunta, separando os sinais dos denominadores. Casos (r_j=r_k) ou (r_j=r_{j+1}) devem ser tratados separadamente: paralelismo distinto ou coincidência de suportes não dá cruzamento próprio.
