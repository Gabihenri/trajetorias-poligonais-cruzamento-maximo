# M=8 — critério determinantal para a ordem dos cruzamentos

**Classificação:** identidade algébrica exata e redução do problema de ordenação. Ainda não fornece uma incompatibilidade global das ordens.

## 1. Parâmetros orientados

Escreva
\[
S_i=[A_i,A_i+v_i],\qquad
S_j=[A_j,A_j+v_j],
\]
com vetores orientados não nulos. Para \(j\) não consecutivo a \(i\), denote por
\[
X_{ij}=A_i+\lambda_{ij}v_i=A_j+\mu_{ij}v_j
\]
o cruzamento próprio. Usando o determinante planar
\([x,y]=x_1y_2-x_2y_1\), obtemos
\[
\boxed{\lambda_{ij}=
\frac{[A_j-A_i,v_j]}{[v_i,v_j]}},
\qquad
\boxed{\mu_{ij}=
\frac{[A_j-A_i,v_i]}{[v_i,v_j]}}.
\]
Os denominadores são não nulos para cruzamentos próprios. A admissibilidade equivale, para cada par não consecutivo, a
\[
0<\lambda_{ij}<1,\qquad 0<\mu_{ij}<1.
\]
Na segunda expressão, \(\mu_{ij}\) parametriza \(S_j\) a partir de \(A_j\); a fórmula decorre de tomar o determinante de
\(A_i-A_j+\lambda_{ij}v_i=\mu_{ij}v_j\) com \(v_i\).

## 2. Comparação de dois cruzamentos no mesmo segmento

Fixe \(i\), e sejam \(j,k\) dois índices não consecutivos a \(i\), com os cruzamentos obrigatórios existentes. Defina
\[
D_{ij}=[v_i,v_j],\quad
N_{ij}=[A_j-A_i,v_j].
\]
Então
\[
\lambda_{ij}-\lambda_{ik}
=\frac{N_{ij}D_{ik}-N_{ik}D_{ij}}{D_{ij}D_{ik}}.
\]
Em particular,
\[
\boxed{
\lambda_{ij}<\lambda_{ik}
\iff
(N_{ij}D_{ik}-N_{ik}D_{ij})D_{ij}D_{ik}<0.
}
\]
A desigualdade é estrita porque cruzamentos distintos no mesmo segmento têm parâmetros distintos. Esta é uma condição polinomial nos vértices.

Uma forma equivalente, que evita quocientes, é definir
\[
\Omega_i(j,k)=
[A_j-A_i,v_j]\,[v_i,v_k]
-[A_k-A_i,v_k]\,[v_i,v_j].
\]
Logo a ordem depende do sinal de
\(\Omega_i(j,k)[v_i,v_j][v_i,v_k]\).
Não se pode descartar o sinal dos denominadores: os vetores são orientados segundo a trajetória e os determinantes podem ser positivos ou negativos.

## 3. Aplicação aos blocos de concentração

Para qualquer sequência quase ótima normalizada, os cruzamentos listados dentro de cada componente \(C_r\) aproximam-se mutuamente. Portanto, em cada segmento, os cruzamentos incidentes em um mesmo bloco têm parâmetros cuja diferença tende a zero, pois
\[
|X_{ij}-X_{ik}|=|\lambda_{ij}-\lambda_{ik}|\,|v_i|
\]
e, se \(|v_i|\) não tende a zero, a diferença paramétrica também tende a zero.

**Cuidado:** se \(|v_i|\to0\), a proximidade geométrica não implica que a diferença dos parâmetros tenda a zero. Por isso, a redução deve manter separados os ramos em que o comprimento do segmento tem limite positivo e aqueles em que tende a zero. A normalização global \(\max_i|v_i|=1\) garante apenas que pelo menos um segmento não colapsa.

Os blocos por segmento são:
\[
\begin{array}{c|c}
i&\text{blocos de índices de cruzamento}\\\hline
1&\{3,4\}\mid\{5,6\}\mid\{7,8\}\\
2&\{4\}\mid\{5,6\}\mid\{7,8\}\\
3&\{1\}\mid\{5,6\}\mid\{7,8\}\\
4&\{1,2\}\mid\{6\}\mid\{7,8\}\\
5&\{1,2\}\mid\{3,6\}\mid\{7,8\}\\
6&\{1,2\}\mid\{3,4\}\mid\{8\}\\
7&\{1,2\}\mid\{3,4\}\mid\{5\}\\
8&\{1,2\}\mid\{3,4\}\mid\{5,6\}
\end{array}
\]
A tabela usa os índices \(j\) para \(X_{ij}\); conjuntos com um único índice são blocos unitários. Ela é apenas uma partição por componentes, não uma afirmação de que cada bloco tenha um limite paramétrico bem definido quando o segmento colapsa.

## 4. O que pode ser concluído sobre a ordem

Em cada configuração finita, todos os cruzamentos incidentes em \(S_i\) têm uma ordem estrita. Há finitas ordens possíveis; por extração de subsequência, pode-se fixar simultaneamente uma ordem para cada segmento ao longo de uma subsequência.

Para uma ordem candidata, cada comparação adjacente é traduzida pela desigualdade determinantal da Seção 2. Assim, uma ordem global candidata corresponde a um sistema finito de desigualdades estritas polinomiais, além das condições de interioridade e dos determinantes de não concorrência tripla.

A coalescência dentro dos blocos impõe que as diferenças geométricas correspondentes tendam a zero. Não fixa, porém, a ordem dos blocos: dois blocos podem permanecer separados, aproximar-se um do outro, ou até compartilhar o mesmo limite. A ordem finita pode ser preservada enquanto a distância entre blocos tende a zero.

## 5. Redução correta para o próximo teste

Uma análise de impossibilidade precisa:

1. escolher uma subsequência com ordens estritas fixas em todos os segmentos;
2. separar os ramos de colapso de comprimento dos segmentos;
3. impor as 21 condições \(0<\lambda_{ij},\mu_{ij}<1\);
4. impor os sinais dos 18 determinantes de concorrência tripla relevantes (e verificar todos os triplos);
5. usar o padrão angular-limite e as 18 coalescências como condições assintóticas;
6. provar que todos os sistemas de ordens possíveis são inviáveis, ou construir uma família que realize pelo menos um deles.

**Conclusão atual:** obtivemos a tradução algébrica exata da ordem dos cruzamentos. Ainda não foi provado que as ordens sejam incompatíveis, e tampouco que exista uma família quase ótima. O valor de \(A_8\) permanece indeterminado entre as possibilidades compatíveis com o limite superior já provado.
