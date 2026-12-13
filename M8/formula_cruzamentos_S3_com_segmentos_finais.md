# M8 — fórmula explícita para os cruzamentos de S3 com S5,...,S8

## Parametrização

Na coordenada ((x,H)), escrevemos (c=\cos\delta), (s_j=q_jr_j), e os suportes finais:
[
x_j(H)=-s_j+H(r_j-c).
]
O vértice (P_3=S_3\cap S_4) está na altura (H_3), com
[
x(P_3)=x_3=-s_4+H_3(r_4-c).
]
O outro extremo de (S_3) é (P_2=(-Vc,V)). Portanto, o suporte de (S_3) tem equação
[
x_3(H)=x_3+\frac{-Vc-x_3}{V-H_3}(H-H_3).
]

## Fórmula da interseção

Igualando (x_3(H)=x_j(H)) e simplificando, para (j=5,6,7,8):
[
\boxed{
H_{3j}=
\frac{H_3Vr_4-H_3s_j-Vs_4+Vs_j}
{H_3r_4-H_3r_j+Vr_j-s_4}
}.
]
A expressão é independente de (c=\cos\delta). Isso ocorre porque o termo de inclinação comum (-c) cancela na diferença entre os suportes.

A fórmula pressupõe denominador não nulo. Se o denominador for zero, os suportes são paralelos ou coincidentes e esse caso deve ser analisado separadamente; não se pode usar a fração.

## Condições necessárias de cruzamento próprio

Como o intervalo vertical de (S_3) é ((H_3,V)), e o de (S_j) é (I_j=(L_j,U_j)), para cada (j=5,6,7,8) é necessário:
[
\boxed{\max(H_3,L_j)<H_{3j}<\min(V,U_j).}
]
Explicitamente:
[
\max(H_3,H_5)<H_{35}<\min(V,H_4),
]
[
\max(H_3,H_5)<H_{36}<\min(V,H_6),
]
[
\max(H_3,H_7)<H_{37}<\min(V,H_6),
]
[
\max(H_3,H_7)<H_{38}<\min(V,H_8).
]
Essas condições devem ser acrescentadas às 24 desigualdades dos seis cruzamentos entre (S_4,\ldots,S_8).

## Consequência metodológica

A fórmula mostra que, nesta parametrização, o teste dos cruzamentos de (S_3) não depende do valor de (\delta), desde que a geometria e a escala vertical estejam definidas como acima. Portanto, a falha da testemunha reduzida não pode ser corrigida apenas escolhendo outro (\delta): é necessário alterar os parâmetros (q_j,r_j,H_3,V).

## Estado lógico

Foi obtida uma fórmula explícita e um conjunto de quatro condições adicionais necessárias. Ainda não há prova de inviabilidade do sistema completo nem testemunha completa. Os casos de paralelismo/coincidência e a verificação dos cruzamentos de (S_1,S_2) continuam pendentes.
