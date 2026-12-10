# M=5 — construção exata que atinge \(A_5=\sqrt3/2\)

Data da recuperação documental: 10/12/2026. Fonte dos dados geométricos: registro da conversa de 09/12/2026, recuperado antes desta documentação.

## 1. Enunciado

Considere a trajetória com seis vértices
\[
\begin{aligned}
P_0&=(2,-1),\\
P_1&=(-2-\sqrt3,-1),\\
P_2&=(1+\sqrt3,1+\sqrt3),\\
P_3&=(-1,-2-\sqrt3),\\
P_4&=(-1,2+\sqrt3),\\
P_5&=(1+\sqrt3/2,1/2-\sqrt3).
\end{aligned}
\]
Ela possui cinco segmentos \(S_i=P_{i-1}P_i\). A construção é admissível e satisfaz \(a(P)=\sqrt3/2\). Com o limite superior geral \(A_5\leq\sqrt3/2\), conclui-se \(A_5=\sqrt3/2\), com máximo atingido. Este arquivo demonstra a realização inferior; o limite superior é tratado no Documento Mestre e na auditoria da fórmula geral.

## 2. Vetores consecutivos

Subtraindo vértices consecutivos:
\[
\begin{aligned}
v_1&=(-4-\sqrt3,0),\\
v_2&=(3+2\sqrt3,2+\sqrt3),\\
v_3&=(-2-\sqrt3,-3-2\sqrt3),\\
v_4&=(0,4+2\sqrt3),\\
v_5&=(2+\sqrt3/2,-3/2-2\sqrt3).
\end{aligned}
\]
As direções não orientadas, módulo \(180^\circ\), são \(0^\circ,30^\circ,60^\circ,90^\circ,120^\circ\). Todos os vetores são não nulos.

## 3. Todos os pares não consecutivos e suas interseções

Os seis pares são \((1,3),(1,4),(1,5),(2,4),(2,5),(3,5)\). Parametrize
\[
S_i(t)=P_{i-1}+t\,v_i,\quad 0\leq t\leq1.
\]
Resolvendo \(P_{i-1}+t\,v_i=P_{j-1}+u\,v_j\), obtêm-se:

| Par | \(t\) em \(S_i\) | \(u\) em \(S_j\) | Interseção |
|---|---|---|---|
| (1,3) | \(\frac{9}{13}-\frac{10\sqrt3}{39}\) | \(\frac{\sqrt3}{3}\) | \((\frac{\sqrt3}{3},-1)\) |
| (1,4) | \(\frac{12-3\sqrt3}{13}\) | \(\frac{\sqrt3-1}{2}\) | \((-1,-1)\) |
| (1,5) | \(\frac{11-6\sqrt3}{13}\) | \(\frac{2+6\sqrt3}{13}\) | \((\sqrt3,-1)\) |
| (2,4) | \(1-\frac{\sqrt3}{3}\) | \(\frac{\sqrt3}{3}\) | \((-1,\frac{\sqrt3}{3})\) |
| (2,5) | \(\frac{3-\sqrt3}{2}\) | \(\frac{1+3\sqrt3}{13}\) | \((\frac{\sqrt3-1}{2},\frac{1+\sqrt3}{2})\) |
| (3,5) | \(1-\frac{\sqrt3}{3}\) | \(\frac{4}{13}+\frac{10\sqrt3}{39}\) | \((\frac{2\sqrt3}{3},0)\) |

## 4. Prova dos cruzamentos próprios

Em todos os casos, \(0<t<1\) e \(0<u<1\). As desigualdades seguem de \(1<\sqrt3<2\), juntamente com \(6\sqrt3<11\) e \(10\sqrt3<27\), obtidas por quadratura positiva. Logo, as seis interseções estão estritamente no interior de ambos os segmentos.

## 5. Distinção dos pontos

Os seis pontos são
\[
\begin{gathered}
I_{13}=(\sqrt3/3,-1),\quad I_{14}=(-1,-1),\quad I_{15}=(\sqrt3,-1),\\
I_{24}=(-1,\sqrt3/3),\quad I_{25}=((\sqrt3-1)/2,(1+\sqrt3)/2),\\
I_{35}=(2\sqrt3/3,0).
\end{gathered}
\]
São dois a dois distintos. Os dois pontos com abscissa \(-1\) têm ordenadas diferentes; os outros quatro têm abscissas positivas distintas, ordenadas como
\[
0<\frac{\sqrt3-1}{2}<\frac{\sqrt3}{3}<\frac{2\sqrt3}{3}<\sqrt3.
\]
Assim, não há concorrência tripla entre os cruzamentos exigidos. Não há sobreposição colinear, pois os seis pares não consecutivos têm direções não paralelas.

## 6. Funcional angular

As direções módulo \(180^\circ\) são \(0^\circ,30^\circ,60^\circ,90^\circ,120^\circ\).

| Par | Ângulo não orientado | Seno absoluto |
|---|---:|---:|
| (1,3) | \(60^\circ\) | \(\sqrt3/2\) |
| (1,4) | \(90^\circ\) | \(1\) |
| (1,5) | \(60^\circ\) | \(\sqrt3/2\) |
| (2,4) | \(60^\circ\) | \(\sqrt3/2\) |
| (2,5) | \(90^\circ\) | \(1\) |
| (3,5) | \(60^\circ\) | \(\sqrt3/2\) |

Portanto,
\[
a(P)=\min\{\sqrt3/2,1,\sqrt3/2,\sqrt3/2,1,\sqrt3/2\}
=\frac{\sqrt3}{2}.
\]

## 7. Conclusão

A trajetória é admissível e atinge \(a(P)=\sqrt3/2\). Logo \(A_5\geq\sqrt3/2\). Pelo limite superior geral \(A_5\leq\sqrt3/2\),
\[
\boxed{A_5=\frac{\sqrt3}{2},\quad\text{com máximo atingido}.}
\]

## 8. Reprodução computacional

O script M5/verificadores/verificar_A5.py resolve os seis sistemas simbolicamente, confere os parâmetros, os pontos, as desigualdades estritas, a distinção dos pontos e os seis senos. Execute na raiz do repositório:

\`\`\`bash
python M5/verificadores/verificar_A5.py
\`\`\`

A demonstração acima é matemática e não depende da execução do script; o script é uma verificação reprodutível adicional.

## 9. Proveniência

Os seis vértices exatos e os parâmetros de cruzamento foram recuperados do registro da conversa de 09/12/2026. Este documento resolve a lacuna de proveniência anotada anteriormente em M5/auditoria_estado_resultado_A5.md. O registro de auditoria anterior deve ser preservado como fotografia do estado documental antes da recuperação.
