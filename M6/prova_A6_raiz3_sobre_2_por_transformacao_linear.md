# Teorema: A6 = sqrt(3)/2 — família admissível por transformação linear

**Data:** 11/12/2026  
**Classificação:** prova construtiva do supremo, condicionada aos certificados algébricos reproduzíveis da família interpolante e à prova de limite superior/não atingibilidade já registrada em `M6/`.

## 1. Resultado

[
oxed{A_6=\frac{\sqrt3}{2},\qquad\text{o supremo não é atingido}.}
]

A ideia decisiva é que o funcional angular não é invariante por transformações lineares gerais, mas podemos escolher uma transformação linear invertível que leve exatamente as três direções-limite da família admissível às três direções projetivas equiespaçadas em 60°. A transformação preserva incidências, cruzamentos próprios, distinção dos pontos e ausência de concorrência tripla.

## 2. Família interpolante previamente certificada

Seja (P_0,\ldots,P_6) a testemunha racional de `testemunha_racional_quase_otima_086602537.md`, com vetores (S_i=P_i-P_{i-1}). Defina
[
L_1=S_1,\quad L_2=-\tfrac12S_1,\quad
L_3=S_3,\quad L_4=-S_3,\quad
L_5=S_5,\quad L_6=-2S_5.
]
Seja (Q_0=P_0), (Q_i=P_0+\sum_{k=1}^iL_k), e
[
P_i(e)=Q_i+e(P_i-Q_i),\qquad0<e\le1.
]
O arquivo `verificar_familia_interpolante.py` verifica exatamente, com aritmética racional e contagem de raízes, os 40 determinantes de cruzamento (dez pares, quatro sinais cada) e os 20 determinantes de concorrência tripla. Para cada determinante, depois de remover a potência de (e) e eventuais fatores (e-1), a contagem exata de raízes em ((0,1)) é zero. Logo a família é admissível para todo (e\in(0,1]).

No limite (e\to0^+), as direções dos pares ((S_1,S_2)), ((S_3,S_4)), ((S_5,S_6)) convergem, respectivamente, às direções de (u=S_1), (v=S_3), (w=S_5). Esses três vetores são linearmente distintos em pares.

## 3. Construção explícita da transformação linear

Escreva
[
w=\alpha u+\beta v,
\quad
\alpha=\frac{\det(w,v)}{\det(u,v)},\quad
\beta=\frac{\det(u,w)}{\det(u,v)}.
]
Para os dados racionais exatos da testemunha:
[
\alpha=-\frac{32860572073942219188320320}{41159206721018363334243317},
\quad
\beta=\frac{41118185206597141918233117}{41159206721018363334243317}.
]
Em particular, (alpha\beta\ne0).

Defina (T\colon\mathbb R^2\to\mathbb R^2) pela sua ação na base ((u,v)):
[
oxed{Tu=-2\beta(1,0),\qquad
Tv=\alpha(1,\sqrt3).}
]
Como (u,v) são independentes e os vetores de imagem também, (T) é invertível. Além disso,
[
Tw=\alpha Tu+\beta Tv
=\alpha\beta(-1,\sqrt3).
]
Portanto as três direções-limite transformadas são, módulo (pi), exatamente
[
0,\quad\frac\pi3,\quad\frac{2\pi}3.
]
As diferenças angulares projetivas são todas (pi/3).

## 4. Família final e limite do funcional

Defina os vértices transformados
[
\widetilde P_i(e)=T(P_i(e)).
]
Uma transformação linear invertível preserva:
- colinearidade e não colinearidade;
- interseção própria de segmentos;
- interioridade dos parâmetros de interseção;
- distinção dos pontos de cruzamento;
- ausência de concorrência tripla.

Logo (\widetilde P(e)) é admissível para todo (e\in(0,1]).

Os únicos pares de segmentos que têm a mesma direção-limite são ((1,2)), ((3,4)) e ((5,6)), precisamente os pares consecutivos excluídos da definição de (a(P)). Todos os pares não consecutivos comparam duas das três classes distintas. Assim,
[
\lim_{e\to0^+}a(\widetilde P(e))
=\min\left\{
\left|\sin\frac\pi3\right|,
\left|\sin\frac\pi3\right|,
\left|\sin\frac{2\pi}3\right|
\right\}
=\frac{\sqrt3}{2}.
]
Como (A_6) é o supremo sobre todas as trajetórias admissíveis,
[
A_6\ge\frac{\sqrt3}{2}.
]
Com o limite superior previamente demonstrado (A_6\le\sqrt3/2), concluímos
[
\boxed{A_6=\frac{\sqrt3}{2}.}
]

O teorema anterior de não atingibilidade mostra que nenhuma trajetória admissível finita atinge esse valor. Portanto o supremo é não atingido.

## 5. Observação metodológica

A transformação linear não preserva os valores de seno da testemunha original; ela é escolhida especificamente para normalizar as três direções-limite. O argumento usa apenas o limite angular da família transformada, não afirma que o funcional é invariante sob (T).

A conclusão depende dos certificados algébricos de admissibilidade da família interpolante. O script deve ser executado com SymPy e suas saídas preservadas como parte da reprodução computacional. A construção da transformação (T) é exata em (\mathbb Q(\sqrt3)).
