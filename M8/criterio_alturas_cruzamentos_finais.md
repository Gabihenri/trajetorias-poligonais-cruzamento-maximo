# M8 — critério de altura para os cruzamentos finais

## 1. Intervalos verticais dos segmentos

No sistema de coordenadas usado no ramo (S_1^*=\{O\}), o suporte de (S_j) é
[
x=-s_j+H(r_j-c),\qquad s_j=q_jr_j,quad c=\cos\delta.
]
Os pontos interiores (X_j,Y_j\in S_j) têm alturas (0) e (q_j>0). Se os vértices extremos de (S_j) têm alturas (H_{j-1},H_j), então
[
I_j=(\min(H_{j-1},H_j),\max(H_{j-1},H_j))
]
contém estritamente ambos 0 e (q_j). Em particular,
[
\boxed{(0,q_j)\subset I_j.}
]

## 2. Altura da interseção dos suportes

Para (r_j\ne r_k), a interseção dos suportes de (S_j,S_k) ocorre na altura
[
\boxed{H_{jk}=\frac{s_j-s_k}{r_j-r_k}
=\frac{q_jr_j-q_kr_k}{r_j-r_k}.}
]
Os segmentos completos cruzam propriamente se, e somente se,
[
H_{jk}\in I_j\cap I_k
]
e os suportes não são coincidentes. A desigualdade é estrita porque cruzamento próprio não pode ocorrer em extremidade.

Como
[
I_j\cap I_k\supset (0,\min(q_j,q_k)),
]
obtemos um critério suficiente simples:
[
\boxed{0<H_{jk}<\min(q_j,q_k)
\quad\Longrightarrow\quad S_j,S_k\text{ cruzam propriamente}.}
]
A recíproca não vale: a interseção pode estar em uma das partes adicionais dos intervalos, fora desse núcleo comum.

## 3. Identidades para localizar a altura

Subtraindo (q_j) e (q_k):
[
H_{jk}-q_j=\frac{r_k(q_j-q_k)}{r_j-r_k},
\qquad
H_{jk}-q_k=\frac{r_j(q_j-q_k)}{r_j-r_k}.
]
Assim, (H_{jk}-q_j) e (H_{jk}-q_k) têm o mesmo sinal. Em particular:
- se ((q_j-q_k)/(r_j-r_k)<0), então (H_{jk}<\min(q_j,q_k));
- se ((q_j-q_k)/(r_j-r_k)>0), então (H_{jk}>\max(q_j,q_k)).

Para concluir que (H_{jk}\in(0,\min(q_j,q_k))), ainda é necessário verificar (H_{jk}>0), isto é,
[
(q_jr_j-q_kr_k)(r_j-r_k)>0.
]

## 4. Aplicação aos seis pares

O teste correto para cada um dos pares
[
(4,6),(4,7),(4,8),(5,7),(5,8),(6,8)
]
é comparar (H_{jk}) com os dois intervalos completos (I_j,I_k), e não apenas com ((0,\min(q_j,q_k))).

As relações já demonstradas
[
q_4>q_5,\quad q_6>q_7,
\]
[
(q_5-q_6)(r_5-r_6)<0,\quad
(q_7-q_8)(r_7-r_8)<0
]
não determinam, por si sós, a posição de (H_{jk}) para os seis pares. Não se registra, portanto, uma contradição nova neste passo.

## 5. Casos degenerados dos suportes

Se (r_j=r_k):
- se (s_j\ne s_k), os suportes são paralelos distintos; não há cruzamento;
- se (s_j=s_k), os suportes coincidem; isso não é cruzamento próprio e precisa ser excluído pela admissibilidade ou analisado como limite degenerado.

Em uma sequência de configurações admissíveis, esses casos podem surgir apenas no limite; sua ocorrência na configuração-limite não contradiz automaticamente a admissibilidade de cada membro da sequência.

## Próxima linha de ataque

É necessário combinar as seis condições (H_{jk}\in I_j\cap I_k) com as fórmulas dos extremos
[
H_j=\frac{q_jr_j-q_{j+1}r_{j+1}}{r_j-r_{j+1}},
]
preservando os sinais alternados e as desigualdades de magnitude já provadas. O objetivo é eliminar parâmetros (q_j,r_j) ou obter uma ordenação incompatível. Até aqui, o critério organiza o problema, mas não prova impossibilidade nem existência do ramo.
