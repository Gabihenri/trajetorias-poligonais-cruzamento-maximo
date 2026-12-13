# M26 — resultado exato demonstrado

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

\[
\boxed{A_{26}=\sin(\pi/13)}
\]
e o supremo não é atingido.

## Família admissível

Para \(h=\pi/13\), \(k=0,\ldots,12\):
\[
\theta_{2k+1}=kh,\qquad \theta_{2k+2}=kh+\varepsilon,
\quad 0<\varepsilon<h,
\]
com offsets \(c_i=3(-1)^{i-1}\). Todos os suportes são tangentes ao mesmo círculo de raio 3.

Os vértices internos são interseções de suportes consecutivos; os extremos usam parâmetros tangenciais \(+30\) em \(A_0\) e \(-30\) em \(B_{12}\).

A ordem circular das normais tangenciais prova que, em cada suporte, os cruzamentos com suportes não consecutivos ficam entre os dois vértices adjacentes. Nos dois suportes terminais, a única margem adicional necessária é \(3\cot(\pi/26)<30\), verificada por aritmética racional. Não há paralelismo para \(0<\varepsilon<h\), e três tangentes distintas ao círculo não podem ser concorrentes. Portanto a família é admissível.

As direções no círculo projetivo aparecem na ordem
\[
A_0,B_0,A_1,B_1,\ldots,A_{12},B_{12}.
\]
A menor separação angular não consecutiva é \(h-\varepsilon\), realizada por \(S_{26},S_1\). Logo
\[
a(P_\varepsilon)=\sin(h-\varepsilon)\to\sin h.
\]
A cota superior vem dos 13 segmentos ímpares. A prova de não atingibilidade usa a diferença de fase dos dois 13-gonos regulares e, na fase coincidente, o emparelhamento adjacente que força dois segmentos colineares consecutivos.

## Arquivos

- Teorema: M26/teorema_A26_supremo_sin_pi_13.md
- Verificador: M26/verificadores/verificar_M26_familia_tangencial.py
- Workflow: .github/workflows/verify-m26.yml

CI Python 3.13: PASS — execução 49065499579. O limite racional sin(π/26)>1/10 foi confirmado.

Nenhuma alteração em main.


## Convenção de orientação tangencial — correção de auditoria

A convenção compatível com os extremos \(+30\) em \(A_0\) e \(-30\) em \(B_{12}\) é
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^i(\cos\theta_i,\sin\theta_i).
\]
Com \(X_i(\tau)=3N_i+\tau U_i\), vale \(\tau_{ij}=3\tan(\Delta_{ij}/2)\). O vetor tangente da versão anterior tinha orientação oposta; a fórmula e os extremos do teorema foram auditados com a convenção corrigida.
