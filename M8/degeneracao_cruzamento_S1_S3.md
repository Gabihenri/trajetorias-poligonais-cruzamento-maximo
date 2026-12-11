# M=8 — degeneração forçada do cruzamento (S1,S3)

**Classificação:** lema de obstrução para limites compactos não degenerados. Não exclui sequências quase ótimas não compactas ou com segmentos degenerando.

## Enunciado

Seja (P^{(n)}) uma sequência admissível de trajetórias com oito segmentos e
[
a(P^{(n)})	osqrt2/2.
]
Suponha que os vértices (P_0^{(n)},ldots,P_8^{(n)}) convirjam (após uma normalização euclidiana) para (P_0^ast,ldots,P_8^ast), e que os segmentos-limite (S_1^ast,S_3^ast) sejam não degenerados.

Então o cruzamento próprio de (S_1^{(n)}) com (S_3^{(n)}) necessariamente degenera: o ponto de interseção converge para o vértice (P_2^ast), extremidade inicial de (S_3^ast). Em particular, a configuração-limite não pode preservar esse cruzamento como cruzamento próprio.

## Prova

Pela rigidez angular do caso de igualdade, a sequência quase ótima satisfaz
[
d_pi(	heta_1^{(n)},	heta_2^{(n)})	o0.
]
Como (P_2^{(n)}) é a extremidade de (S_2^{(n)}) e (P_1^{(n)}) pertence à reta-suporte de (S_1^{(n)}), a convergência dos vértices implica que (P_2^ast-P_1^ast) é paralelo à direção-limite de (S_1^ast). Logo
[
P_2^astinoperatorname{supp}(S_1^ast).
]

Por outro lado, (S_3^ast) começa em (P_2^ast). A direção-limite de (S_3^ast) faz ângulo projetivo (pi/4) com a direção de (S_1^ast), pela rigidez angular. Como ambos são não degenerados, suas retas-suporte não são paralelas e sua única interseção é (P_2^ast).

Para cada n, os segmentos (S_1^{(n)}) e (S_3^{(n)}) são não consecutivos ((3-1=2)) e, portanto, cruzam propriamente. Seus pontos de cruzamento pertencem aos segmentos fechados. Qualquer limite desses pontos pertence simultaneamente a (S_1^ast) e (S_3^ast); a interseção das retas-suporte-limite é o ponto único (P_2^ast). Assim, os pontos de cruzamento convergem a (P_2^ast), que é extremidade de (S_3^ast), e não ponto interior. O cruzamento próprio não sobrevive no limite.

## Consequência

Uma sequência quase ótima não pode convergir, após normalização, para uma configuração em que (S_1^ast) e (S_3^ast) permaneçam não degenerados e todos os vértices tenham limites finitos.

Portanto, qualquer prova de (A_8=sqrt2/2) por aproximação deve permitir pelo menos uma das seguintes possibilidades:
1. perda de compacidade (algumas distâncias entre vértices divergem após a normalização);
2. degeneração de (S_1) ou (S_3) no limite;
3. outra escala de normalização em que a estrutura relevante não seja capturada por um limite euclidiano finito.

Este resultado é mais forte que a coalescência dos cruzamentos de (S_4,ldots,S_8): a própria incidência obrigatória (S_1cap S_3) colapsa para uma extremidade.

## Ressalva

O lema não prova que uma sequência quase ótima inexiste. Supremos podem ser aproximados por configurações não compactas ou degeneradas. Também não fornece, por si só, um limite superior estrito menor que (sqrt2/2).
