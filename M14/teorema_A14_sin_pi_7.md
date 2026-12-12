# M14 — construção racional e certificação exata

## Teorema

Para a classe de trajetórias poligonais admissíveis definida no projeto,

\[
\boxed{A_{14}=\sin(\pi/7),}
\]

e o máximo é atingido.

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

## Prova da otimalidade

A cota superior geral já demonstrada fornece

\[
A_{14}\leq\sin\left(\frac{\pi}{\lceil14/2\rceil}\right)
=\sin(\pi/7).
\]

Na construção, as direções são \(\theta_i=(i-1)\pi/14\). Para pares não consecutivos, a menor distância angular projetiva é \(\pi/7\), e essa distância ocorre. Portanto,

\[
a(P)=\min_{|i-j|\geq2}|\sin(\theta_i-\theta_j)|
=\sin(\pi/7).
\]

A construção certificada atinge a cota superior. Logo \(A_{14}=\sin(\pi/7)\), com máximo atingido. \(\square\)

## Classificação

- Cota superior: demonstrada.
- Construção: offsets racionais explícitos.
- Incidências: certificadas por desigualdades estritas exatas.
- Ausência de concorrência tripla: certificada por determinantes exatos.
- Atingibilidade e valor exato: demonstrados.
- Auditoria bibliográfica de novidade: ainda não realizada; não se afirma ineditismo.
