# M8 — exclusão do ramo totalmente degenerado por quatro cruzamentos

## Teorema local

Considere o esqueleto-limite
\[
P_0^*=(-1,0),\ P_1^*=(1,0),\ P_2^*=(0,0),\ P_3^*=(2,2),
\]
\[
P_4^*=P_5^*=P_6^*=(0,0),\quad
P_7^*=(1,-1),\quad P_8^*=(-1,1).
\]
Suponha que
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i+O(\varepsilon^3),
\]
com a parametrização do ramo totalmente degenerado, após as normalizações:
\[
\begin{aligned}
U_0&=(0,0),& U_1&=(x_1,0),& U_2&=(b,0),\\
U_3&=(x_3,x_3-a),&
U_4&=U_5=U_6=(a,0),\\
U_7&=(x_7,a-x_7),&
U_8&=(x_8,a-x_8).
\end{aligned}
\]
Então não existe trajetória admissível com essa expansão.

**Atenção:** não é necessário supor \(U_i=0\). Os parâmetros \(x_1,b,x_3,a,x_7,x_8\) podem ser arbitrários.

## Prova

Defina \(m=(v_{0y}+v_{1y})/2\). Para o cruzamento entre \(S_1\) e \(S_j\), os determinantes
\[
\Delta_1^{(j)}=[P_0,P_1,P_{j-1}],\qquad
\Delta_2^{(j)}=[P_0,P_1,P_j]
\]
devem satisfazer \(\Delta_1^{(j)}\Delta_2^{(j)}<0\).

A substituição da parametrização geral dos vetores \(U_i\) fornece:

| Par | Primeiro determinante | Segundo determinante |
|---|---|---|
| (1,4) | \(4+O(\varepsilon)\) | \(2(v_{4y}-m)\varepsilon^2+O(\varepsilon^3)\) |
| (1,5) | \(2(v_{4y}-m)\varepsilon^2+O(\varepsilon^3)\) | \(2(v_{5y}-m)\varepsilon^2+O(\varepsilon^3)\) |
| (1,6) | \(2(v_{5y}-m)\varepsilon^2+O(\varepsilon^3)\) | \(2(v_{6y}-m)\varepsilon^2+O(\varepsilon^3)\) |
| (1,7) | \(2(v_{6y}-m)\varepsilon^2+O(\varepsilon^3)\) | \(-2+O(\varepsilon)\) |

As desigualdades estritas impõem sucessivamente:
\[
v_{4y}<m,\qquad v_{5y}>m,\qquad
v_{6y}<m,qquad v_{6y}>m.
\]
Contradição.

Portanto,
\[
\boxed{\text{O ramo totalmente degenerado deste esqueleto-limite está eliminado.}}
\]

## Escopo

1. A prova vale para todos os parâmetros de primeira ordem exibidos, não apenas para a fatia \(U_i=0\).
2. Usa somente uma das duas condições de lados opostos de cada cruzamento.
3. É local ao esqueleto-limite especificado; não elimina outros padrões de colapso possíveis para M=8.
4. Pressupõe uma expansão regular até segunda ordem. Para sequências sem expansão de Taylor, ainda é preciso justificar a extração de uma escala/subsequência equivalente.

A substituição simbólica dos vetores gerais \(U_i\) confirma que os coeficientes dominantes não dependem de \(x_1,b,x_3,a,x_7,x_8\). O script reprodutor está em M8/verificar_cadeia_quatro_cruzamentos_ramo_degenerado.py.
