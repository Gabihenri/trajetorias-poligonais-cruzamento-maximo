# M8 — testemunha racional do subsistema dos seis cruzamentos finais

## Escopo e estatuto

Este documento registra uma testemunha **exata e racional** para o subsistema que exige:
- os sinais alternados das alturas dos vértices;
- os pontos interiores (Y_j) nos segmentos (S_j), para (j=4,\ldots,8);
- os seis cruzamentos próprios entre os pares finais ((4,6),(4,7),(4,8),(5,7),(5,8),(6,8)).

Isto **não** é uma trajetória M8 admissível completa. Não foram incorporados os cruzamentos de (S_3) com (S_5,\ldots,S_8), os parâmetros globais (U,V,\delta), a distinção de todos os pontos de cruzamento nem a exclusão de concorrências triplas. Portanto, esta testemunha não decide (A_8).

## Dados racionais

Escolhemos
[
(r_4,r_5,r_6,r_7,r_8)=(9,7,6,3,2),\qquad H_3=-1,
]
e
[
(q_4,q_5,q_6,q_7,q_8)=
\left(\frac97,1,\frac{95}{42},1,2\right),\qquad H_8=3.
]
A ordem angular decrescente é (4>5>6>7>8), que respeita (4>5), (6>7) e (6>8).

Pondo (s_j=q_jr_j), temos
[
(s_4,s_5,s_6,s_7,s_8)=
\left(\frac{81}{7},7,\frac{95}{7},3,4\right).
]
As alturas compartilhadas (H_j=(s_j-s_{j+1})/(r_j-r_{j+1})) são
[
(H_3,H_4,H_5,H_6,H_7,H_8)=
\left(-1,\frac{16}{7},-\frac{46}{7},\frac{74}{21},-1,3\right).
]
Os sinais exigidos são satisfeitos:
(H_4>0,H_5<0,H_6>0,H_7<0,H_8>0).

## Interioridade dos pontos (Y_j)

Os intervalos verticais dos segmentos são:
[
I_4=\left(-1,\frac{16}{7}\right),\quad
I_5=\left(-\frac{46}{7},\frac{16}{7}\right),\quad
I_6=\left(-\frac{46}{7},\frac{74}{21}\right),
]
[
I_7=\left(-1,\frac{74}{21}\right),\quad
I_8=(-1,3).
]
E os cinco valores (q_j) pertencem estritamente aos respetivos intervalos:
[
q_4=\frac97\in I_4,\quad q_5=1\in I_5,\quad
q_6=\frac{95}{42}\in I_6,\quad q_7=1\in I_7,\quad q_8=2\in I_8.
]

## Seis cruzamentos finais

Para cada par, a altura da interseção dos suportes é
(H_{jk}=(s_j-s_k)/(r_j-r_k)). Os valores exatos são:

| Par | (H_{jk}) | Intervalo comum |
|---|---:|---|
| (4,6) | (-2/3) | (I_4\cap I_6) |
| (4,7) | (10/7) | (I_4\cap I_7) |
| (4,8) | (53/49) | (I_4\cap I_8) |
| (5,7) | (1) | (I_5\cap I_7) |
| (5,8) | (3/5) | (I_5\cap I_8) |
| (6,8) | (67/28) | (I_6\cap I_8) |

Em cada linha, (H_{jk}) pertence estritamente aos dois intervalos indicados. Logo, os seis cruzamentos do subsistema são próprios e interiores.

## Consequência correta

O subsistema final de 44 desigualdades não é globalmente inviável: existe pelo menos uma célula angular e uma escolha racional que o satisfaz. Portanto, não se deve procurar uma prova de inviabilidade desse subsistema isolado.

O próximo teste relevante é acoplar esta testemunha às condições de (S_3). A obstrução encontrada anteriormente ao variar apenas (V) para uma testemunha reduzida diferente não elimina esta nova testemunha, nem o ramo geométrico inteiro.
