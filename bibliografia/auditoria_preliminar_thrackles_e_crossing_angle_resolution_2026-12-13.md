# Auditoria bibliográfica preliminar — path thrackles e crossing-angle resolution

Data: 13/12/2026  
Escopo: relação da investigação \(A_M\) com a literatura de thrackles e de crossing-angle resolution.

## 1. Identificação correta da classe geométrica

Uma trajetória admissível com \(M\) segmentos é uma representação retilínea do caminho \(P_{M+1}\) em que:
- segmentos adjacentes encontram-se somente no vértice comum;
- segmentos não adjacentes cruzam propriamente;
- não há coincidências colineares nem concorrências múltiplas.

Essa é uma classe de straight-line thrackle drawings de caminhos, com a condição usual de posição geral.

Jürgen Pammer, em *Rotation Systems and Good Drawings* (Master's thesis, Graz University of Technology, 2014), define thrackle e path thrackle, apresenta um desenho de \(P_6\) como thrackle e registra que todo caminho \(P_n\) admite uma representação thrackle. O texto também descreve uma construção retilínea por extensão do triângulo/n-ray. Ver Seção 5, especialmente pp. 37–39:
https://diglib.tugraz.at/download.php?id=576a7385e723c&location=browse

Consequência para a pesquisa: a mera existência de trajetórias admissíveis para todos os comprimentos não é novidade; isso é parte da teoria conhecida de path thrackles.

## 2. Literatura de otimização angular em desenhos de grafos

### 2.1 Crossing-angle resolution

Walter Didimo e Giuseppe Liotta, *The Crossing-Angle Resolution in Graph Drawing*, em *Thirty Essays on Geometric Graph Theory*, Springer, 2013, pp. 167–184, DOI 10.1007/978-1-4614-0110-0_10. O capítulo trata a menor angulação entre arestas que se cruzam como critério de qualidade de desenhos:
https://doi.org/10.1007/978-1-4614-0110-0_10

### 2.2 Árvores em desenhos nivelados

Walter Didimo, Michael Kaufmann, Giuseppe Liotta, Yoshio Okamoto e Andreas Spillner, *Vertex angle and crossing angle resolution of leveled tree drawings*, Information Processing Letters 112(16), 630–635 (2012), DOI 10.1016/j.ipl.2012.05.006. O trabalho maximiza a crossing-angle resolution em desenhos retilíneos de árvores com coordenadas verticais predefinidas. A restrição de níveis é diferente da classe de path thrackles estudada aqui:
https://doi.org/10.1016/j.ipl.2012.05.006

### 2.3 Crossing angle number de grafos geométricos

Karin Arikushi e Csaba D. Tóth, *Crossing Angles of Geometric Graphs*, Journal of Graph Algorithms and Applications 18(3), 401–420 (2014), DOI 10.7155/jgaa.00329. Introduz o crossing angle number \(can(G)\), relacionado ao número de ângulos entre arestas cruzadas em um desenho retilíneo, e estuda rigidez de padrões de cruzamento. O objetivo não coincide diretamente com o mínimo angular condicionado a todos os pares não incidentes cruzarem:
https://doi.org/10.7155/jgaa.00329

### 2.4 Desenhos circulares

H. R. Dehkordi, Q. Nguyen, P. Eades e S. H. Hong, *Circular graph drawings with large crossing angles*, LNCS 7748, 298–309 (2013), DOI 10.1007/978-3-642-36065-7_28. Estuda desenhos circulares com grandes ângulos de cruzamento e desenhos RAC; a classe geométrica é diferente:
https://doi.org/10.1007/978-3-642-36065-7_28

## 3. Comparação com o problema deste repositório

O funcional investigado,
\[
a(P)=\min_{j-i\geq2}|\sin(\theta_i-\theta_j)|,
\]
é exatamente a menor crossing-angle resolution entre as arestas não incidentes de uma representação retilínea do caminho \(P_{M+1}\), sob a restrição adicional de que o desenho seja um straight-line thrackle.

A literatura encontrada confirma:
1. a terminologia e a existência de path thrackles;
2. o estudo geral da crossing-angle resolution em desenhos de grafos;
3. estudos específicos de árvores niveladas e desenhos circulares.

Nesta busca preliminar não foi localizado um resultado que enuncie a fórmula exata
\[
\sup_{\text{straight-line thrackles de }P_{M+1}}
\min_{\text{arestas não incidentes}} \text{ângulo de cruzamento}
=
\frac{\pi}{\lceil M/2\rceil}
\]
com a distinção entre máximo e supremo. Isso não constitui prova de ausência na literatura.

## 4. Estado de novidade

**Não declarar novidade ainda.** Antes de uma submissão, executar:
- busca retrospectiva nas referências do capítulo de Didimo–Liotta e do artigo de Didimo et al.;
- busca por termos equivalentes: *path thrackle*, *crossing-angle resolution of path graphs*, *straight-line thrackle angular resolution*, *minimum crossing angle in thrackle drawings*;
- inspeção dos trabalhos citantes dos quatro itens acima;
- comparação com o capítulo de Okamoto sobre angular resolutions em *Beyond Planar Graphs* (2020).

A demonstração geral registrada em TEOREMA_GERAL_VALOR_EXATO_A_M.md é um resultado matemático interno do projeto; a prioridade bibliográfica permanece em aberto.
