# M22 — estado parcial: limite angular, não atingibilidade e candidato certificado

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Resultado rigoroso atual

A cota superior geral para 22 segmentos é
\[
A_{22}\leq\sin\left(\frac{\pi}{11}\right).
\]

Além disso, o valor da cota superior **não pode ser atingido por uma trajetória admissível**. Esta prova angular/ combinatória é independente do certificado computacional. Isso não exclui que seja o supremo; a distinção é essencial.

Foi proposta uma trajetória explícita com
\[
a(P)=\sin\left(\frac{99\pi}{1100}\right).
\]
Portanto,
\[
\boxed{
\sin\left(\frac{99\pi}{1100}\right)
\leq A_{22}\leq
\sin\left(\frac{\pi}{11}\right),
}
\]
e o extremo superior não é atingido por nenhuma trajetória.

**O valor exato de \(A_{22}\) permanece em aberto.** A tarefa principal é construir uma família admissível cuja separação angular tenda a \(\pi/11\).

## Prova de não atingibilidade da cota superior

Suponha, para obter contradição, que uma trajetória admissível de 22 segmentos satisfaça
\[
a(P)=\sin(\pi/11).
\]

Os 11 segmentos ímpares \(S_1,S_3,\ldots,S_{21}\) são dois a dois não consecutivos. Suas 11 direções, consideradas no círculo projetivo de comprimento angular \(\pi\), têm separação mútua pelo menos \(\pi/11\). Os 11 intervalos angulares consecutivos somam \(\pi\); logo todos têm comprimento exatamente \(\pi/11\). Portanto as direções ímpares formam um 11-gono regular no círculo projetivo. O mesmo argumento vale para as 11 direções pares.

Seja \(\delta\in[0,\pi/11)\) a diferença de fase entre esses dois conjuntos regulares. Se \(\delta>0\), há 22 pares de direções ímpar-par vizinhas nos dois 11-gonos, cada um com separação menor que \(\pi/11\): para cada direção par, as duas direções ímpares vizinhas ficam a distâncias \(\delta\) e \(\pi/11-\delta\). Apenas 21 pares de segmentos são consecutivos na cadeia \(S_1,\ldots,S_{22}\). Assim, pelo menos um desses 22 pares de direções próximas corresponde a segmentos não consecutivos, contradizendo a hipótese sobre \(a(P)\).

Logo \(\delta=0\): os conjuntos de direções ímpares e pares coincidem. Como direções iguais em segmentos não consecutivos também violariam \(a(P)>0\), cada direção ímpar só pode coincidir com um segmento par adjacente. Isso exige um emparelhamento perfeito pelas arestas do caminho de índices \(1,2,\ldots,22\). Esse emparelhamento é único:
\[
(S_1,S_2),(S_3,S_4),\ldots,(S_{21},S_{22}).
\]
Em particular, \(S_1\) e \(S_2\) têm a mesma reta-suporte, pois são paralelos e compartilham o vértice \(P_1\). O segmento \(S_4\) deve cruzar propriamente ambos, pois os pares \((1,4)\) e \((2,4)\) são não consecutivos. Uma transversal à reta-suporte comum encontra-a em um único ponto; para cruzar propriamente os dois segmentos, esse ponto teria de pertencer simultaneamente aos interiores de \(S_1\) e \(S_2\). Isso é impossível: se os segmentos colineares adjacentes seguem em sentidos opostos a partir de \(P_1\), seus interiores são disjuntos; se seguem no mesmo sentido, há sobreposição colinear, proibida pela admissibilidade. Contradição.

Portanto nenhuma trajetória admissível atinge \(\sin(\pi/11)\).

## Candidato racional certificado

Defina os numeradores angulares
\[
(m_1,\ldots,m_{22})=
(0,1,100,101,200,201,\ldots,1000,1001)
\]
e
\[
\theta_i=\frac{m_i\pi}{1100}.
\]
Considere os suportes
\[
L_i:\quad -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\]
com offsets racionais exatos
\[
\begin{aligned}
(c_1,\ldots,c_{22})=(&0,-3.02211794,3.02574093,-3.02750209,2.98018641,\\
&-2.99450779,3.02686243,-2.99512008,2.98166111,-3.00762757,\\
&3.02090101,-3.02181043,2.97557519,-2.98811897,3.00209553,\\
&-3.02918995,2.99815596,-3.01938449,3.01127490,-2.99991192,\\
&2.97643388,0.04042691).
\end{aligned}
\]

Use
\[
X_i(t)=c_i(-\sin\theta_i,\cos\theta_i)
+t(\cos\theta_i,\sin\theta_i),
\]
\[
P_i=L_i\cap L_{i+1}\quad(i=1,\ldots,21),
\qquad P_0=X_1(-11),\quad P_{22}=X_{22}(-11).
\]

O verificador originalmente publicado reportava os seguintes resultados, mas sua justificativa para os limites de cosseno continha uma lacuna (a série alternada de cosseno não tem termos decrescentes desde o primeiro termo em todo [0, pi/2]). O código foi corrigido para usar cos(x)=sin(pi/2-x); a execução integral do código corrigido e a revalidação das margens ainda estão pendentes. Os números abaixo são, portanto, resultados históricos não revalidados:

- 1.540/1.540 determinantes de triplas de suportes excluem zero;
- 760/760 desigualdades de ordenação interior são estritas;
- 80/80 desigualdades dos dois suportes extremos são estritas;
- as margens inferiores são, respectivamente, 0,0138914012668082; 10,6340707737608; e 0,214234626776742.

Se o verificador corrigido passar, essas condições estabelecerão que todos os pares de segmentos não consecutivos cruzam propriamente, não há concorrências triplas e os pontos de cruzamento são distintos. Até lá, a admissibilidade da testemunha permanece candidata, não teorema.

Entre os pares não consecutivos, a menor distância angular projetiva é
\[
\frac{99\pi}{1100}
=\frac{\pi}{11}-\frac{\pi}{1100},
\]
ocorrendo no par extremo \((S_1,S_{22})\). Logo o candidato fornece o limite inferior declarado.

## Verificador

Arquivo: verificadores/verificar_M22_candidato_intervalar.py

Comando:
    python M22/verificadores/verificar_M22_candidato_intervalar.py

O verificador usa somente a biblioteca padrão e aritmética racional intervalar. A versão corrigida está publicada, mas ainda precisa ser executada em ambiente limpo. Mesmo após aprovada, o resultado será um certificado para uma testemunha específica, não uma prova de que a família se estende a todo parâmetro tendendo a zero.

## Próxima pendência

Encontrar uma família de offsets e direções dependente de \(\varepsilon>0\), admissível para todo \(\varepsilon\) suficientemente pequeno, com
\[
\min_{|i-j|\geq2}d_{\mathbb{RP}^1}(\theta_i(\varepsilon),\theta_j(\varepsilon))
\longrightarrow\frac{\pi}{11}.
\]
Isso fecharia o limite inferior do supremo. A não atingibilidade acima já está demonstrada e não deve ser refeita.
