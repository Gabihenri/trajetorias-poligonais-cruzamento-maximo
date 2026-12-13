# M8 — inversão de sentido obrigatória em P1

## Enunciado

Considere uma trajetória admissível de oito segmentos e escreva
u=P1-P0, v=P2-P1.
Seja α=arcsin(a(P)).

Para cada j=4,...,8, o segmento Sj cruza propriamente S1 e S2. Logo existem a,b∈(0,1) tais que
X=P1-a u ∈ S1,
Y=P1+b v ∈ S2,
e X,Y pertencem à reta suporte de Sj.

Assim,
Y-X=a u+b v
é paralelo a Sj.

## Lema angular

Se u·v>0, o ângulo orientado entre u e v é agudo. Como a,b>0, a direção do vetor a u+b v pertence ao cone convexo entre as direções orientadas de u e v. Portanto sua distância angular projetiva à direção de u não excede a distância projetiva entre u e v:
dπ(θj,θ1) ≤ dπ(θ1,θ2).

Mas j≥4, logo j-1≥3 e o par (1,j) é não consecutivo. Pela definição de a(P):
dπ(θj,θ1) ≥ α.

Concluímos:
u·v>0 implica dπ(θ1,θ2)≥α.

## Consequência para sequências quase ótimas

Na sequência quase ótima considerada no ramo de igualdade angular de M8, as direções projetivas de S1 e S2 convergem à mesma direção. Portanto
dπ(θ1,θ2)→0.
Ao mesmo tempo, α→π/4.

Para todos os termos suficientemente avançados, u·v não pode ser positivo. Como S1 e S2 não podem ser colineares em uma trajetória admissível (isso causaria sobreposição positiva ou alinhamento consecutivo proibido pela condição de admissibilidade), o produto escalar não pode ser zero. Logo:
(P1-P0)·(P2-P1)<0.

A trajetória necessariamente inverte o sentido de percurso em P1.

## Alcance e ressalvas

O resultado é uma condição necessária para qualquer sequência quase ótima que se aproxime do padrão angular de igualdade. Não é contradição: uma trajetória pode fazer um retorno local em P1 sem que os segmentos consecutivos se sobreponham, desde que suas retas-suporte sejam ligeiramente distintas.

A dedução usa apenas a existência dos cruzamentos próprios de Sj com S1 e S2 e a separação angular definida por a(P). Não depende de hipótese de compactação dos vértices.

## Próximo alvo

Usar o retorno obrigatório em P1 para restringir a ordem dos pontos de cruzamento sobre S1 e S2, e combinar isso com as incidências dos segmentos S3 e S4. Investigar se o retorno pode coexistir com todos os cruzamentos obrigatórios e com a ausência de sobreposições consecutivas.
