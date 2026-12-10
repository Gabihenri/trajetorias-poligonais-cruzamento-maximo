# Proposição — cálculo completo de A_4

## Enunciado

Para trajetórias admissíveis com quatro segmentos,
\[
A_4=1,
\]
mas o supremo não é atingido.

A família abaixo fornece uma sequência admissível cujo funcional tende a 1:
\[
\begin{aligned}
P_0&=(2,-2d),&P_1&=(0,0),\
P_2&=(1,d),&P_3&=(1,-3d),\
P_4&=(1-d^2,3d),
\end{aligned}
\qquad 0<d<\frac13.
\]

## 1. Segmentos e vetores diretores

Os vetores diretores consecutivos são
\[
\begin{aligned}
w_1&=P_1-P_0=(-2,2d),\\
w_2&=P_2-P_1=(1,d),\\
w_3&=P_3-P_2=(0,-4d),\\
w_4&=P_4-P_3=(-d^2,6d).
\end{aligned}
\]
Para d>0, todos são não nulos; portanto, os quatro segmentos são não degenerados.

Os únicos pares não consecutivos são (S_1,S_3), (S_1,S_4) e (S_2,S_4).

## 2. Verificação exata dos cruzamentos próprios

Parametrize cada segmento por
\[
S_i(u)=P_{i-1}+u(P_i-P_{i-1}),\qquad 0\le u\le1.
\]
Para cada par não consecutivo, resolvemos
\[
P_{i-1}+u w_i=P_{j-1}+v w_j.
\]
O cruzamento é próprio se e somente se a solução satisfaz 0<u<1 e 0<v<1.

### Par (S_1,S_3)

A solução é
\[
u=v=\frac12.
\]
Logo, o cruzamento está estritamente no interior dos dois segmentos. O ponto é
\[
I_{13}=(1,-d).
\]

### Par (S_1,S_4)

A solução é
\[
u=\frac{6+d^2}{2(6-d^2)},\qquad
v=\frac{2}{6-d^2}.
\]
Como 0<d<1/3, temos d²<1/9. Assim, os denominadores são positivos. Além disso:
\[
0<u<1
\iff 6+d^2<12-2d^2
\iff d^2<2,
\]
e
\[
0<v<1\iff 2<6-d^2\iff d^2<4.
\]
Ambas são verdadeiras no intervalo considerado. O ponto é
\[
I_{14}=\left(\frac{3(2-d^2)}{6-d^2},
-\frac{3d(2-d^2)}{6-d^2}\right).
\]

### Par (S_2,S_4)

A solução é
\[
u=\frac{3(2-d^2)}{6+d^2},\qquad
v=\frac{4}{6+d^2}.
\]
Como d²<1/9, os denominadores são positivos. Temos
\[
u>0\quad\text{pois }2-d^2>0,
\]
e
\[
u<1
\iff 6-3d^2<6+d^2
\iff d>0.
\]
Também
\[
0<v<1\iff 4<6+d^2,
\]
o que é verdadeiro. O ponto é
\[
I_{24}=\left(\frac{3(2-d^2)}{6+d^2},
\frac{3d(2-d^2)}{6+d^2}\right).
\]

Portanto, os três pares não consecutivos se cruzam propriamente.

## 3. Distinção dos pontos de cruzamento

As abscissas são
\[
x(I_{13})=1,
\quad
x(I_{14})=\frac{3(2-d^2)}{6-d^2},
\quad
x(I_{24})=\frac{3(2-d^2)}{6+d^2}.
\]
Para 0<d<1/3, o numerador 3(2-d²) é positivo e
\[
6-d^2<6+d^2,
\]
logo
\[
x(I_{14})>x(I_{24}).
\]
Além disso,
\[
\frac{3(2-d^2)}{6-d^2}<1
\]
pois 6-3d²<6-d², e portanto
\[
x(I_{24})<x(I_{14})<1=x(I_{13}).
\]
Os três pontos são distintos. Como existem apenas três pares não consecutivos, não há concorrência tripla entre os cruzamentos exigidos. Não há sobreposição colinear, pois cada par considerado tem um único cruzamento transversal (os produtos vetoriais abaixo são não nulos).

## 4. Seno dos ângulos entre direções não consecutivas

Para vetores não nulos a,b, vale
\[
|\sin\angle(a,b)|=
\frac{|\det(a,b)|}{\|a\|\,\|b\|}.
\]
Aplicando aos três pares:

### Par (1,3)

\[
|\det(w_1,w_3)|=8d,
\quad \|w_1\|=2\sqrt{1+d^2},
\quad \|w_3\|=4d,
\]
portanto
\[
s_{13}(d)=\frac{1}{\sqrt{1+d^2}}.
\]

### Par (1,4)

\[
|\det(w_1,w_4)|=2d(6-d^2),
\]
e
\[
\|w_1\|=2\sqrt{1+d^2},\quad
\|w_4\|=d\sqrt{d^2+36}.
\]
Logo
\[
s_{14}(d)=
\frac{6-d^2}{\sqrt{1+d^2}\sqrt{d^2+36}}.
\]

### Par (2,4)

\[
|\det(w_2,w_4)|=d(6+d^2),
\]
com
\[
\|w_2\|=\sqrt{1+d^2},\quad
\|w_4\|=d\sqrt{d^2+36}.
\]
Logo
\[
s_{24}(d)=
\frac{6+d^2}{\sqrt{1+d^2}\sqrt{d^2+36}}.
\]

Cada uma das três expressões tende a 1 quando d→0⁺. Como
\[
a(P_d)=\min\{s_{13}(d),s_{14}(d),s_{24}(d)\},
\]
e há apenas três termos, segue que
\[
\lim_{d\to0^+}a(P_d)=1.
\]

Por outro lado, para todo d>0,
\[
a(P_d)\le s_{13}(d)=\frac1{\sqrt{1+d^2}}<1.
\]
Assim, nenhum membro desta família atinge 1, embora a família se aproxime de 1.

## 5. Limite superior universal para quatro segmentos

Em qualquer trajetória admissível de quatro segmentos, S_1 e S_3 são não consecutivos e se cruzam propriamente. Portanto, suas direções não são paralelas. Para quaisquer duas direções não paralelas,
\[
|\sin(\theta_1-\theta_3)|\le1.
\]
Como o funcional é o mínimo sobre os três pares não consecutivos,
\[
a(P)\le1.
\]
Logo A_4≤1. A família admissível da Seção 2–4 satisfaz a(P_d)→1, portanto A_4≥1. Concluímos
\[
\boxed{A_4=1.}
\]

## 6. Não atingimento do supremo

Suponha, por contradição, que uma trajetória admissível de quatro segmentos satisfaça a(P)=1. Como o funcional é o mínimo dos três senos absolutos dos pares não consecutivos, necessariamente
\\[
|\\sin(\\theta_1-\\theta_3)|=
|\\sin(\\theta_1-\\theta_4)|=
|\\sin(\\theta_2-\\theta_4)|=1.
\\]
Logo S_1 é perpendicular a S_3 e a S_4; além disso, S_2 é perpendicular a S_4. Portanto, S_1 e S_2 são paralelos entre si.

Como S_1 e S_2 compartilham o vértice P_1 e são não degenerados, suas retas suportes coincidem. Em particular, P_2 pertence à reta suporte de S_1. Mas P_2 é o ponto inicial de S_3. Como S_3 é perpendicular a S_1, as retas suportes de S_1 e S_3 se intersectam unicamente em P_2. Assim, o único ponto de interseção de S_1 e S_3 é P_2, que é uma extremidade de S_3.

Isso contradiz a admissibilidade, que exige que S_1 e S_3 se cruzem propriamente, isto é, em um ponto interior de ambos os segmentos. Portanto, nenhuma trajetória admissível de quatro segmentos pode ter a(P)=1.

Combinando esse fato com A_4=1 demonstrado acima, concluímos que o supremo não é atingido.

## 7. Reprodução computacional

O verificador simbólico está em `M4/verificadores/verificar_A4.py` e requer SymPy. Execute na raiz do repositório:

```bash
python M4/verificadores/verificar_A4.py
```

A lógica do verificador foi executada nesta sessão com SymPy: os três sistemas de interseção, parâmetros, pontos, ordenação das abscissas, expressões dos três senos e seus limites foram conferidos por identidades simbólicas exatas. A execução diretamente em checkout limpo do repositório ainda deve ser registrada separadamente. A prova geométrica de não atingimento está na Seção 6 e não depende do script.

## 8. Classificação epistemológica

| Afirmação | Estado |
|---|---|
| Os três pares não consecutivos cruzam propriamente para 0<d<1/3 | Demonstrado neste arquivo |
| Os três pontos de cruzamento são distintos | Demonstrado neste arquivo |
| a(P_d)→1 | Demonstrado neste arquivo |
| A_4=1 | Demonstrado neste arquivo |
| O supremo A_4 não é atingido por nenhuma trajetória | Demonstrado neste arquivo, Seção 6 |

