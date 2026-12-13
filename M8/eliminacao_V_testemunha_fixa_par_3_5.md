# M8 — eliminação completa do parâmetro V para a testemunha reduzida fixa

## Objetivo e escopo

Testamos se a testemunha reduzida numérica já registrada pode ser completada variando apenas (V), mantendo fixos todos os (q_j,r_j). O resultado abaixo elimina essa família uniparamétrica específica; não elimina o ramo geral de M8.

## Restrição geométrica de S2

Como (Y_j=(-q_j\cos\delta,q_j)) precisa pertencer ao interior de (S_2), é necessário:
[
V>\max(q_4,q_5,q_6,q_7,q_8)=q_6=4.697071.
]

## Condição de cruzamento S3-S5

Para a testemunha fixa:
[
H_3=-8.59193869947,quad
r_4=7.344804,quad s_4=q_4r_4,
]
[
q_5=0.210174,quad r_5=1.346482,quad s_5=q_5r_5.
]
A altura de interseção é
[
H_{35}(V)=
\frac{H_3Vr_4-H_3s_5-Vs_4+Vs_5}
{H_3r_4-H_3r_5+Vr_5-s_4}.
]
Com os valores fixos:
[
H_{35}(V)=
-1.1816569882\,
\frac{V-0.03312038501}{0.02167288092V-1}.
]
O polo ocorre em
[
V_p\approx46.1406124933.
]

A diferença em relação ao extremo (P_2) fatoriza:
[
H_{35}(V)-V=
-0.1816569882\,
\frac{0.11930661810V^2+V-0.2154441444}
{0.02167288092V-1}.
]
As raízes do numerador quadrático são aproximadamente (-8.59193869947) e (0.210174=q_5). Logo, para todo (V>q_6>q_5):
- se (V<V_p), o numerador quadrático é positivo e o denominador é negativo, dando (H_{35}(V)-V>0), isto é, a interseção fica além de (P_2);
- se (V>V_p), a expressão (H_{35}(V)-H_3) é negativa, logo (H_{35}(V)<H_3), e a interseção fica além do outro extremo de (S_3).

Mais explicitamente:
[
H_{35}(V)-H_3=
-8.5528017651\,
\frac{0.11638816744V+1}{0.02167288092V-1}.
]
Para (V>V_p), essa diferença é negativa.

No polo (V=V_p), os suportes são paralelos (ou a fórmula da interseção não é finita), portanto não há cruzamento próprio finito.

## Conclusão

Não existe (V>q_6) para o qual (H_{35}(V)) pertença ao intervalo aberto ((H_3,V)). Assim, a testemunha reduzida fixa não pode ser completada apenas ajustando (V).

Esta é uma eliminação rigorosa da família de parâmetros fixa, baseada no par obrigatório (S_3,S_5) e na condição (Y_6\in\operatorname{int}(S_2)). Não é uma prova de impossibilidade para todas as escolhas de (q_j,r_j).

## Próximo passo

Variar também os parâmetros (q_j,r_j) e incorporar a condição (H_3<H_{35}<V) desde o início. Uma busca completa deve impor (V>\max q_j), os cruzamentos finais e os cruzamentos de S3 simultaneamente; não deve otimizar primeiro o subsistema reduzido.
