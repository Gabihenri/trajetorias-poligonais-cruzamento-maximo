# M12 — obstrução à atingibilidade da cota 1/2

## Cota superior

Os seis segmentos ímpares \(S_1,S_3,S_5,S_7,S_9,S_{11}\) são dois a dois não consecutivos. Logo
\[
A_{12}\leq\sin(\pi/6)=1/2.
\]

## Rigidez se a igualdade fosse atingida

Se uma trajetória admissível satisfizesse \(a(P)=1/2\), as seis direções ímpares, módulo \(\pi\), teriam separação angular par a par pelo menos \(\pi/6\). Como os seis gaps cíclicos somam \(\pi\), todos seriam exatamente \(\pi/6\). Após rotação:
\[
(\theta_1,\theta_3,\theta_5,\theta_7,\theta_9,\theta_{11})
=(0,30,60,90,120,150)^\circ.
\]

O segmento \(S_{12}\) é não consecutivo a \(S_1,S_3,S_5,S_7,S_9\). Para que o funcional seja pelo menos \(1/2\), sua direção projetiva deve estar a distância pelo menos \(30^\circ\) de cada uma das direções
\[
0^\circ,30^\circ,60^\circ,90^\circ,120^\circ.
\]
No círculo projetivo de comprimento \(180^\circ\), a interseção desses cinco conjuntos de admissibilidade é o singleton \(\{150^\circ\}\): os intervalos abertos de raio \(30^\circ\) em torno dos cinco centros cobrem todo o círculo, exceto o ponto de fronteira \(150^\circ\).

Consequentemente \(\theta_{12}=150^\circ=\theta_{11}\). Assim, \(S_{11}\) e \(S_{12}\), que são consecutivos, seriam colineares. Isso viola a condição de admissibilidade que proíbe segmentos consecutivos colineares/ sobreposição colinear.

## Conclusão

\[
\boxed{\text{Nenhuma trajetória admissível de 12 segmentos atinge }a(P)=1/2.}
\]
Portanto \(A_{12}\leq1/2\), e a igualdade não é um máximo atingido.

Esta obstrução não decide se o supremo ainda é \(1/2\) (não atingido) ou se \(A_{12}<1/2\). Para decidir isso, é necessário construir uma família admissível com valores tendendo a \(1/2\), ou obter uma cota superior estritamente menor.

## Correção de registro

Uma tentativa computacional anterior produziu offsets para doze retas com direções \(0,15,\ldots,165\) graus. Embora a configuração de retas satisfizesse condições de cruzamento, ela não atingia o valor \(1/2\): \(S_1\) e \(S_{12}\) têm separação projetiva de apenas \(15^\circ\). Os arquivos que a apresentavam como demonstração de \(A_{12}=1/2\) foram removidos da branch de trabalho. A tentativa não deve ser citada como resultado.
