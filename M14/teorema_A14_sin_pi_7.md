# M14 — construção racional histórica e correção da alegação de atingibilidade

> **Correção de estado — 13/12/2026.** O teorema geral estabelece \(A_{14}=\sin(\pi/7)\), mas o supremo não é atingido. A construção abaixo usa \(\theta_i=(i-1)\pi/14\); o par não consecutivo \((S_1,S_{14})\) tem distância projetiva \(\pi/14\), não \(\pi/7\). Portanto, mesmo que os certificados geométricos de incidência estejam corretos, essa configuração tem funcional \(a(P)=\sin(\pi/14)\) e não atinge a cota. O material é preservado como registro histórico; sua conclusão angular antiga está revogada. Consulte [o teorema geral](../TEOREMA_GERAL_VALOR_EXATO_A_M.md).

## Teorema vigente

Para a classe de trajetórias poligonais admissíveis definida no projeto,

\[
\boxed{A_{14}=\sin(\pi/7),}
\]

e o supremo não é atingido.

## Construção

Considere 14 retas-suporte

\[
L_i:-\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=\frac{(i-1)\pi}{14},\quad i=1,\ldots,14.
\]

Na ordem i=1,...,14, escolha os offsets racionais

\[
\begin{aligned}
(c_1,\ldots,c_{14})=(&0,\ 51756521/100000000,\ 2034529/20000000,\
&5824283/12500000,\ 2108967/25000000,\
&19440697/50000000,\ 0,\ 14680837/50000000,\
&-9724201/100000000,\ 19920603/100000000,\
&-2301091/12500000,\ 124281/1000000,\
&-5414339/20000000,\ 8368147/100000000).
\end{aligned}
\]

O padrão de ordenação dos cruzamentos nas retas internas i=2,...,13 é alternado. Na reta i, escrevendo t_ij para a coordenada tangencial do cruzamento L_i∩L_j,

\[
t_{ij}=\frac{c_i\cos(\theta_j-\theta_i)-c_j}
{\sin(\theta_j-\theta_i)},
\]

o padrão, em índices começando em zero no script, é
(0,1,0,1,0,1,0,1,0,1,0,1). Os cruzamentos das duas retas extremas ficam no mesmo semieixo a partir do vértice interno; os endpoints livres são escolhidos suficientemente distantes para conter todos eles.

## Certificação exata

O arquivo `verificadores/verificar_A14_exato.py` verifica com SymPy:

- 288 desigualdades estritas de incidência, todas positivas;
- 364 determinantes de triplas de retas não nulos;
- offsets racionais e direções trigonométricas exatas.

Os vértices internos são as interseções de retas consecutivas. As desigualdades estritas garantem que todos os cruzamentos requeridos estão no interior dos segmentos correspondentes. Nas extremidades, escolhem-se os endpoints livres além do conjunto finito de cruzamentos. Os determinantes não nulos excluem concorrência de três retas; as direções distintas módulo π garantem que cruzamentos de pares diferentes não coincidam. Os vértices consecutivos são distintos, pois retas consecutivas não são paralelas.

## Auditoria da alegação anterior de otimalidade

A cota superior \(A_{14}\leq\sin(\pi/7)\) está correta. A configuração deste documento usa \(\theta_i=(i-1)\pi/14\). O par não consecutivo \((S_1,S_{14})\) tem diferença \(13\pi/14\), cuja distância projetiva é \(\pi/14\). Portanto o funcional da configuração é \(a(P)=\sin(\pi/14)\), não \(\sin(\pi/7)\). A certificação de incidências e determinantes, se reproduzida, certifica apenas a admissibilidade geométrica; não demonstra que a cota superior seja atingida.

O teorema geral determina \(A_{14}=\sin(\pi/7)\), com supremo não atingido. Esta construção histórica não atinge esse valor.

## Classificação

- Cota superior: demonstrada.
- Construção: offsets racionais explícitos.
- Incidências: certificadas por desigualdades estritas exatas.
- Ausência de concorrência tripla: certificada por determinantes exatos.
- Atingibilidade: refutada para M par pelo teorema geral; a construção deste arquivo não atinge o supremo.
- Auditoria bibliográfica de novidade: ainda não realizada; não se afirma ineditismo.
