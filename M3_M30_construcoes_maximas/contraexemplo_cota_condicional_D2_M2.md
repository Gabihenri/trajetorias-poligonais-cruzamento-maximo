# Contraexemplo a uma cota condicional quadrática para D2

**Data:** 10/12/2026  
**Escopo:** determinante normalizado da construção cúbica; resultado combinatório auxiliar.  
**Status:** identidade algébrica exata; não é uma cota inferior para o tamanho ótimo das coordenadas.

## 1. Pergunta investigada

Tentou-se obter uma estimativa universal da forma
\[
|D_2|\le C M^2|D_0|,
\]
com constante absoluta C, para três cordas mutuamente cruzantes com seis extremos inteiros distintos em um intervalo de comprimento M. Uma estimativa assim permitiria escolher \(\lambda\) em escala da ordem de \(M^{-1}\), potencialmente reduzindo o expoente das coordenadas.

A família abaixo mostra que essa estimativa, nessa forma, é falsa.

## 2. Gaps e família

Para os extremos ordenados \(a<b<c<d<e<f\), use o emparelhamento de cordas
\((a,d),(b,e),(c,f)\) e os gaps positivos
\[
x=b-a,\quad y=c-b,\quad z=d-c,\quad
w=e-d,\quad v=f-e.
\]
As expressões normalizadas são
\[
D_0=v(wy-xz)+wy(w+x+y+z)
\]
e, para \(D_2\), a expressão polinomial obtida da definição por \(s_i,p_i,q_i\) no documento geral.

Considere, para todo inteiro \(t\ge1\),
\[
\boxed{x=1,\quad y=t,\quad z=t+1,\quad w=1,\quad
v=2t^2+3t+1.}
\]
Então
\[
xz-wy=(t+1)-t=1,
\]
e substituindo na expressão de \(D_0\):
\[
D_0=v(-1)+t(1+1+t+t+1)=-1.
\]
O comprimento do intervalo entre o primeiro e o último extremo é
\[
M=x+y+z+w+v=2t^2+5t+4.
\]

A substituição exata na expressão normalizada de \(D_2\) dá
\[
\boxed{D_2=(2t+3)(4t^5+18t^4+32t^3+25t^2+t-8).}
\]
Em particular, \(D_2=8t^6+O(t^5)\), enquanto \(|D_0|=1\) e \(M=2t^2+O(t)\).

Logo
\[
\frac{|D_2|}{M^2|D_0|}\sim 2t^2\longrightarrow\infty.
\]
Não existe constante absoluta C tal que \(|D_2|\le C M^2|D_0|\) para todas essas triplas de cordas.

## 3. Verificação concreta

Para \(t=1\), os gaps são \((1,1,2,1,6)\), o intervalo tem comprimento \(M=10\), \(D_0=-1\) e \(D_2=\,\)valor dado pela fórmula fechada. A família é integral e preserva os seis extremos distintos e o emparelhamento de cruzamento.

## 4. O que foi e não foi demonstrado

**Demonstrado:** a proposta de uma cota universal quadrática \(|D_2|=O(M^2|D_0|)\) é falsa, mesmo restringindo às três cordas mutuamente cruzantes com extremos distintos.

**Não demonstrado:**
- uma cota condicional ótima de outra ordem;
- uma cota universal \(O(M^3|D_0|)\) ou qualquer alternativa;
- que o expoente \(9/2\) das coordenadas seja ótimo;
- que a família de gaps acima corresponda a uma tripla específica de arestas da permutação par/ímpar usada na construção universal para cada M.

A conclusão limita uma estratégia de prova; não altera o teorema combinatório nem a escolha atualmente demonstrada \(n=\lceil4M^{5/2}\rceil\).

## 5. Próxima direção

Investigar cotas condicionais com hipóteses adicionais decorrentes da estrutura de arestas da permutação par/ímpar, em vez de supor que a condição de cruzamento mútuo das três cordas, isoladamente, seja suficiente.
