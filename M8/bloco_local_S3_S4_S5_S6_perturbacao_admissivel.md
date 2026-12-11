# M8 — perturbação local admissível do bloco S3,S4,S5,S6 no ramo S2

## Objetivo

Testar se as três incidências obrigatórias dentro do bloco \(S_3,S_4,S_5,S_6\) já contradizem o esqueleto-limite do ramo em que S2 colapsa.

A resposta é negativa: há uma perturbação explícita em que as três interseções obrigatórias são próprias e distintas.

## Família explícita

Para \(0<\varepsilon<1/2\), tome:
\[
\begin{aligned}
P_2&=(0,0),&P_3&=(1,1),\\
P_4&=(\varepsilon,0),&P_5&=(0,1),&
P_6&=(3\varepsilon,\varepsilon).
\end{aligned}
\]
Então, quando \(\varepsilon\to0^+\):
- S3 tende ao segmento de Q a (1,1);
- S4 tende ao mesmo suporte, percorrido em sentido oposto;
- S5 tende ao segmento vertical de Q a (0,1);
- S6 tende ao mesmo suporte vertical, percorrido em sentido oposto.

## Interseções exatas

As interseções são:
\[
X_{35}=S_3\cap S_5
=\left(\frac{\varepsilon}{1+\varepsilon},
\frac{\varepsilon}{1+\varepsilon}\right),
\]
\[
X_{36}=S_3\cap S_6
=\left(\frac{3\varepsilon}{1+2\varepsilon},
\frac{3\varepsilon}{1+2\varepsilon}\right),
\]
\[
X_{46}=S_4\cap S_6
=\left(
\frac{3\varepsilon}{1+\varepsilon+\varepsilon^2},
\frac{\varepsilon(2+\varepsilon)}{1+\varepsilon+\varepsilon^2}
\right).
\]

Parâmetros de segmento:
- Em S3, \(X_{35}\) tem parâmetro \(t_{35}=\varepsilon/(1+\varepsilon)\in(0,1)\).
- Em S5, \(X_{35}\) tem parâmetro \(u_{35}=\varepsilon/(1+\varepsilon)\in(0,1)\).
- Em S3, \(X_{36}\) tem parâmetro \(t_{36}=3\varepsilon/(1+2\varepsilon)\in(0,1)\), pois \(0<\varepsilon<1/2\).
- Em S6, \(X_{36}\) tem parâmetro \(u_{36}=1/(1+2\varepsilon)\in(0,1)\).
- Em S4, \(X_{46}\) tem parâmetro \(s_{46}=(1-\varepsilon)/(1+\varepsilon+\varepsilon^2)\in(0,1)\).
- Em S6, \(X_{46}\) tem parâmetro \(u_{46}=1/(1+\varepsilon+\varepsilon^2)\in(0,1)\).

Logo, as três interseções são próprias. Para \(\varepsilon>0\), os três pontos são distintos: \(X_{35}\ne X_{36}\), pois seus parâmetros em S3 são distintos; e \(X_{46}\) não pertence à reta de S3, exceto no limite \(\varepsilon=0\), pois suas coordenadas satisfazem
\[
y_{46}-x_{46}
=\frac{\varepsilon(\varepsilon-1)}{1+\varepsilon+\varepsilon^2}\ne0.
\]

## Conclusão lógica

Este é um certificado construtivo local de que as incidências:
\[
(3,5),\quad(3,6),\quad(4,6)
\]
não são, isoladamente, incompatíveis com a coalescência angular e geométrica do ramo S2.

**Limite do resultado:** não é uma trajetória admissível completa de oito segmentos. Não verifica os cruzamentos envolvendo S1,S2,S7,S8, nem as 21 incidências, nem a ausência global de concorrências triplas. Serve para descartar uma possível obstrução local simplista neste bloco e orientar a busca para as ligações entre os blocos.
