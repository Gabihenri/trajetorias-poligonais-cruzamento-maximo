# Demonstração geral da existência de trajetórias com cruzamento máximo

**Estado:** teorema demonstrado por construção explícita cúbica e exclusão algébrica de concorrência tripla.  
**Escopo:** máximo combinatório de cruzamentos. Não trata o funcional angular a(P) nem os supremos A_M.

## Teorema

Para todo inteiro M≥3, existe uma trajetória poligonal de M segmentos, com vértices de coordenadas inteiras, tal que:
1. todo par de segmentos não consecutivos se cruza propriamente;
2. todos os pontos de cruzamento são distintos.

Logo, a trajetória realiza
\[
Q(M)=\binom{M-1}{2}=\frac{(M-1)(M-2)}2
\]
cruzamentos próprios distintos, o máximo possível.

## 1. Construção explícita

Fixe M≥3 e ponha
\[
\lambda=\frac1{10M^3},\qquad
C_k=(k,k^2+\lambda k^3),\quad k=0,1,\ldots,M.
\]
Visite os pontos na ordem dos índices pares seguida dos índices ímpares:
\[
0,2,4,\ldots,\quad 1,3,5,\ldots
\]
com truncamento natural até M. Equivalentemente, se E=⌊M/2⌋+1,
\[
r_{2a}=a,\qquad r_{2a+1}=E+a
\]
para os índices válidos, e P_i=C_{r_i}.

Multiplicando todas as coordenadas por 10M³, obtemos a construção inteira
\[
\boxed{X_k=10M^3k,\qquad Y_k=10M^3k^2+k^3.}
\]
A homotetia não altera incidências, cruzamentos nem distinção dos pontos.

## 2. Convexidade estrita e cruzamentos próprios

A função f(t)=t²+λt³ tem segunda derivada
\[
f''(t)=2+6λt>0\quad(t\geq0).
\]
Portanto, C_0,...,C_M estão em posição estritamente convexa na ordem de suas abscissas. Em particular, quaisquer quatro índices a<b<c<d determinam um quadrilátero estritamente convexo, e as cordas C_aC_c e C_bC_d, cujas extremidades alternam, cruzam-se no interior de ambas.

As arestas da trajetória par/ímpar têm extremidades alternadas para todo par de arestas não consecutivas. Para explicitar o lema, escreva
\[
e_{2a+1}=C_aC_{E+a},\qquad e_{2a+2}=C_{a+1}C_{E+a}.
\]
Para duas arestas não consecutivas, os quatro casos de paridade dão:
- ímpar/ímpar, b>a: a<b<E+a<E+b;
- par/par, b>a: a+1<b+1<E+a<E+b;
- ímpar/par, b≥a+1: a<b+1<E+a<E+b;
- par/ímpar, b≥a+2: a+1<b<E+a<E+b.

Assim, todos os pares não consecutivos se cruzam propriamente.

## 3. Determinante de concorrência de três cordas

Considere três cordas com extremos inteiros (u_i,v_i), i=1,2,3, distintos dois a dois, em {0,...,M}. Defina
\[
s_i=u_i+v_i,\qquad p_i=u_iv_i,\qquad q_i=s_i^2-p_i.
\]
A reta-suporte que une (u,u²+λu³) e (v,v²+λv³), dividida pelo fator não nulo v−u, tem vetor de coeficientes
\[
(-s-λq,\ 1,\ p(1+λs)).
\]
Logo, o determinante das três retas normalizadas é
\[
D(λ)=D_0(1+λS)+λ^2D_2,\qquad S=s_1+s_2+s_3,
\]
onde
\[
D_0=-(s_1-s_2)(p_3-p_1)+(s_1-s_3)(p_2-p_1),
\]
\[
D_2=(q_2-q_1)(p_3s_3-p_1s_1)
 -(q_3-q_1)(p_2s_2-p_1s_1).
\]
A concorrência das três retas equivale a D(λ)=0.

Como os extremos são inteiros,
\[
D_0\in\mathbb Z.
\]
Além disso, 0≤s_i≤2M, 0≤q_i≤4M² e 0≤p_is_i≤2M³. Portanto,
\[
|q_j-q_i|≤4M²,\qquad
|p_js_j-p_is_i|≤2M³.
\]
Cada produto na expressão de D₂ tem módulo no máximo 8M⁵, e assim
\[
\boxed{|D_2|≤16M^5.}
\]

## 4. Exclusão da concorrência quando D₀≠0

Se D₀≠0, sua integralidade implica |D₀|≥1. Como S≥0 e λ>0,
\[
|D_0(1+λS)|≥1.
\]
Para λ=1/(10M³), a estimativa anterior fornece
\[
|λ²D_2|≤\frac{16M^5}{100M^6}
=\frac4{25M}<1.
\]
O termo quadrático não pode cancelar o termo principal. Consequentemente,
\[
D(λ)\ne0.
\]

## 5. Exclusão da concorrência quando D₀=0

Suponha agora que as três cordas se cruzem duas a duas e tenham seis extremos distintos. Ordene os extremos como
\[
a<b<c<d<e<f.
\]
O cruzamento par a par força o emparelhamento
\[
(a,d),\quad(b,e),\quad(c,f).
\]
Defina os cinco gaps positivos
\[
x=b-a,\quad y=c-b,\quad z=d-c,\quad
w=e-d,\quad v=f-e.
\]
Em tais variáveis, a expressão de D₀ é
\[
D_0=v(wy-xz)+wy(w+x+y+z).
\]
Se D₀=0, então
\[
xz-wy>0,\qquad
v=\frac{wy(w+x+y+z)}{xz-wy}.
\]
Substituindo esta relação na expressão de D₂ e simplificando, obtém-se a identidade racional exata
\[
\boxed{
D_2=
\frac{wxyz(w+x)(w+z)(x+y)(y+z)(w+x+y+z)}
{(xz-wy)^2}>0.
}
\]
Logo, para λ>0,
\[
D(λ)=λ²D_2>0.
\]
A concorrência também é impossível no caso degenerado D₀=0.

Os casos D₀=0 e D₀≠0 cobrem todas as possibilidades. Portanto, três cordas mutuamente cruzantes, com seis extremos distintos, nunca têm retas-suporte concorrentes para o parâmetro λ escolhido.

## 6. Distinção de todos os pontos de cruzamento

Suponha que dois pares distintos de arestas não consecutivas se cruzem no mesmo ponto. As retas-suporte de pelo menos três arestas distintas passam então por esse ponto.

Se as três arestas têm seis extremos distintos, elas se cruzam duas a duas nesse ponto e a concorrência foi excluída pelas Seções 3–5.

Se duas dessas arestas compartilham um extremo, elas são adjacentes na trajetória e sua interseção é o vértice comum. A terceira reta passaria por esse vértice e pelos dois extremos da terceira aresta. Esses três pontos distintos da curva estritamente convexa seriam colineares, o que é impossível: para três abscissas distintas, a estrita convexidade coloca o ponto intermediário estritamente abaixo da corda que une os outros dois.

Portanto, todos os pontos de cruzamento são distintos.

## 7. Contagem e conclusão

Há M arestas e M−1 pares de arestas consecutivas. O número de pares não consecutivos é
\[
\binom M2-(M-1)=\frac{(M-1)(M-2)}2.
\]
Todos esses pares se cruzam propriamente e seus pontos são distintos. A construção inteira explícita atinge, portanto, Q(M) para todo M≥3. \(\square\)

## 8. Limites e classificação

- **Teorema combinatório:** a construção acima prova existência para todo M≥3.
- **Coordenadas explícitas:** X_k=10M³k e Y_k=10M³k²+k³; o maior valor absoluto das coordenadas é O(M⁵).
- **Evidência computacional auxiliar:** o verificador com Fraction reportou aprovação para M=3,...,150. Essa auditoria finita é complementar, não é a base da prova universal.
- **Separação de temas:** nada nesta demonstração prova ou implica uma fórmula para o funcional angular a(P) ou A_M.
- A prova genérica por perturbações racionais foi substituída como argumento principal por esta construção explícita; não é necessária para o teorema aqui demonstrado.


## 9. Corolário: redução do crescimento das coordenadas — 10/12/2026

A escolha λ=1/(10M³) não é necessária para a prova. Mantendo a estimativa já demonstrada |D₂|≤16M⁵, escolha n=ceil(5M^(5/2)) e λ=1/n. Então |λ²D₂|≤16/25<1, enquanto, se D₀≠0, |D₀(1+λS)|≥1. O caso D₀=0 continua dando D₂>0 para qualquer λ>0. Logo toda a prova de não concorrência permanece válida.

Após multiplicar por n, as coordenadas inteiras são X_k=nk e Y_k=nk²+k³. Como n=O(M^(5/2)), o máximo é Y_M=nM²+M³=O(M^(9/2)). Portanto, o teorema combinatório admite construção inteira com crescimento máximo O(M^(9/2)), em substituição ao limite O(M⁵) da escolha anterior. Não se afirma optimalidade dessa ordem. Derivação completa: refinamento_coordenadas_O_M_9_2.md.
