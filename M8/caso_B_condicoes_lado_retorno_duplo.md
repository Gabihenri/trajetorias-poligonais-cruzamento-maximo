# M8 — Caso B: condições locais de separação no retorno duplo

## Configuração-limite

No ramo em análise:
[
P_4^*=P_6^*,quad S_5^*=S_6^*,quad S_4^*\subseteq S_3^*.
]
Os segmentos S3* e S4* têm suporte diagonal comum; S5* e S6* têm suporte vertical comum. As incidências obrigatórias S3×S5, S3×S6 e S4×S6 convergem a P4*.

A coincidência dos segmentos-limite não viola, por si, a admissibilidade finita. Para investigar aproximações, use separação orientada por retas.

## Condições de lado para S3×S5 e S3×S6

Para cada n, defina a função afim:
[
f_{3,n}(X)=[P_{3,n}-P_{2,n},X-P_{2,n}],
]
onde [u,v] é o determinante orientado. Um cruzamento próprio entre S3,n e S5,n implica que P4,n e P5,n estão em lados estritos opostos da reta suporte de S3,n:
[
f_{3,n}(P_{4,n})f_{3,n}(P_{5,n})<0.
]
Um cruzamento próprio entre S3,n e S6,n implica:
[
f_{3,n}(P_{5,n})f_{3,n}(P_{6,n})<0.
]
Multiplicando as desigualdades:
[
\boxed{f_{3,n}(P_{4,n})f_{3,n}(P_{6,n})>0.}
]
Assim P4,n e P6,n estão no mesmo semiplano aberto determinado pela reta S3,n, enquanto P5,n está no semiplano oposto.

Essa condição é necessária e independe de coordenadas ou da posição exata dos pontos de cruzamento.

## Condição de lado para S4×S6

Defina analogamente:
[
f_{4,n}(X)=[P_{4,n}-P_{3,n},X-P_{3,n}].
]
O cruzamento próprio S4,n×S6,n implica:
[
f_{4,n}(P_{5,n})f_{4,n}(P_{6,n})<0.
]
Em particular, P5,n e P6,n estão em lados opostos da reta suporte de S4,n.

## O que se obtém

As três incidências exigem simultaneamente:
- P4,n e P6,n no mesmo lado da reta S3,n;
- P5,n no lado oposto a ambos em relação a S3,n;
- P5,n e P6,n em lados opostos em relação à reta S4,n.

Como S3,n e S4,n compartilham P3,n e suas direções tendem à mesma direção, essas condições codificam a separação transversal fina entre as duas retas quase paralelas.

## Limite lógico

Não há contradição apenas pelos sinais: duas retas quase paralelas que compartilham P3,n podem separar P5,n e P6,n de maneira diferente, mesmo quando convergem ao mesmo suporte. É necessário combinar as desigualdades com as restrições de parâmetro dos cruzamentos (interioridade nos quatro segmentos) e com a taxa de aproximação das direções.

## Próximo passo técnico

Introduzir coordenadas locais com P4* na origem, direção diagonal como eixo x e direção vertical como eixo y. Expandir os quatro determinantes acima na primeira ordem não nula e incorporar os parâmetros de interseção:
[
X_{35,n}=P_{2,n}+s_{35,n}(P_{3,n}-P_{2,n})
=P_{4,n}+t_{35,n}(P_{5,n}-P_{4,n}),
]
e analogamente para X36,n e X46,n, com todos os parâmetros em (0,1). A eliminação desses parâmetros pode fornecer a incompatibilidade ainda ausente.
