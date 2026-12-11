# M=8 — eliminação do ramo Z=0, W=-U por confronto dos pares (4,6) e (5,7)

**Classificação:** obstrução algébrica rigorosa dentro do esqueleto-limite e da expansão perturbativa fixados. Este resultado elimina o ramo inteiro \(Z=0, W=-U, U\ne0\), incluindo as fronteiras \(A=0\) e \(A=U\). Não elimina outros esqueletos-limite ou outros ramos de degeneração.

## 1. Hipóteses e notação

Usamos
\[
A=a+q,\quad R=r-a,\quad U=A-c,\quad W=c-R,\quad Z=A-R.
\]
No ramo considerado:
\[
Z=0,\qquad W=-U,\qquad U\ne0.
\]
Logo \(R=A\), \(r=2a+q\), e os vetores de primeira ordem dos vértices 4, 5 e 6 são
\[
U_4=(a,A),\quad U_5=(a,c),\quad U_6=(a,A).
\]
Escreva
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i+O(\varepsilon^3),
\qquad V_i=(v_{ix},v_{iy}),
\]
e defina
\[
d=v_{4x}-v_{6x}.
\]
Para o par \((i,j)\), os quatro determinantes são
\[
\Delta_{ij}=(
[P_{i-1},P_i,P_{j-1}],
[P_{i-1},P_i,P_j],
[P_{j-1},P_j,P_{i-1}],
[P_{j-1},P_j,P_i]).
\]
Cruzamento próprio requer \(\Delta_1\Delta_2<0\) e \(\Delta_3\Delta_4<0\).

## 2. Condição imposta pelo par (4,6)

A expansão dominante no ramo é:
\[
\begin{aligned}
\Delta_{46,1}&=2U\varepsilon+O(\varepsilon^2),\\
\Delta_{46,2}&=-2(v_{4x}-v_{4y}-v_{6x}+v_{6y})\varepsilon^2+O(\varepsilon^3),\\
\Delta_{46,3}&=-2U\varepsilon+O(\varepsilon^2),\\
\Delta_{46,4}&=-U d\,\varepsilon^3+O(\varepsilon^4).
\end{aligned}
\]
Como \(U\ne0\), o teste do segundo par de extremos fornece
\[
\Delta_{46,3}\Delta_{46,4}
=2U^2d\,\varepsilon^4+O(\varepsilon^5)<0.
\]
Portanto, necessariamente
\[
\boxed{d<0.}
\]

## 3. Condição imposta pelo par (5,7)

O par \((5,7)\) também é não consecutivo e, portanto, precisa cruzar propriamente. Sua expansão no mesmo ramo é:
\[
\begin{aligned}
\Delta_{57,1}&=-Ud\,\varepsilon^3+O(\varepsilon^4),\\
\Delta_{57,2}&=U\varepsilon+O(\varepsilon^2),\\
\Delta_{57,3}&=(d+v_{4y}-v_{6y})\varepsilon^2+O(\varepsilon^3),\\
\Delta_{57,4}&=-U\varepsilon+O(\varepsilon^2).
\end{aligned}
\]
O teste do primeiro par de extremos exige
\[
\Delta_{57,1}\Delta_{57,2}
=-U^2d\,\varepsilon^4+O(\varepsilon^5)<0.
\]
Como \(U^2>0\), segue
\[
\boxed{d>0.}
\]

## 4. Contradição

Os dois pares exigem simultaneamente
\[
d<0\qquad\text{e}\qquad d>0,
\]
o que é impossível.

Assim, não existe família admissível suficientemente próxima desse esqueleto-limite que satisfaça as condições de cruzamento próprio para todos os pares não consecutivos, no ramo
\[
\boxed{Z=0,\ W=-U,\ U\ne0.}
\]

Em particular, as duas fronteiras anteriormente analisadas,
\(A=0\) e \(A=U\), ficam eliminadas como casos particulares. A compatibilidade local relatada no documento
\texttt{auditoria\_compatibilidade\_local\_fronteiras\_A\_zero\_A\_igual\_U.md}
era apenas para um subconjunto de pares; o par omitido \((5,7)\) fornece a obstrução decisiva. Portanto, aquela conclusão de sobrevivência local deve ser considerada superada por este confronto completo.

## 5. Limite lógico e continuidade

A conclusão é específica ao esqueleto-limite representativo e ao ramo de primeira ordem \(Z=0,W=-U\ne0\). Ela não prova que \(A_8<\sqrt2/2\), porque outros padrões de colapso ou outros ramos ainda precisam ser classificados.

Próximo passo: retomar a árvore de casos de colapso de M=8 e testar os ramos não cobertos por \(Z=0,W=-U\ne0\), sem reutilizar como viáveis as fronteiras \(A=0\) e \(A=U\) agora eliminadas.
