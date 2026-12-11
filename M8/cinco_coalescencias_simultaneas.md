# M=8 — cinco coalescências simultâneas em uma sequência quase ótima

**Classificação:** consequência quantitativa condicional; não é prova de inexistência de sequência quase ótima.

## 1. Hipóteses

Considere uma sequência de trajetórias admissíveis (P^{(n)}) com oito segmentos e
[
a(P^{(n)})longrightarrow rac{sqrt2}{2}.
]
Suponha adicionalmente que:
- as configurações estejam limitadas após uma normalização euclidiana fixa;
- os comprimentos dos segmentos (S_4,ldots,S_8) permaneçam limitados;
- os ângulos entre cada (S_j), (j=4,ldots,8), e as retas-suporte de (S_1,S_2) permaneçam afastados de zero.

A rigidez angular implica
[
d_pi(	heta_1^{(n)},	heta_2^{(n)})	o0.
]

## 2. Lema para cada transversal

Sejam (L_1^{(n)}) e (L_2^{(n)}) as retas-suporte de (S_1,S_2), ambas passando por (P_1^{(n)}). Seja (L_j^{(n)}) a reta-suporte de (S_j), parametrizada por
[
X_j^{(n)}(t)=A_j^{(n)}+t w_j^{(n)},qquad |w_j^{(n)}|=1.
]
Denote por (t_{j,1}^{(n)}) e (t_{j,2}^{(n)}) os parâmetros de interseção com (L_1^{(n)}) e (L_2^{(n)}).

A identidade determinantal fornece
[
|t_{j,1}^{(n)}-t_{j,2}^{(n)}|
=
rac{|[u_1^{(n)},u_2^{(n)}]|,
|[A_j^{(n)},w_j^{(n)}]|}
{|[w_j^{(n)},u_1^{(n)}]|,
 |[w_j^{(n)},u_2^{(n)}]|},
]
onde (u_1^{(n)},u_2^{(n)}) são vetores unitários nas direções das duas retas iniciais. O sinal da identidade depende da ordem dos determinantes, mas a igualdade em valor absoluto é independente dessa convenção.

O numerador contém
[
|[u_1^{(n)},u_2^{(n)}]|=
sin d_pi(	heta_1^{(n)},	heta_2^{(n)})	o0.
]
Pelas hipóteses de limitação e afastamento angular, os demais fatores são uniformemente limitados e os denominadores são uniformemente positivos. Portanto
[
|t_{j,1}^{(n)}-t_{j,2}^{(n)}|	o0.
]

Como (w_j^{(n)}) é unitário, essa diferença é exatamente a distância entre os dois pontos de cruzamento medidos ao longo da reta-suporte de (S_j). Para (j=4,5,6,7,8), ambos os pontos pertencem ao interior do segmento (S_j), pois os cruzamentos exigidos são próprios.

Logo, sob as hipóteses acima, temos cinco pares de cruzamentos distintos em cada trajetória finita, cada par com distância tendendo a zero:
[
oxed{
orall jin{4,5,6,7,8},quad
operatorname{dist}(S_jcap S_1,S_jcap S_2)	o0.
}
]

## 3. O que isso não prova

- Não há contradição com a distinção dos pontos de cruzamento: pontos distintos podem ficar arbitrariamente próximos.
- Não há contradição automática com a ausência de concorrência tripla: a concorrência pode surgir apenas na configuração limite.
- A hipótese de limitação é substantiva. Sem normalização compacta e controle dos comprimentos, a conclusão não é global.
- A conclusão não força que os cinco pares coalesçam no mesmo ponto do plano. Cada segmento transversal pode encontrar a reta-limite comum em uma posição diferente.

## 4. Próxima obstrução a testar

A estrutura restante envolve simultaneamente:
1. os cinco pares de cruzamentos com (S_1,S_2);
2. os cruzamentos obrigatórios entre os segmentos (S_4,ldots,S_8), exceto pares consecutivos;
3. a distinção dos dez pontos de cruzamento e a ausência de concorrência tripla.

A questão decisiva é se essas condições admitem uma realização perturbada quando as duas retas iniciais tendem à mesma reta. O lema acima fornece condições necessárias, mas ainda não resolve a existência dessa realização.
