# M=6 — estabilidade angular perto de √3/2

Data: 10/12/2026  
Dependência: `limite_superior_A6_raiz3_2.md` e `nao_atingibilidade_limite_raiz3_2.md`.

## Teorema de estabilidade

Se uma trajetória admissível de seis segmentos satisfaz
\[
a(P)\geq\frac{\sqrt3}{2}-\varepsilon,
\qquad
0\leq\varepsilon<\frac{\sqrt3-\sqrt2}{2},
\]
então, para os três pares consecutivos,
\[
\boxed{
d_\pi(\theta_1,\theta_2),d_\pi(\theta_3,\theta_4),d_\pi(\theta_5,\theta_6)
\leq 6\varepsilon.
}
\]
Aqui \(d_\pi\) é a distância angular projetiva em radianos, com valores em \([0,\pi/2]\).

## Lema geométrico

Se três pontos no círculo \(\mathbb R/\pi\mathbb Z\) têm distância projetiva entre quaisquer dois pelo menos \(\alpha>\pi/4\), então, fixados dois pontos, qualquer terceira posição que satisfaça as mesmas duas restrições está contida em um único arco de comprimento no máximo \(\pi-3\alpha\).

**Prova.** Seja \(d\) a distância projetiva entre os dois pontos fixados. Como os três pontos têm separações projetivas pelo menos \(\alpha\), cada um dos três arcos consecutivos entre eles tem comprimento pelo menos \(\alpha\). Como \(\alpha>\pi/4\), a soma de quaisquer dois desses arcos é maior que \(\pi/2\). Portanto, o arco menor entre os dois pontos fixados é necessariamente um único arco consecutivo, de comprimento \(d\); o arco complementar é a soma dos outros dois. Assim,
\[
\alpha\leq d\leq\pi-2\alpha.
\]
Como \(\alpha>\pi/4\), temos \(d<\pi/2\), e o arco menor entre os dois pontos não pode conter a terceira posição: qualquer ponto desse arco está a distância no máximo \(d/2<\pi/4<\alpha\) de uma das extremidades. A terceira posição deve estar no arco maior. Para manter distância pelo menos \(\alpha\) de ambas as extremidades, ela fica no arco obtido removendo trechos de comprimento \(\alpha\) em cada ponta. O comprimento restante é
\[
\pi-d-2\alpha\leq\pi-3\alpha.
\]
Isso prova o lema. \(\square\)

## Prova do teorema

Defina
\[
\alpha=\arcsin\left(\frac{\sqrt3}{2}-\varepsilon\right).
\]
A hipótese sobre \(\varepsilon\) garante \(\alpha>\pi/4\). Como \(a(P)\) é o mínimo dos senos absolutos para pares não consecutivos, em cada trio de índices dois a dois não consecutivos as três distâncias projetivas são pelo menos \(\alpha\).

Aplique o lema aos trios \((1,3,5)\) e \((1,3,6)\). Eles compartilham as direções 1 e 3; logo as posições possíveis das direções 5 e 6 pertencem ao mesmo arco de comprimento no máximo \(\pi-3\alpha\). Portanto,
\[
d_\pi(\theta_5,\theta_6)\leq\pi-3\alpha.
\]
Aplicações análogas aos trios \((1,3,6),(1,4,6)\), e depois \((1,4,6),(2,4,6)\), dão
\[
d_\pi(\theta_3,\theta_4)\leq\pi-3\alpha,
\quad
d_\pi(\theta_1,\theta_2)\leq\pi-3\alpha.
\]

Finalmente, escreva
\[
\delta=\frac\pi3-\alpha
=\arcsin\frac{\sqrt3}{2}
-\arcsin\left(\frac{\sqrt3}{2}-\varepsilon\right).
\]
Pelo teorema fundamental do cálculo e pelo fato de \(f'(x)=1/\sqrt{1-x^2}\leq2\) no intervalo considerado,
\[
0\leq\delta
=\int_{\sqrt3/2-\varepsilon}^{\sqrt3/2}
\frac{dx}{\sqrt{1-x^2}}
\leq2\varepsilon.
\]
Assim,
\[
\pi-3\alpha=3\delta\leq6\varepsilon.
\]
Concluímos a estimativa anunciada. \(\square\)

## Interpretação e limites

- **Demonstrado:** a proximidade angular ao limite força os três pares consecutivos a serem quase paralelos, com erro no máximo \(6\varepsilon\) radianos.
- **Não demonstrado:** que tal família de trajetórias admissíveis exista para todo \(\varepsilon>0\).
- **Não demonstrado:** que o limite superior seja o próprio supremo \(A_6\).
- A estimativa é necessária, não suficiente: não garante que as posições dos vértices e os cruzamentos próprios possam ser realizados simultaneamente.

A constante 6 é uma estimativa explícita obtida por desigualdade elementar; não se afirma que seja ótima.
