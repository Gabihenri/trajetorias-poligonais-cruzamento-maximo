# M8 — enumeração combinatória corrigida das ordens de q e r

## Relações usadas

Foram combinadas as relações estritas:
[
q_4>q_5,\quad r_4>r_5,\quad
q_6>q_7,\quad r_6>r_7,
]
[
(q_5-q_6)(r_5-r_6)<0,
\quad
(q_7-q_8)(r_7-r_8)<0,
]
as cinco relações de ordem oposta dos pares (4,6), (4,7), (4,8), (5,8), (6,8), e a relação de mesma ordem
[
(q_5-q_7)(r_5-r_7)>0
]
para o par (5,7).

## Resultado exato da enumeração

Considerando todas as permutações estritas de (r_4,r_5,r_6,r_7,r_8) e de (q_4,q_5,q_6,q_7,q_8), há exatamente oito pares de ordens compatíveis. Cada linha está em ordem decrescente:

| Ordem de r | Ordem de q |
|---|---|
| 4, 7, 5, 6, 8 | 8, 7, 6, 4, 5 |
| 5, 4, 6, 7, 8 | 8, 6, 5, 7, 4 |
| 6, 5, 7, 4, 8 | 8, 5, 4, 6, 7 |
| 7, 6, 4, 5, 8 | 8, 4, 7, 5, 6 |
| 8, 4, 7, 5, 6 | 7, 6, 4, 5, 8 |
| 8, 5, 4, 6, 7 | 6, 5, 7, 4, 8 |
| 8, 6, 5, 7, 4 | 5, 4, 6, 7, 8 |
| 8, 7, 6, 4, 5 | 4, 7, 5, 6, 8 |

## Interpretação

A enumeração anterior com 24 pares foi baseada na relação incorreta de ordem oposta para (5,7). Com a correção — mesma ordem para esse par — restam exatamente oito combinações.

Não há contradição puramente combinatória. O resultado é uma enumeração de ordens, não uma prova de existência de parâmetros reais nem de viabilidade geométrica.

## Próximo passo

Para cada uma das oito ordens, incorporar desigualdades de magnitude:
- os limites inferiores e superiores dos seis cruzamentos;
- (H_4>\max(q_4,q_5)), (H_6>\max(q_6,q_7)), (H_8>q_8);
- as fórmulas compartilhadas dos vértices (H_j).

A eliminação deve preservar os sinais dos denominadores e tratar separadamente casos de igualdade/paralelismo no limite.
