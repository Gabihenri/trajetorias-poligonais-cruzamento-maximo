# M12 — segunda testemunha exata: valor sin(29,9 graus)

## Direções

Considere as doze direções
\[
(0,\tfrac1{10},30,\tfrac{301}{10},60,\tfrac{601}{10},
90,\tfrac{901}{10},120,\tfrac{1201}{10},150,\tfrac{1501}{10})^\circ.
\]
As diferenças mínimas projetivas entre pares não consecutivos são \(29,9^\circ\), atingidas por \(S_1,S_{12}\). Assim, se a trajetória for admissível, seu funcional será \(\sin(29,9^\circ)\).

## Offsets

Use as retas \(L_i:-\sin\theta_i x+\cos\theta_i y=c_i\), com
\[
(c_1,\ldots,c_{12})=
\left(
0,-\frac{1249949}{125000},\frac{5000399}{500000},
-\frac{9999313}{1000000},\frac{500001}{50000},
-\frac{9999207}{1000000},\frac{5000429}{500000},
-\frac{9999153}{1000000},\frac{1999849}{200000},
-\frac{2500021}{250000},\frac{10000193}{1000000},
\frac{17089}{1000000}
\right).
\]
Os vértices são as interseções de retas consecutivas. Os extremos são obtidos estendendo as retas \(L_1,L_{12}\) para o lado oposto ao vértice comum, com comprimento \(10000\).

## Certificação

O verificador SymPy usa expressões exatas em \(\mathbb Q(\sin(0,1^\circ),\cos(0,1^\circ),\sin(0,1^\circ/?)\ldots)\), equivalentemente no campo real ciclotômico gerado pelas funções trigonométricas dos ângulos racionais indicados. Foram confirmadas:
- 180 margens internas estritamente positivas;
- 20 distâncias de interseção aos vértices extremos estritamente positivas;
- 20 folgas dos extremos de comprimento 10000 estritamente positivas;
- 220 determinantes de triplas não nulos.

Portanto os 55 pares não consecutivos cruzam propriamente, não há concorrência tripla e os pontos de cruzamento são distintos. Os segmentos são não degenerados e as retas consecutivas têm direções distintas.

Conclui-se que
\[
A_{12}\geq\sin(29,9^\circ)\approx0,49849.
\]
Esta é uma testemunha isolada, não uma prova de que \(A_{12}=1/2\). O problema da família-limite permanece aberto.
