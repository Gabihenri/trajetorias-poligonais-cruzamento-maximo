# M8 — obstrução exata na fatia de perturbação sem termo de primeira ordem

## Resultado

No esqueleto-limite
\[
P_0^*=(-1,0),\ P_1^*=(1,0),\ P_2^*=(0,0),\ P_3^*=(2,2),
\]
\[
P_4^*=P_5^*=P_6^*=(0,0),\quad
P_7^*=(1,-1),\quad P_8^*=(-1,1),
\]
não existe perturbação admissível da forma
\[
P_i(\varepsilon)=P_i^*+\varepsilon^2V_i+O(\varepsilon^3)
\]
que preserve todos os cruzamentos próprios. A impossibilidade já decorre dos quatro pares \((1,4),(1,5),(1,6),(1,7)\).

Este resultado elimina somente a fatia em que todos os vetores de primeira ordem são nulos. Não elimina o ramo totalmente degenerado com vetores de primeira ordem não nulos.

## 1. Convenção

Escreva \(V_i=(v_{ix},v_{iy})\) e defina
\[
m=\frac{v_{0y}+v_{1y}}2.
\]
Para cada par \((i,j)\), os dois primeiros determinantes orientados
\[
\Delta_1=[P_{i-1},P_i,P_{j-1}],\qquad
\Delta_2=[P_{i-1},P_i,P_j]
\]
devem satisfazer
\[
\Delta_1\Delta_2<0.
\]
Basta usar esse primeiro teste de lados opostos; não precisamos dos outros dois determinantes para obter a contradição.

## 2. Par (1,4)

A expansão fornece
\[
\Delta_1=4+O(\varepsilon^2),\qquad
\Delta_2=2(v_{4y}-m)\varepsilon^2+O(\varepsilon^3).
\]
Como \(\Delta_1\Delta_2<0\) para todo \(\varepsilon>0\) suficientemente pequeno, segue
\[
\boxed{v_{4y}<m.}\tag{1}
\]

## 3. Par (1,5)

Aqui
\[
\Delta_1=2(v_{4y}-m)\varepsilon^2+O(\varepsilon^3),
\]
\[
\Delta_2=2(v_{5y}-m)\varepsilon^2+O(\varepsilon^3).
\]
A condição \(\Delta_1\Delta_2<0\), junto de (1), implica
\[
\boxed{v_{5y}>m.}\tag{2}
\]

## 4. Par (1,6)

Analogamente,
\[
\Delta_1=2(v_{5y}-m)\varepsilon^2+O(\varepsilon^3),
\]
\[
\Delta_2=2(v_{6y}-m)\varepsilon^2+O(\varepsilon^3).
\]
Usando (2), a condição de lados opostos força
\[
\boxed{v_{6y}<m.}\tag{3}
\]

## 5. Par (1,7)

Neste par,
\[
\Delta_1=2(v_{6y}-m)\varepsilon^2+O(\varepsilon^3),
\qquad
\Delta_2=-2+O(\varepsilon^2).
\]
A condição \(\Delta_1\Delta_2<0\) exige
\[
\boxed{v_{6y}>m,}\tag{4}
\]
em contradição com (3).

Portanto, não existe perturbação que satisfaça simultaneamente os quatro cruzamentos.

## 6. Conclusão e escopo

\[
\boxed{\text{A fatia }P_i=P_i^*+\varepsilon^2V_i+O(\varepsilon^3)
\text{ está eliminada.}}
\]

A prova é algébrica, estrita e usa apenas quatro dos 21 pares. Ela não depende de busca numérica nem de hipóteses genéricas sobre os demais coeficientes.

**Limitação:** se algum vetor de primeira ordem \(U_i\) não for nulo, os coeficientes dominantes mudam. Esse caso permanece aberto e é o próximo alvo. Também é necessário lembrar que a conclusão é local ao esqueleto-limite especificado, não uma prova global sobre todos os limites possíveis de M=8.


## 7. Ampliação posterior do resultado

A demonstração desta nota foi ampliada: a mesma cadeia de quatro cruzamentos permanece válida para a parametrização geral de primeira ordem do ramo totalmente degenerado, com
\[
U_4=U_5=U_6=(a,0),
\]
e os demais vetores \(U_i\) dados na nota M8/exclusao_ramo_totalmente_degenerado_quatro_cruzamentos.md. Portanto, a hipótese restritiva \(U_i=0\) não é necessária para eliminar esse ramo local.

A referência principal e a verificação simbólica geral são, respectivamente:
- M8/exclusao_ramo_totalmente_degenerado_quatro_cruzamentos.md
- M8/verificar_cadeia_quatro_cruzamentos_ramo_degenerado.py

A conclusão continua restrita ao esqueleto-limite indicado; não é uma classificação de todos os possíveis limites quase ótimos de M=8.
