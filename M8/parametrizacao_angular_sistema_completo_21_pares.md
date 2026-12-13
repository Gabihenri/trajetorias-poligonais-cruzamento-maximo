# M8 — parametrização angular correta e sistema completo de cruzamentos

## 1. Normalização das direções

Para estudar sequências quase ótimas, fixe os quatro eixos-limite:
[
phi_1=0,quad phi_2=\pi/4,quad
phi_3=\pi/2,quad phi_4=3\pi/4.
]
Escreva cada vetor orientado como:
[
v_i=\sigma_i\ell_i
\begin{pmatrix}
\cos(\phi_{g(i)}+\delta_i)\\
\sin(\phi_{g(i)}+\delta_i)
\end{pmatrix},
quad \ell_i>0,quad \sigma_i\in\{-1,+1\},
]
onde:
[
g(1)=g(2)=1,quad
g(3)=g(4)=2,quad
g(5)=g(6)=3,quad
g(7)=g(8)=4.
]
A quase otimalidade exige (delta_i\to0) para todos i. Os sinais (sigma_i) não podem ser descartados: direções são consideradas módulo (pi), mas a ordem dos vértices depende dos vetores orientados.

Uma rotação fixa pode ser usada para pôr (phi_1=0); a reflexão permite escolher o sentido positivo de (phi_2).

## 2. Fórmula universal de interseção

Defina (P_0=0) e:
[
P_k=\sum_{r=1}^k v_r.
]
Para (i<j), ponha:
[
R_{ij}=P_{j-1}-P_{i-1}
=\sum_{r=i}^{j-1}v_r.
]
Se ([v_i,v_j]\ne0), os suportes de (S_i,S_j) intersectam-se nos parâmetros:
[
\boxed{s_{ij}=\frac{[R_{ij},v_j]}{[v_i,v_j]},qquad
t_{ij}=\frac{[R_{ij},v_i]}{[v_i,v_j]}.}
]
O par cruza propriamente se e somente se:
[
\boxed{0<s_{ij}<1,\qquad0<t_{ij}<1.}
]
Essa fórmula cobre todos os pares sem consecutividade; não depende de coordenadas absolutas dos vértices.

## 3. Lista exata dos 21 pares obrigatórios

Os pares não consecutivos são:
[
(1,3),(1,4),(1,5),(1,6),(1,7),(1,8),
]
[
(2,4),(2,5),(2,6),(2,7),(2,8),
]
[
(3,5),(3,6),(3,7),(3,8),
]
[
(4,6),(4,7),(4,8),
]
[
(5,7),(5,8),(6,8).
]
Todos devem satisfazer as duas desigualdades de interioridade. A lista tem (inom{7}{2}=21) pares.

## 4. Restrição de sinais no limite

No padrão angular-limite, os determinantes entre grupos distintos têm sinais determinados pelos eixos orientados:
[
[d_1,d_2]>0,quad[d_1,d_3]>0,quad[d_1,d_4]>0,
]
[
[d_2,d_3]>0,quad[d_2,d_4]>0,quad[d_3,d_4]>0,
]
com valores (1,1,1/sqrt2,1/sqrt2,1,1/sqrt2), respectivamente, para os representantes acima. Os sinais reais de ([v_i,v_j]) são então multiplicados por (sigma_isigma_j).

Os parâmetros (s_{ij},t_{ij}) dependem também das somas parciais (R_{ij}). Logo, escolher sinais que façam os denominadores positivos não basta; as 42 desigualdades de interioridade precisam ser satisfeitas simultaneamente.

## 5. Teste de consistência no padrão angular exato

Se (delta_i=0) para todo i e os comprimentos (ell_i) são positivos, a condição de todos os 21 cruzamentos pode ser testada por um sistema finito de desigualdades em (ell_i) e (sigma_i). Uma busca numérica exploratória sobre sinais e comprimentos não encontrou solução, mas isso não é prova e não é usado como resultado.

O problema principal continua sendo mais sutil: uma sequência quase ótima pode ter (delta_i\to0) enquanto alguns comprimentos tendem a zero ou infinito após normalização. Portanto, a inviabilidade no padrão exato, se provada, não excluiria automaticamente sequências quase ótimas degeneradas.

## 6. Próximo passo matemático

1. Classificar os (2^8) padrões de sinais (sigma), eliminando aqueles incompatíveis com as desigualdades de cruzamento já no limite não degenerado.
2. Para cada padrão sobrevivente, usar as fórmulas (s_{ij},t_{ij}) para obter desigualdades de comprimentos.
3. Separar casos em que (ell_i) têm limite positivo e casos degenerados, usando normalização compacta.
4. Só então voltar à prova de não atingibilidade do supremo.

## Status

Este documento estabelece a parametrização universal e a lista completa das restrições. Não afirma uma classificação concluída dos sinais nem uma prova de impossibilidade.
