# M8 — redução das condições de S1 e S2 e eliminação de U

## 1. Interseções de S1 com S4,...,S8

Na parametrização:
[
X_j=(-s_j,0),quad s_j=q_jr_j>0,
]
e (S_j) contém (X_j) no interior quando (0\in I_j). Os sinais já obtidos,
[
H_3<0, H_4>0, H_5<0, H_6>0, H_7<0, H_8>0,
]
garantem (0\in I_j) para (j=4,5,6,7,8). Para que (X_j) esteja no interior de (S_1), cujo intervalo horizontal é ((-U,0)), basta:
[
U>s_j.
]
Logo, conjuntamente:
[
U>\max_{4\le j\le8}s_j.
]
Para que os cinco pontos de cruzamento sobre (S_1) sejam distintos, é necessário e suficiente neste ramo que os (s_4,\ldots,s_8) sejam dois a dois distintos.

## 2. Interseções de S2 com S4,...,S8

Os pontos são (Y_j=(-q_j\cos\delta,q_j)). A condição (Y_j\in\operatorname{int}(S_2)) é:
[
0<q_j<V.
]
A condição de que (Y_j) também pertença ao interior de (S_j) é (q_j\in I_j). Explicitamente:
[
H_4>q_4,quad H_4>q_5,quad
H_5<q_6<H_6,quad
H_7<q_7<H_6,quad
H_7<q_8<H_8,
]
com a condição adicional (H_5<q_5<H_4). Reunindo:
[
H_5<q_5<H_4,quad
H_5<q_6<H_6,quad
H_7<q_7<H_6,quad
H_7<q_8<H_8,quad
H_3<q_4<H_4.
]
As condições de sinal anteriormente registradas são necessárias, mas não substituem todas essas inclusões. Para que os cinco cruzamentos sobre (S_2) sejam distintos, exigir (q_4,\ldots,q_8) dois a dois distintos.

## 3. Cruzamento adicional S1 com S3

O suporte de (S_3), na coordenada ((x,H)), é
[
x_3(H)=x_3+\frac{-V\cos\delta-x_3}{V-H_3}(H-H_3),
quad x_3=-s_4+H_3(r_4-\cos\delta).
]
Na altura (H=0), a interseção com o suporte de (S_1) é
[
x_{31}=\frac{V(H_3r_4-s_4)}{V-H_3}.
]
Como (H_3<0), (r_4,s_4,V>0), temos (x_{31}<0). Para que esse ponto esteja no interior de (S_1), cujo extremo esquerdo é (-U), é necessário e suficiente:
[
U>\frac{V(s_4-H_3r_4)}{V-H_3}.
]
Além disso, para que esteja no interior de (S_3), a altura zero deve pertencer ao intervalo vertical de (S_3), o que é garantido por (H_3<0<V).

## 4. Eliminação exata de U

As condições envolvendo (U) reduzem-se a um único limite inferior:
[
\boxed{
U>
\max\left\{
s_4,s_5,s_6,s_7,s_8,
\frac{V(s_4-H_3r_4)}{V-H_3}
\right\}.
}
]
Assim, para qualquer (V>0), existe (U) suficientemente grande que satisfaz essas condições de interioridade, desde que os pontos (X_j) sejam distintos e o restante do sistema geométrico seja viável. Portanto, (U) não impõe uma obstrução superior neste ramo; pode ser eliminado do sistema por projeção, preservando o limite inferior acima como condição de reconstrução.

## 5. Limites lógicos

Este documento organiza apenas as condições dos cruzamentos S1-S3 e S1/S2 com os segmentos finais, dentro da parametrização indicada. Ainda devem ser verificados os cruzamentos S2-S3? Eles são consecutivos e não são exigidos; os pares não consecutivos restantes já incluem S3-Sj e os seis pares finais. Também permanecem as condições de pontos de cruzamento distintos e ausência de concorrências triplas em toda a trajetória.
