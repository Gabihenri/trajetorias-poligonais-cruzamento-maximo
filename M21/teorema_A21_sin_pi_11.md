# M21 — construção angular exata e certificação intervalar racional

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Teorema

Para trajetórias poligonais admissíveis com 21 segmentos, vale

\[
\boxed{A_{21}=\sin\left(\frac{\pi}{11}\right)}
\]

e o máximo é atingido.

A cota superior decorre das 11 direções dos segmentos ímpares
\(S_1,S_3,\ldots,S_{21}\). Elas são 11 pontos no círculo projetivo de
comprimento angular \(\pi\), logo duas delas têm distância projetiva
não superior a \(\pi/11\). Como esses segmentos são não consecutivos,
\(a(P)\leq\sin(\pi/11)\).

A construção abaixo atinge essa cota.

## Retas-suporte e offsets

Considere 21 retas

\[
L_i:\quad -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad
\theta_i=\frac{(i-1)\pi}{22},
\quad i=1,\ldots,21.
\]

Os offsets são os seguintes racionais exatos:

\[
\begin{aligned}
(c_1,\ldots,c_{21})=(&0,-2.96965638,0.51561540,-2.97261939,0.40036871,\\
&-3.02320076,0.48951291,-2.96923965,0.38309394,-2.95521160,\\
&0.39369149,-3.02617783,0.55708124,-2.99957195,0.75167901,\\
&-3.07705017,1.30872119,-1.74258683,2.85018737,-0.10045853,\\
&3.01201239).
\end{aligned}
\]

Cada decimal finito representa exatamente uma fração decimal, não um
número de ponto flutuante.

Defina
\[
X_i(t)=c_i(-\sin\theta_i,\cos\theta_i)
+t(\cos\theta_i,\sin\theta_i).
\]
Os vértices internos são
\[
P_i=L_i\cap L_{i+1},\qquad i=1,\ldots,20,
\]
e os extremos livres são
\[
P_0=X_1(-11),\qquad P_{21}=X_{21}(11).
\]
O segmento \(S_i=P_{i-1}P_i\) está contido em \(L_i\).

## Certificação geométrica

O verificador
verificadores/verificar_M21_intervalos_racionais.py
usa exclusivamente aritmética racional intervalar para as decisões de
sinal. Os limites de \(\pi\) vêm da fórmula de Machin com séries
alternadas de \(\arctan\); seno e cosseno são limitados por séries de
Taylor alternadas após redução dos argumentos a \([0,\pi/2]\).

Resultados certificados:

- **1.330/1.330 determinantes de triplas** de suportes têm intervalos
  estritamente separados de zero. Portanto, não há concorrência de três
  suportes.
- **684/684 desigualdades de ordenação interiores** são estritas. Elas
  certificam que, em cada suporte interior \(L_2,\ldots,L_{20}\), todas
  as interseções com suportes não adjacentes ficam estritamente entre os
  dois vértices adjacentes.
- **76/76 desigualdades dos extremos** são estritas. Todos os cruzamentos
  requeridos em \(L_1\) ficam entre o parâmetro \(-11\) e
  \(L_1\cap L_2\); em \(L_{21}\), ficam entre
  \(L_{20}\cap L_{21}\) e o parâmetro \(11\).

Limites inferiores certificados para as margens:

| Família | Quantidade | Margem inferior |
|---|---:|---:|
| Determinantes de triplas | 1.330 | 0,0142497992057608 |
| Ordenações interiores | 684 | 15,3062173840899 |
| Condições dos extremos | 76 | 0,308965837074767 |

As margens decimais acima são apenas apresentação dos limites racionais
exatos calculados pelo verificador.

Como as direções \(\theta_i\) são distintas módulo \(\pi\), os
suportes não são paralelos nem coincidentes. As condições de ordenação
garantem todos os cruzamentos próprios entre segmentos não consecutivos.
A ausência de concorrência tripla garante que os pontos de cruzamento são
distintos. Logo a trajetória finita é admissível.

## Valor angular

Para dois índices não consecutivos, a menor separação angular projetiva
entre as direções construídas é
\[
\frac{2\pi}{22}=\frac{\pi}{11}.
\]
Consequentemente,
\[
a(P)=\sin\left(\frac{\pi}{11}\right).
\]
Com a cota superior, segue
\[
\boxed{A_{21}=\sin\left(\frac{\pi}{11}\right),
\quad\text{máximo atingido}.}
\]

## Reprodução

Executar:

    python M21/verificadores/verificar_M21_intervalos_racionais.py

O verificador usa somente a biblioteca padrão do Python.

## Escopo e limitações

Este resultado estabelece o valor de \(A_{21}\) e a atingibilidade para
a definição de admissibilidade usada no projeto. Não classifica todas as
configurações extremizantes, não prova unicidade e não substitui a
auditoria bibliográfica sobre a novidade do funcional angular.
