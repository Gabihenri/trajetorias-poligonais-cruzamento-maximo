# M8 — compactação angular e limite da obstrução geométrica

## Proposição angular

Se (P^{(n)}) é uma sequência admissível com
[
a(P^{(n)})\longrightarrow \sin(\pi/4)=\sqrt2/2,
]
então, após extrair subsequência e aplicar uma rotação/reflexão comum, as direções dos segmentos convergem para o padrão rígido de igualdade
[
(\theta_1,\ldots,\theta_8)
\longrightarrow
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)
\pmod\pi.
]

A rigidez decorre do empacotamento no círculo projetivo de comprimento (pi): os quatro índices ímpares são mutuamente separados por pelo menos (alpha_n=\arcsin a(P^{(n)})), e o mesmo vale para os quatro índices pares. Para quatro pontos em um círculo de comprimento (pi), a soma dos quatro intervalos cíclicos é (pi); se cada intervalo é pelo menos (alpha_n), então (4\alpha_n\le\pi). Quando (alpha_n\to\pi/4), todos os quatro intervalos convergem a (pi/4). As restrições entre índices de paridades opostas, exceto os pares consecutivos, fixam o deslocamento relativo e dão o padrão indicado, a menos de rotação e reflexão.

## Compactação dos vértices

Normalize cada trajetória para que o maior comprimento de segmento seja 1 e (P_0^{(n)}=0). Então todos os vértices pertencem ao disco de raio 8. Pela compactação em dimensão finita, há uma subsequência para a qual todos os vértices convergem:
[
P_i^{(n)}\to P_i^*,\qquad i=0,\ldots,8.
]
As direções convergem conforme a proposição, mas os comprimentos limite podem ser zero. A admissibilidade não é necessariamente preservada no limite: cruzamentos próprios podem convergir para extremidades, pontos de cruzamento distintos podem coalescer, e segmentos podem degenerar.

## O que ainda não está provado

O padrão angular não implica sozinho:
- (S_1^*=\{O\}) ou qualquer outro padrão específico de colapso;
- (H_3<0<H_4) na parametrização local usada na obstrução;
- que os cruzamentos (S_3\cap S_5) permaneçam afastados das extremidades;
- que os parâmetros escalados (U,V,q_j,r_j) permaneçam limitados ou tenham limites positivos.

Logo, a obstrução analítica de (S_3\cap S_5), embora válida no ramo estabelecido, ainda não é uma contradição para toda sequência quase ótima.

## Decomposição necessária para fechar a ponte

A próxima prova deve classificar os limites dos comprimentos
[
\ell_i^*=|P_i^*-P_{i-1}^*|\in[0,1],
qquad \max_i\ell_i^*=1,
]
e os limites dos pontos de cruzamento. Cada caso deve ser tratado separadamente:
1. (S_1^*,S_2^*) ambos não degenerados;
2. exatamente um dos dois degenera;
3. ambos degeneram;
4. os segmentos posteriores (S_3^*,\ldots,S_8^*) degeneram;
5. coalescência de cruzamentos nos vértices ou entre si.

Não se pode descartar nenhum caso apenas porque a trajetória-limite deixa de ser admissível. O objetivo é provar que cada caso contradiz as incidências herdadas ou cai em um dos ramos já eliminados.
