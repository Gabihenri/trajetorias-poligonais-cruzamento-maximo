# M8 — eliminação do acoplamento S3-S5 para a testemunha racional

## Resultado

A testemunha racional registrada em `testemunha_racional_subsistema_seis_cruzamentos.md` satisfaz o subsistema dos seis cruzamentos finais, mas não pode ser estendida a uma trajetória completa nesse ramo, qualquer que seja (V).

Os parâmetros fixos relevantes são
[
r_4=9,quad r_5=7,quad s_4=\frac{81}{7},quad
s_5=7,quad H_3=-1.
]
A altura da interseção dos suportes de (S_3) e (S_5) é
[
H_{35}=-\frac{95V-49}{49V-95}.
]
Na notação geral,
[
D_5=H_3(r_4-r_5)+Vr_5-s_4
=\frac{49V-95}{7}.
]
Como (V>H_3), (r_5>0) e (V>q_5), a identidade
[
H_{35}-V=\frac{(V-H_3)r_5(V-q_5)}{D_5}
]
mostra que (H_3<H_{35}<V) requer (D_5<0).

Entretanto, a interioridade de (Y_6) em (S_2) impõe
[
V>q_6=\frac{95}{42}.
]
Logo,
[
D_5=\frac{49V-95}{7}>
\frac{49(95/42)-95}{7}=\frac{95}{6}>0.
]
Contradição. Assim, nenhum (V) admissível completa esta testemunha.

## Alcance

Este resultado elimina somente a família obtida ao manter fixos os (r_j,q_j,H_3) desta testemunha e variar (V). Não elimina o ramo geométrico (S_1^*=\{O\}), nem prova que (A_8<\sqrt2/2).

## Próximo passo

Na busca por uma testemunha acoplada, a desigualdade necessária para (S_3\cap S_5) deve ser incorporada desde o início:
[
H_3(r_4-r_5)+Vr_5-s_4<0,
]
juntamente com (V>\max_j q_j). Em particular, a condição equivale a
[
s_4>H_3(r_4-r_5)+r_5\max_j q_j
]
como condição necessária estrita quando o máximo dos (q_j) é usado como limite inferior para (V). Essa condição é necessária, não suficiente: ainda é preciso impor (H_{35}\in I_5) e todos os demais cruzamentos com (S_3).
