# M=8 — dicotomia de degeneração sob normalização pelo maior segmento

**Classificação:** teorema de compactação e incidência-limite. Não decide se (A_8=sqrt2/2).

## 1. Normalização compacta

Suponha, para fins de análise, que exista uma sequência admissível (P^{(n)}) com
[
a(P^{(n)})	osqrt2/2.
]
A escala euclidiana não altera (a(P)), então podemos normalizar
[
max_{1le ile8}|S_i^{(n)}|=1.
]
Transladando (P_0^{(n)}) para a origem, todos os vértices ficam em um conjunto limitado, pois cada vértice é soma de no máximo oito vetores de comprimento no máximo 1.

Extraindo subsequência, todos os vértices convergem:
[
P_i^{(n)}	o P_i^ast,qquad i=0,ldots,8.
]
Os segmentos fechados convergem como conjuntos para (S_i^ast=[P_{i-1}^ast,P_i^ast]), podendo alguns degenerar.

## 2. Dicotomia S1/S3

A rigidez angular quase ótima fornece
[
d_pi(	heta_1^{(n)},	heta_2^{(n)})	o0,
qquad
d_pi(	heta_1^{(n)},	heta_3^{(n)})	opi/4.
]
Se (S_1^ast) e (S_3^ast) fossem ambos não degenerados, então
[
P_2^ast-P_1^ast
]
seria paralelo a (P_1^ast-P_0^ast), porque (S_2^{(n)}) fica angularmente paralelo a (S_1^{(n)}). Logo (P_2^ast) pertenceria à reta-suporte de (S_1^ast).

Mas (S_3^ast) começa em (P_2^ast) e sua direção forma ângulo projetivo (pi/4) com a direção de (S_1^ast). As duas retas-suporte se intersectariam somente em (P_2^ast), extremidade de (S_3^ast).

Por outro lado, (S_1^{(n)}) e (S_3^{(n)}) cruzam propriamente. Seus pontos de interseção têm limite em (S_1^astcap S_3^ast), necessariamente (P_2^ast). Isso não é incompatível com a convergência dos conjuntos, mas contradiz a persistência de cruzamento próprio no limite. A conclusão correta é que **não pode haver um limite em que ambos (S_1^ast,S_3^ast) sejam não degenerados e o cruzamento permaneça próprio**; como o ponto-limite é extremidade, a geometria limite perde a transversalidade interior.

Portanto:
[
oxed{|S_1^ast|=0quad	ext{ou}quad |S_3^ast|=0}
]
se exigirmos que os cruzamentos próprios não degenerem no limite. Sem essa exigência, o argumento só mostra que o cruzamento limite está na extremidade (P_2^ast), não que um dos segmentos tenha comprimento zero.

## 3. Incidências forçadas se S1 degenera

Suponha (S_1^ast={P_0^ast}={P_1^ast}). Para cada (j=3,ldots,8), o par (S_1,S_j) é não consecutivo e cruza propriamente em cada n. Como os pontos de cruzamento pertencem a (S_1^{(n)}), cujo diâmetro tende a zero, eles convergem para (P_1^ast). Pela convergência dos segmentos fechados:
[
oxed{P_1^astin S_j^astquad(j=3,ldots,8).}
]
Assim, seis segmentos-limite contêm o mesmo ponto. Isso pode produzir concorrência múltipla apenas no limite; não contradiz a admissibilidade de cada trajetória finita.

## 4. Incidências forçadas se S3 degenera

Suponha (S_3^ast={P_2^ast}={P_3^ast}). Os segmentos não consecutivos a (S_3) são (S_1,S_5,S_6,S_7,S_8). Cada um cruza propriamente (S_3) em toda trajetória finita. Como o diâmetro de (S_3^{(n)}) tende a zero, os pontos de cruzamento convergem para (P_2^ast). Portanto:
[
oxed{P_2^astin S_j^astquad(j=1,5,6,7,8).}
]
Cinco segmentos-limite contêm o mesmo ponto.

## 5. Correção lógica importante

A afirmação “a compactação força (S_1^ast) ou (S_3^ast) degenerado” **não decorre apenas** do fato de o cruzamento limite cair na extremidade de (S_3^ast). Um cruzamento próprio em cada n pode convergir a uma extremidade com ambos os segmentos-limite não degenerados. Portanto, a dicotomia do título só é válida se for acrescentada uma hipótese de persistência uniforme dos cruzamentos interiores, por exemplo uma distância positiva uniforme dos pontos de cruzamento às extremidades.

Sem essa hipótese adicional, o resultado incondicional é:
- existe subsequência convergente sob a normalização pelo maior segmento;
- o cruzamento (S_1^{(n)}cap S_3^{(n)}) converge a (P_2^ast), extremidade de (S_3^ast);
- se (S_1^ast) degenera, seis segmentos-limite contêm (P_1^ast);
- se (S_3^ast) degenera, cinco segmentos-limite contêm (P_2^ast).

Essa distinção é essencial: não transformar degeneração de incidência em degeneração de comprimento sem prova.

## Estado

O resultado compacto-limite é agora formulado sem inferência indevida de degeneração de comprimento. A existência de sequência quase ótima permanece em aberto.
