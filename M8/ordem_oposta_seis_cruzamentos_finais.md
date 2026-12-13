# M8 — extensão da ordem oposta aos seis cruzamentos finais

## Lema geral

Para (j,k\in\{4,5,6,7,8\}), com \(|j-k|\ge2\), os segmentos (S_j,S_k) cruzam propriamente. A altura da interseção dos suportes é
[
H_{jk}=\frac{q_jr_j-q_kr_k}{r_j-r_k}.
]
Os intervalos verticais dos segmentos têm limites superiores (H_j,H_k>0). Portanto, o cruzamento exige
[
H_{jk}<H_j,\qquad H_{jk}<H_k.
]
As identidades exatas são
[
H_{jk}-H_j=\frac{r_k(q_j-q_k)}{r_j-r_k},
\qquad
H_{jk}-H_k=\frac{r_j(q_j-q_k)}{r_j-r_k}.
]
Como (r_j,r_k>0), ambas as diferenças têm o mesmo sinal. A condição de serem negativas implica
[
\boxed{(q_j-q_k)(r_j-r_k)<0.}
]

## Aplicação aos seis pares finais

[
\begin{aligned}
(q_4-q_6)(r_4-r_6)&<0,\\
(q_4-q_7)(r_4-r_7)&<0,\\
(q_4-q_8)(r_4-r_8)&<0,\\
(q_5-q_7)(r_5-r_7)&<0,\\
(q_5-q_8)(r_5-r_8)&<0,\\
(q_6-q_8)(r_6-r_8)&<0.
\end{aligned}
]

Cada par exige ordens opostas entre (q) e (r). Em particular, nenhum desses pares pode ter valores iguais em (q) ou em (r).

## Compatibilidade combinatória — verificação

As relações anteriores entre pares consecutivos são:
[
q_4>q_5,\quad q_6>q_7,
\]
[
(q_5-q_6)(r_5-r_6)<0,\quad
(q_7-q_8)(r_7-r_8)<0.
]
Além disso, a rigidez angular forneceu (r_4>r_5) e (r_6>r_7), enquanto (q_4>q_5) e (q_6>q_7).

Uma enumeração finita das ordens estritas dos cinco (q)'s e dos cinco (r)'s mostra que esse sistema de relações de ordem, isoladamente, ainda admite 24 pares de permutações. Portanto, não há contradição puramente combinatória neste estágio.

Essa enumeração testa somente a consistência das ordens; não verifica as magnitudes, as alturas inferiores, nem a geometria completa dos seis cruzamentos.

## Próximo passo

Acrescentar às relações de ordem:
1. as seis condições inferiores (H_{jk}>\max(H_{j-1},H_{k-1}));
2. as magnitudes (H_4>\max(q_4,q_5)), (H_6>\max(q_6,q_7)), (H_8>q_8);
3. as identidades dos vértices compartilhados.

A meta é decidir a viabilidade sem confundir consistência de permutações com existência de uma configuração geométrica.
