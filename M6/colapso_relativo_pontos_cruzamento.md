# M=6 — colapso relativo dos cruzamentos sob quase paralelismo consecutivo

Data: 10/12/2026  
Dependência: `estabilidade_angular_perto_raiz3_2.md`.

## Lema exato de interseção

Se duas retas passam por um ponto \(V\), têm direções unitárias \(u,v\), e cruzam uma terceira reta \(T\) nos pontos \(X,Y\), então
\[
|X-Y|=
\frac{d(V,T)\,|\sin(\theta_u-\theta_v)|}
{|\sin(\theta_u-\theta_T)|\,|\sin(\theta_v-\theta_T)|}.
\]

**Demonstração.** Tome coordenadas ortonormais nas quais \(T\) é vertical, \(T:x=0\), e \(V=(h,0)\), onde \(|h|=d(V,T)\). Escreva
\[
u=(\cos a,\sin a),\qquad v=(\cos b,\sin b).
\]
As interseções são
\[
X=(0,-h\tan a),\qquad Y=(0,-h\tan b).
\]
Logo
\[
|X-Y|=|h|\,|\tan a-\tan b|
=\frac{|h|\,|\sin(a-b)|}{|\cos a\cos b|}.
\]
Como \(|\cos a|=|\sin(\theta_u-\theta_T)|\) e analogamente para \(b\), segue a identidade. \(\square\)

## Aplicação às seis arestas

Suponha
\[
a(P)\geq\frac{\sqrt3}{2}-\varepsilon,
\qquad
0\leq\varepsilon<\frac{\sqrt3-\sqrt2}{2}.
\]
Defina \(s=\sqrt3/2-\varepsilon>0\). Pelo teorema de estabilidade anterior, cada par consecutivo tem distância angular projetiva no máximo \(6\varepsilon\).

Para cada par consecutivo escolhemos um terceiro segmento que cruza propriamente ambos:
- \((S_1,S_2)\): transversal \(S_4\);
- \((S_3,S_4)\): transversal \(S_1\);
- \((S_5,S_6)\): transversal \(S_2\).

Seja \(V_i=P_i\) o vértice comum de \(S_i,S_{i+1}\), e sejam \(X_i,Y_i\) as interseções da transversal escolhida com esses dois segmentos. Os três pares entre a transversal e as duas arestas são não consecutivos. Portanto, cada seno no denominador da identidade é pelo menos \(a(P)\geq s\). No numerador,
\[
|\sin(\theta_i-\theta_{i+1})|
\leq d_\pi(\theta_i,\theta_{i+1})
\leq6\varepsilon.
\]
Consequentemente, para cada um dos três pares,
\[
\boxed{
|X_i-Y_i|
\leq
\frac{6\varepsilon}{(\sqrt3/2-\varepsilon)^2}
\,d(V_i,T_i),
}
\]
onde \(T_i\) é a reta suporte do segmento transversal escolhido.

## Consequência

Em qualquer sequência de trajetórias com \(\varepsilon\to0\), a distância entre os dois cruzamentos indicados, dividida pela distância do vértice comum à reta transversal, tende a zero:
\[
\frac{|X_i-Y_i|}{d(V_i,T_i)}\longrightarrow0.
\]
Os pontos de cruzamento continuam distintos em cada trajetória admissível; o resultado diz que podem colapsar no limite, em escala relativa ao afastamento do vértice à transversal.

## O que não se pode concluir

- Não há limite absoluto para \(|X_i-Y_i|\) sem controlar a escala ou \(d(V_i,T_i)\).
- Não foi provado que os cruzamentos colapsam em um vértice em coordenadas normalizadas: isso exigiria controle adicional das posições e escalas.
- A desigualdade é necessária para configurações próximas do limite, mas não constrói uma família admissível.
- Não determina o valor de \(A_6\).

**Classificação:** identidade geométrica exata e consequência quantitativa demonstradas, condicionadas à estimativa angular anterior.


## Corolário após normalização por diâmetro

Seja \(D=\operatorname{diam}\{P_0,\ldots,P_6\}>0\). Para qualquer vértice \(V_i\) e qualquer reta suporte \(T_i\) de um segmento da trajetória, escolha um extremo \(Q\) desse segmento. Então
\[
d(V_i,T_i)\leq|V_i-Q|\leq D.
\]
Logo a estimativa anterior implica a forma absoluta, independente da escala:
\[
\boxed{\frac{|X_i-Y_i|}{D}\leq\frac{6\varepsilon}{(\sqrt3/2-\varepsilon)^2}.}
\]
Portanto, em trajetórias normalizadas por diâmetro \(D=1\), os dois cruzamentos de cada par selecionado se aproximam em distância absoluta, com taxa \(O(\varepsilon)\). Isso não diz que o ponto-limite seja o vértice comum; apenas prova o colapso mútuo dos dois cruzamentos na normalização indicada.
