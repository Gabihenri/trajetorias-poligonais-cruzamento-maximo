# M8 — critério exato de cruzamento entre S3 e Sj

## Hipóteses e fórmula

Use (h=H_3), (s_j=q_jr_j), (r_j>0), (V>q_j), e (V>h). O suporte de (S_3) liga (P_3), na altura (h), a (P_2), na altura (V). Para (j\ge5), a altura da interseção dos suportes é
[
H_{3j}=\frac{hVr_4-hs_j-Vs_4+Vs_j}{D_j},
quad
D_j=h(r_4-r_j)+Vr_j-s_4.
]
A fórmula requer (D_j\ne0).

## Fatorizações exatas

Usando (s_j=q_jr_j):
[
H_{3j}-V=\frac{(V-h)r_j(V-q_j)}{D_j},
]
[
H_{3j}-h=\frac{(V-h)[D_j-r_j(V-q_j)]}{D_j}.
]

Como ((V-h)>0), (r_j>0) e (V-q_j>0), o numerador de (H_{3j}-V) é positivo. Além disso,
[
D_j-r_j(V-q_j)=h(r_4-r_j)-s_4+s_j.
]
Se (D_j<0), então (D_j-r_j(V-q_j)<D_j<0). Logo ambas as diferenças são negativas:
[
H_{3j}<V,qquad H_{3j}>h.
]
Reciprocamente, se (h<H_{3j}<V), a primeira fatorização implica (D_j<0). Portanto:
[
\boxed{h<H_{3j}<V\iff D_j<0.}
]
Isso caracteriza exatamente a interseção no interior vertical de (S_3), dadas as hipóteses acima. Para ser cruzamento próprio de segmentos, ainda é preciso que (H_{3j}\in I_j), isto é, que esteja no intervalo do segmento (S_j), não apenas no de (S_3).

## Limites para V

A condição (D_j<0) equivale a
[
V<\frac{s_4-h(r_4-r_j)}{r_j}
=\frac{s_4-hr_4}{r_j}+h.
]
Assim, para (j=5,6,7,8):
[
V<B_j,qquad
B_j:=\frac{s_4-h(r_4-r_j)}{r_j}.
]
Com a condição de interioridade em (S_2), (V>q_j) para todos os pontos (Y_j), obtemos o intervalo necessário:
[
\boxed{
\max(q_4,q_5,q_6,q_7,q_8)<V<
\min(B_5,B_6,B_7,B_8).
}
]
Se esse intervalo for vazio, os cruzamentos com (S_3) e a interioridade em (S_2) são incompatíveis para aqueles parâmetros. Se não for vazio, ainda é necessário impor (H_{3j}\in I_j), além dos cruzamentos com (S_1,S_2) e demais pares.

## Conclusão lógica

Esta é uma redução exata, não uma aproximação numérica. Ela elimina a necessidade de resolver quatro frações distintas para verificar se as interseções estão dentro do segmento (S_3). Não demonstra, por si só, a existência de uma trajetória admissível nem a impossibilidade geral de M8.
