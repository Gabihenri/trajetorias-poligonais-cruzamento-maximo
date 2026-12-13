# M8 — desigualdades reforçadas dos pontos interiores

## 1. Posição de cada ponto interior

No ramo (S_1^*=\{O\}), na normalização usada, (q_j>0) é a altura do ponto interior (Y_j\in S_j), e (q_j\in I_j). Com
[
H_3<0, H_4>0, H_5<0, H_6>0, H_7<0, H_8>0,
]
e
[
I_4=(H_3,H_4),\
I_5=(H_5,H_4),\
I_6=(H_5,H_6),\
I_7=(H_7,H_6),\
I_8=(H_7,H_8),
]
a interioridade estrita fornece:
[
H_4>q_4,\
H_4>q_5,\
H_5<q_5,\
H_6>q_6,\
H_5<q_6,\
H_6>q_7,\
H_7<q_7,\
H_8>q_8,\
H_7<q_8.
]
Agrupando:
[
H_4>\max(q_4,q_5),\
H_5<\min(q_5,q_6),\
H_6>\max(q_6,q_7),\
H_7<\min(q_7,q_8),\
H_8>q_8.
]

## 2. Relação de ordem imposta por cada cruzamento

Para (r_j,r_k>0), (r_j\ne r_k):
[
H_{jk}-q_j=r_k\frac{q_j-q_k}{r_j-r_k},\
H_{jk}-q_k=r_j\frac{q_j-q_k}{r_j-r_k}.
]
Logo:
- (H_{jk}<\min(q_j,q_k)) se e somente se ((q_j-q_k)(r_j-r_k)<0);
- (H_{jk}>\max(q_j,q_k)) se e somente se ((q_j-q_k)(r_j-r_k)>0).

Portanto, os dois ramos do lema equivalem a ordens opostas ou iguais, respectivamente, entre os pares (q_j,q_k) e (r_j,r_k).

## 3. Aplicação aos seis pares

Cada par de cruzamento em ((4,6),(4,7),(4,8),(5,7),(5,8),(6,8)) escolhe um dos dois sinais:
[
(q_j-q_k)(r_j-r_k)<0
\quad\text{ou}\quad
(q_j-q_k)(r_j-r_k)>0.
]
A escolha não é livre isoladamente: deve ser compatível com as 24 condições de incidência e com as desigualdades de interioridade da seção 1.

As desigualdades reforçadas são:
[
H_4>\max(q_4,q_5),\quad
H_5<\min(q_5,q_6),\quad
H_6>\max(q_6,q_7),\quad
H_7<\min(q_7,q_8),\quad H_8>q_8.
]

## 4. Estado lógico

As cinco desigualdades agrupadas são consequências diretas da posição interior dos pontos (Y_j), não novas hipóteses. Elas corrigem uma descrição incompleta que destacava apenas os extremos positivos. Ainda não foi provada incompatibilidade entre os seis cruzamentos.

Próximo passo: combinar as relações de ordem par a par com as condições (H_{jk}\in I_j\cap I_k), preservando os sinais dos denominadores. Uma atribuição de sinais só será descartada após uma contradição deduzida das desigualdades completas.
