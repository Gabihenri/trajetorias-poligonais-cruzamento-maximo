# M8 — auditoria: distinção entre q_j, H_j e H_jk

## Correção estrutural

Nesta parametrização há três grandezas distintas:
- (q_j>0): altura do ponto interior (Y_j) no segmento (S_j);
- (H_j): altura do vértice compartilhado entre (S_j) e (S_{j+1});
- (H_{jk}): altura da interseção dos suportes de (S_j,S_k).

A identidade algébrica válida é
[
H_{jk}-q_j
=\frac{r_k(q_j-q_k)}{r_j-r_k},
\qquad
H_{jk}-q_k
=\frac{r_j(q_j-q_k)}{r_j-r_k}.
]
Ela compara a altura de interseção com (q_j,q_k), não com os vértices (H_j,H_k).

## Consequência para deduções anteriores

As inferências de ordem oposta para pares finais que foram justificadas por expressões escritas como
[
H_{jk}-H_j
=\frac{r_k(q_j-q_k)}{r_j-r_k}
]
são inválidas: o lado direito corresponde a (H_{jk}-q_j).

Assim, devem ser retiradas como conclusões demonstradas:
- as cinco relações de ordem oposta atribuídas aos pares (4,6), (4,7), (4,8), (5,8), (6,8);
- a enumeração de oito pares de permutações que incorporou essas relações;
- qualquer conclusão combinatória que dependa dessas relações.

A condição atribuída ao par (5,7), derivada de modo análogo comparando (H_{57}) com (H_5,H_7), também não está demonstrada: as identidades com (q_5,q_7) não comparam a interseção com os extremos reais do intervalo (I_5,I_7).

## O que permanece válido

Permanecem válidas as identidades para (H_{jk}-q_j) e (H_{jk}-q_k), bem como as fórmulas de vértices
[
H_j=\frac{q_jr_j-q_{j+1}r_{j+1}}{r_j-r_{j+1}},
]
quando os denominadores são não nulos, e as conclusões de sinal/magnitude obtidas diretamente dessas fórmulas.

Também permanece válido que o cruzamento próprio exige
[
H_{jk}\in I_j\cap I_k,
]
com os intervalos completos determinados pelos vértices compartilhados.

## Formulação correta para a próxima etapa

Para testar cada cruzamento, é necessário comparar diretamente
[
H_{jk}=\frac{q_jr_j-q_kr_k}{r_j-r_k}
]
com os extremos verdadeiros:
[
L_j=\min(H_{j-1},H_j),\quad U_j=\max(H_{j-1},H_j),
]
e analogamente para k. As desigualdades corretas são
[
\max(L_j,L_k)<H_{jk}<\min(U_j,U_k).
]
Não se deve substituir (H_j) por (q_j) em nenhuma dessas comparações.

Esta auditoria corrige a cadeia lógica antes de qualquer nova enumeração. O ramo (S_1^*=\{O\}) permanece em aberto; não há, com o argumento corrigido, uma contradição global demonstrada.
