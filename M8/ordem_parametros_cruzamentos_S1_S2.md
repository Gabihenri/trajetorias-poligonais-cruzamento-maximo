# M8 — ordem dos parâmetros de cruzamento com S1 e S2

## Contexto e hipóteses

Considere uma sequência quase ótima no ramo em que as direções projetivas de S1 e S2 convergem à mesma direção e, pelo lema de retorno em P1, os vetores orientados têm sentidos opostos.

Escreva:
u=P1-P0, v=P2-P1.
Escolhem-se coordenadas ortonormais:
u=(U,0), v=(-V cos δ, V sin δ),
com U,V>0 e δ→0, δ≠0 para termos suficientemente avançados.

Para j=4,...,8, os cruzamentos próprios Sj∩S1 e Sj∩S2 fornecem a_j,b_j∈(0,1):
X_j=P1-a_j u,
Y_j=P1+b_j v.
Como X_j e Y_j pertencem ao suporte de Sj, o vetor
Y_j-X_j=a_j u+b_j v
tem direção projetiva θ_j.

## Identidade exata

Escolha θ_j∈(0,π), representante da direção projetiva. Comparando as componentes do vetor a_j u+b_j v:
x=a_j U-b_j V cosδ,
y=b_j V sinδ.
Como x/y=cot θ_j, segue:
a_j U-b_j V cosδ=b_j V sinδ cot θ_j.
Portanto:
(a_j U)/(b_j V)=cosδ+sinδ cot θ_j.

## Ordenação

Pela rigidez angular do limite:
θ_4→π/4,
θ_5,θ_6→π/2,
θ_7,θ_8→3π/4.
Para termos suficientemente avançados, os grupos ficam ordenados:
θ_4<θ_5,θ_6<θ_7,θ_8.
Como cot é estritamente decrescente em (0,π), se δ>0:
(a_4 U)/(b_4 V) > (a_j U)/(b_j V) > (a_7 U)/(b_7 V), j=5,6.
Também a razão dos índices 5,6 é maior que as dos índices 7,8, e a razão do índice 4 é maior que as dos índices 5,6,7,8.
Se δ<0, todas essas desigualdades se invertem.

## Alcance

Esta é uma ordenação estrita dos parâmetros de cruzamento dos cinco segmentos com S1 e S2. Não é ainda uma contradição: razões positivas de parâmetros em (0,1) podem obedecer a essa ordem.

A dedução usa as direções efetivas θ_j de cada termo da sequência, não apenas os ângulos-limite.

## Próxima etapa

Combinar a ordenação dos parâmetros com os cruzamentos obrigatórios entre os segmentos S4,...,S8 e com os vértices compartilhados P3 e P7. Procurar uma desigualdade cíclica incompatível, ou demonstrar que o sistema de ordens continua realizável.
