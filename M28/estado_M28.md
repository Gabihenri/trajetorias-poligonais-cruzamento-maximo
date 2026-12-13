# M28 — resultado exato por família tangencial

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

\[
\boxed{A_{28}=\sin(\pi/14)}
\]
O supremo não é atingido.

## Família

Para \(h=\pi/14\), \(k=0,\ldots,13\):
\[
\theta_{2k+1}=kh,\qquad \theta_{2k+2}=kh+\varepsilon,\quad 0<\varepsilon<h,
\]
com offsets \(c_i=3(-1)^{i-1}\). Todos os suportes são tangentes ao círculo de raio 3. Os vértices internos são as interseções de suportes consecutivos; os extremos usam os parâmetros tangenciais \(+30\) e \(-30\).

A ordem das normais prova que os cruzamentos não consecutivos ficam entre os vértices nos suportes internos. Nos suportes terminais, todos os cruzamentos não consecutivos têm parâmetro em módulo no máximo \(3\cot(\pi/28)<30\). Três tangentes distintas ao círculo não são concorrentes, e as normais são distintas para \(0<\varepsilon<h\). Portanto a família é admissível.

As direções projetivas aparecem como \(A_0,B_0,\ldots,A_{13},B_{13}\). A menor separação angular não consecutiva é \(h-\varepsilon\), realizada pelo par \(S_{28},S_1\), e
\[
a(P_\varepsilon)=\sin(h-\varepsilon)\to\sin h.
\]
A cota superior vem dos 14 segmentos ímpares. A não atingibilidade é provada por argumento de fase dos dois 14-gonos regulares; fase coincidente força emparelhamento adjacente e contradição com os cruzamentos de \(S_4\) com \(S_1,S_2\).

## Arquivos

- Teorema: M28/teorema_A28_supremo_sin_pi_14.md
- Verificador: M28/verificadores/verificar_M28_familia_tangencial.py
- Workflow: .github/workflows/verify-m28.yml

CI Python 3.13: PASS — execução 49065797686. O verificador confirmou o limite racional 3 cot(π/28)<30. Nenhuma alteração em main.


## Convenção de orientação tangencial — correção de auditoria

Use
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^i(\cos\theta_i,\sin\theta_i),\qquad
X_i(\tau)=3N_i+\tau U_i.
\]
Então \(\tau_{ij}=3\tan(\Delta_{ij}/2)\). A orientação tangencial oposta foi substituída no teorema completo; os extremos \(P_0=X_1(30)\), \(P_{28}=X_{28}(-30)\) ficam consistentes.
