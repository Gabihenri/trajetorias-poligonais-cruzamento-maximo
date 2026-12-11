# M=8 — coalescência dos cruzamentos de S4 com S1 e S2

**Classificação:** lema quantitativo de degeneração sob hipótese de limitação. Não é uma construção quase ótima nem determina o valor de A8.

## Configuração

Translade a origem para P1. Escreva
[
S_1=[0,ell_1u],qquad S_2=[0,ell_2v],
]
onde (u,v) são vetores unitários orientados de P1 para P2 e de P1 para P2? Mais precisamente, (u) aponta de P0 para P1 e (v) de P1 para P2; a reta-suporte de S1 é a reta gerada por (u), e a de S2 é a reta gerada por (v). Os sinais dos parâmetros de interseção devem ser tratados separadamente para garantir que os pontos estejam nos interiores dos segmentos.

Seja a reta-suporte de S4 parametrizada por (X(t)=A+tw), com (w) unitário. Denote por (t_u,t_v) os parâmetros das interseções dessa reta com as retas-suporte de S1 e S2.

## Fórmula exata

Usando o determinante planar ([x,y]=x_1y_2-x_2y_1), as interseções satisfazem
[
t_u=-rac{[A,u]}{[w,u]},qquad
t_v=-rac{[A,v]}{[w,v]},
]
desde que os denominadores sejam não nulos.

Subtraindo:
[
t_u-t_v
=rac{[A,v][w,u]-[A,u][w,v]}{[w,u][w,v]}.
]
Pela identidade de Plücker em dimensão dois, o numerador é ([u,v][A,w]), com sinal dependente da ordem escolhida; em particular,
[
oxed{|t_u-t_v|=
rac{|[u,v]| |[A,w]|}{|[w,u]| |[w,v]|}.}
]

Como (|[A,w]|le|A|), obtemos
[
|t_u-t_v|
le
rac{|A|,|sindelta|}
{|sinangle(w,u)|,|sinangle(w,v)|},
]
onde (delta=d_pi(u,v)) é o menor ângulo entre as duas retas.

## Consequência para sequências quase ótimas

Se (a(P^{(n)})	osqrt2/2), então a rigidez do empacotamento angular implica
[
d_pi(	heta_1^{(n)},	heta_2^{(n)})	o0,
quad
d_pi(	heta_3^{(n)},	heta_4^{(n)})	o0,
]
e analogamente para os demais pares consecutivos.

Além disso, a direção de S4 permanece angularmente afastada das direções de S1 e S2, pois os pares (1,4) e (2,4) são não consecutivos e seus senos absolutos são pelo menos (a(P^{(n)})). Para n suficientemente grande, os denominadores da fórmula acima ficam uniformemente afastados de zero.

Assim, se (|P_3^{(n)}-P_1^{(n)}|le C), então
[
|t_u^{(n)}-t_v^{(n)}|
le C' ,d_pi(	heta_1^{(n)},	heta_2^{(n)})
longrightarrow0
]
para uma constante (C') independente de n.

Como S4 deve cruzar propriamente ambos S1 e S2, esses parâmetros correspondem a dois pontos interiores distintos de S4. Portanto, numa sequência quase ótima limitada, os dois pontos de cruzamento em S4 necessariamente coalescem.

## Interpretação e ressalvas

1. A admissibilidade exige pontos de cruzamento distintos em cada trajetória finita, mas não impõe uma separação mínima uniforme. Logo a coalescência no limite não contradiz, por si só, a admissibilidade.
2. A hipótese de limitação de (|P_3-P_1|) é essencial para esta conclusão quantitativa. Se as configurações escaparem para o infinito após a normalização escolhida, a estimativa não fornece coalescência.
3. Este lema trata apenas de S4 com S1 e S2. A mesma análise deve ser aplicada aos cruzamentos forçados envolvendo os outros pares colineares no limite.
4. O próximo obstáculo é combinar todas essas coalescências com a exigência de que os dez cruzamentos não consecutivos sejam distintos e que não haja concorrência tripla.

**Estado:** lema geométrico condicional demonstrado; construção quase ótima e valor de A8 continuam em aberto.
