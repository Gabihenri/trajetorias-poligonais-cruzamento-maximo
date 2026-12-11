# M12 — obstrução da atingibilidade de A12 = 1/2

## Cota superior
Os seis segmentos ímpares são dois a dois não consecutivos. Se (a(P)\geq 1/2), suas seis direções no círculo projetivo têm separação angular pelo menos (\pi/6). Como os seis gaps cíclicos somam (\pi), todos são exatamente (\pi/6). Portanto, (A_{12}\leq1/2).

## Rigidez das direções na hipótese de igualdade
Suponha que uma trajetória admissível satisfaça (a(P)=1/2). Após rotação, as direções dos segmentos ímpares são
\[
0^\circ,30^\circ,60^\circ,90^\circ,120^\circ,150^\circ.
\]
O segmento (S_{12}) não é consecutivo a nenhum dos cinco primeiros segmentos ímpares (S_1,S_3,S_5,S_7,S_9). Sua direção precisa ter separação projetiva de pelo menos (30^\circ) em relação a cada uma dessas cinco direções. A única direção projetiva possível é (150^\circ), que também é a direção de (S_{11}). Logo as retas-suporte de (S_{11}) e (S_{12}) coincidem; denote essa reta por (L).

## Contradição por interseções comuns
Os segmentos (S_{11}) e (S_{12}) são ambos não consecutivos em relação a cada um de (S_1,S_3,S_5,S_7,S_9). Pela admissibilidade, cada um deve cruzar propriamente todos esses cinco segmentos.

Para cada (j\in\{1,3,5,7,9\}), a reta-suporte de (S_j) não é paralela a (L), pois sua direção difere de (150^\circ). Assim, ela encontra (L) em um único ponto (X_j). Como tanto (S_{11}) quanto (S_{12}) cruzam propriamente (S_j), esse mesmo ponto (X_j) precisa pertencer ao interior de ambos (S_{11}) e (S_{12}).

Isso é impossível. Segmentos consecutivos colineares com interiores disjuntos não podem conter simultaneamente qualquer ponto interior comum; se seus interiores se intersectassem, haveria sobreposição colinear proibida pela admissibilidade. Contradição.

## Conclusão
A família-limite de `demonstracao_A12_supremo_um_meio_nao_atingido.md` fornece (A_{12}\geq1/2), enquanto o empacotamento das seis direções ímpares fornece (A_{12}\leq1/2). Consequentemente,
\[
\boxed{A_{12}=\frac12,\qquad\text{supremo não atingido}.}
\]
A prova de não atingibilidade é geométrica e não depende dos offsets específicos da família-limite.