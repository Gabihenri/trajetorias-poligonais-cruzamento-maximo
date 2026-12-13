# M8 — correção dos limites superiores e auditoria das ordens dos cruzamentos

## Correção de um argumento anterior

Os intervalos verticais dos segmentos finais são:
[
I_4=(H_3,H_4),\
I_5=(H_5,H_4),\
I_6=(H_5,H_6),\
I_7=(H_7,H_6),\
I_8=(H_7,H_8).
]
Logo, o limite superior de (I_j) é (H_j) para j par, mas (H_{j-1}) para j ímpar.

A condição (H_{jk}<H_j) só pode ser usada como limite superior do segmento (S_j) quando j é par. Para j ímpar, o limite superior é (H_{j-1}). Portanto, a dedução anterior de ordem oposta para todos os seis pares finais, em particular para (5,7), não estava justificada.

## Relações de ordem que sobrevivem

Para os pares:
- (4,6): usar os limites superiores H4 e H6;
- (4,7): usar o limite superior H4 de S4;
- (4,8): usar H4 e H8;
- (5,8): usar o limite superior H8 de S8;
- (6,8): usar H6 e H8.

Pela identidade
[
H_{jk}-H_j=\frac{r_k(q_j-q_k)}{r_j-r_k},
]
e pela identidade simétrica em k, essas condições dão:
[
(q_4-q_6)(r_4-r_6)<0,
\]
[
(q_4-q_7)(r_4-r_7)<0,
\]
[
(q_4-q_8)(r_4-r_8)<0,
\]
[
(q_5-q_8)(r_5-r_8)<0,
\]
[
(q_6-q_8)(r_6-r_8)<0.
]
Essas relações são necessárias, não suficientes.

## Par (5,7): condição correta

Os limites superiores de (S_5,S_7) são ambos H4,H6, respectivamente. Assim, o cruzamento exige:
[
H_{57}<H_4,\qquad H_{57}<H_6,
]
onde
[
H_{57}=\frac{q_5r_5-q_7r_7}{r_5-r_7},
\quad
H_4=\frac{q_4r_4-q_5r_5}{r_4-r_5},
\quad
H_6=\frac{q_6r_6-q_7r_7}{r_6-r_7}.
]
Essas são desigualdades racionais com denominadores de sinais ainda não determinados. Não se pode inferir diretamente
((q_5-q_7)(r_5-r_7)<0).

## Critério completo

Para cada par (j,k), a condição correta é
[
\max(H_{j-1},H_{k-1})<H_{jk}
<\min(U_j,U_k),
]
onde (U_j=H_j) se j é par e (U_j=H_{j-1}) se j é ímpar. A desigualdade inferior também deve ser verificada; esta nota corrige somente a inferência feita a partir dos limites superiores.

## Estado lógico

As cinco relações de ordem acima permanecem demonstradas. A relação de ordem para (5,7) fica em aberto, devendo ser substituída pelas duas desigualdades explícitas com H4 e H6. A enumeração combinatória anterior baseada na lista de seis relações não deve ser usada como prova de compatibilidade ou incompatibilidade geométrica.
