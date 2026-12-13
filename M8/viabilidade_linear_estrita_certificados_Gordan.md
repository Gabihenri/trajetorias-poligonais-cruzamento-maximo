# M8 — teste de viabilidade estrita e certificados de Gordan para direções fixas

## 1. Forma afim correta

Fixe (r_4,\ldots,r_8) e (H_3), com todos os denominadores relevantes não nulos e seus sinais previamente determinados. Escreva cada condição estrita do subsistema final como
[
g_i(q)=a_i\cdot q+b_i>0,
\qquad q=(q_4,q_5,q_6,q_7,q_8).
]
Isso inclui:
- positividade dos (q_j);
- inclusões (q_j\in I_j);
- as 24 comparações de altura para os seis cruzamentos finais, depois de multiplicar por denominadores constantes e ajustar o sentido conforme seus sinais;
- as escolhas de ramo para desigualdades de distinção (q_j\ne q_k) e (s_j\ne s_k).

Cada escolha dos sinais das desigualdades de distinção produz um sistema linear estrito separado. Não se pode substituir (x\ne0) por uma desigualdade linear única.

## 2. Formulação por folga comum

O sistema finito (g_i(q)>0) é estritamente viável se, e somente se, o seguinte problema tem valor ótimo positivo:
[
\begin{array}{ll}
\text{maximizar}&\varepsilon\\
\text{sujeito a}&a_i\cdot q+b_i\ge\varepsilon,\quad i=1,\ldots,m,\\
&0\le\varepsilon\le1.
\end{array}
]
Não é necessária uma normalização artificial de (q). A restrição superior \(\varepsilon\le1\) limita o objetivo, enquanto as variáveis (q_j) permanecem livres, exceto pelas desigualdades do próprio sistema.

**Prova da equivalência.**
Se existe (q) com todos (g_i(q)>0), então, por haver um número finito de condições, (eta=\min_i g_i(q)>0). Escolhendo (\varepsilon=\min(\eta,1)), o LP admite valor positivo. Reciprocamente, se o LP admite (\varepsilon>0), então (g_i(q)\ge\varepsilon>0) para todo (i).

## 3. Certificado exato de inviabilidade (alternativa de Gordan)

Para o sistema afim estrito (Aq+b>0), a alternativa relevante é:
- ou existe (q) tal que (Aq+b>0);
- ou existe (y\ge0), (y\ne0), tal que
[
A^Ty=0,\qquad b^Ty\le0.
]
As duas possibilidades são mutuamente exclusivas: se ambas ocorressem, teríamos
[
0<b^Ty=y^T(Aq+b)
]
para uma solução estrita, contradizendo (b^Ty\le0).

Um vetor racional (y) satisfazendo essas relações é um certificado verificável de inviabilidade do ramo linear. Para um resultado computacional rigoroso, deve-se publicar (A,b,y) em forma racional exata e conferir as identidades por aritmética inteira após eliminar denominadores.

## 4. Cuidados para não superinterpretar o certificado

Um certificado (y) elimina apenas:
- a escolha específica de (r_4,\ldots,r_8,H_3);
- os sinais dos denominadores escolhidos;
- o ramo de sinais escolhido para as condições de desigualdade.

Ele não elimina automaticamente outras regiões angulares, outros sinais de denominadores, nem os casos paralelos que foram separados. Uma prova global exigiria cobrir todas essas regiões por certificados, ou derivar uma desigualdade analítica que as englobe.

## 5. Procedimento reprodutível proposto

Para cada célula angular:
1. Fixar ou parametrizar racionalmente (r_4,\ldots,r_8,H_3).
2. Enumerar os sinais dos denominadores (r_j-r_k) e (r_j-r_{j+1}).
3. Enumerar os ramos necessários para (q_j-q_k\ne0) e (q_jr_j-q_kr_k\ne0).
4. Construir (A,b) exatamente.
5. Resolver o LP de folga para localizar ramos potencialmente viáveis.
6. Verificar soluções positivas e certificados com aritmética racional exata.
7. Manter separados resultados de amostragem, certificados locais e prova global.

## 6. Classificação

Este documento estabelece uma equivalência matemática exata para testar o subsistema linear com parâmetros angulares fixos. Não contém ainda uma enumeração completa das células angulares, nem certificados que cubram todas elas. Portanto, não conclui inviabilidade global de M8.
