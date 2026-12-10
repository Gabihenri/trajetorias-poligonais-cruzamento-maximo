# M=6 — impossibilidade de atingir o limite angular superior

Data: 10/12/2026  
Dependência: [limite superior universal](limite_superior_A6_raiz3_2.md).

## Teorema

Nenhuma trajetória admissível de seis segmentos atinge
\[
a(P)=\frac{\sqrt3}{2}.
\]
Em particular, o limite superior universal demonstrado anteriormente não é atingido por uma trajetória admissível.

**Atenção:** isso não prova que \(A_6<\sqrt3/2\). O supremo pode ser igual ao limite sem ser atingido.

## Demonstração

Suponha, por contradição, que uma trajetória admissível satisfaça
\[
a(P)=\frac{\sqrt3}{2}.
\]
Para qualquer trio de índices cujas diferenças sejam todas pelo menos 2, os três pares pertencem ao conjunto que define o mínimo de \(a(P)\). Logo, os três senos absolutos são pelo menos \(\sqrt3/2\).

Pelo argumento do círculo projetivo usado no limite superior, três direções com essa propriedade precisam estar igualmente espaçadas no círculo \(\mathbb R/\pi\mathbb Z\), com espaçamento \(\pi/3\).

Considere os quatro trios independentes:
\[
(1,3,5),\quad(1,3,6),\quad(1,4,6),\quad(2,4,6).
\]
Cada trio é formado por segmentos dois a dois não consecutivos. Portanto, cada trio deve ter suas três direções igualmente espaçadas.

Um conjunto de três direções equiespaçadas no círculo projetivo fica unicamente determinado por quaisquer duas de suas direções: a terceira é o único ponto restante da partição em três partes iguais. Comparando os dois primeiros trios, que compartilham as direções 1 e 3, obtemos
\[
\theta_5\equiv\theta_6\pmod\pi.
\]
Comparando os trios \((1,3,6)\) e \((1,4,6)\), obtemos
\[
\theta_3\equiv\theta_4\pmod\pi.
\]
Comparando \((1,4,6)\) e \((2,4,6)\), obtemos
\[
\theta_1\equiv\theta_2\pmod\pi.
\]

Em particular, \(S_3\) e \(S_4\) têm a mesma direção e, por compartilharem o vértice \(P_3\), estão sobre a mesma reta. Pela admissibilidade, seus interiores não podem se sobrepor; portanto, os interiores dos dois segmentos colineares são disjuntos.

Por outro lado, \(S_1\) e \(S_3\) devem cruzar propriamente, e \(S_1\) e \(S_4\) também devem cruzar propriamente, pois os pares \((1,3)\) e \((1,4)\) são não consecutivos. A direção de \(S_1\) não é paralela à reta de \(S_3,S_4\), pois o trio \((1,3,5)\) é equiespaçado. Assim, a reta de \(S_1\) encontra a reta comum de \(S_3,S_4\) em um único ponto.

Para cruzar propriamente ambos os segmentos, esse único ponto teria de pertencer simultaneamente aos interiores de \(S_3\) e \(S_4\), contradizendo a disjunção desses interiores.

A contradição prova que nenhuma trajetória admissível atinge \(\sqrt3/2\). \(\square\)

## Classificação

- **Demonstrado:** o limite universal \(A_6\le\sqrt3/2\).
- **Demonstrado:** nenhuma trajetória admissível atinge esse limite.
- **Ainda em aberto:** se \(A_6=\sqrt3/2\) como supremo não atingido, ou se existe uma constante \(c<\sqrt3/2\) que seja limite superior melhor.
- **Ainda em aberto:** construir uma família admissível com \(a(P)\to\sqrt3/2\), ou provar que tal família não existe.

A prova usa a condição de não sobreposição colinear da admissibilidade. Se a definição formal vigente no projeto restringir essa condição apenas a pares não consecutivos, será necessário revisar esse ponto antes de considerar o teorema fechado.
