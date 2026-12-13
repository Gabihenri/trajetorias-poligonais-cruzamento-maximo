# M8 — modelo local de quatro cruzamentos sob perturbação

## Objetivo

Testar se os quatro cruzamentos obrigatórios entre os pares (S3,S4) e (S7,S8) produzem, isoladamente, uma contradição quando os pares tendem a duas sobreposições transversais no limite.

## Modelo explícito

Considere:

- S3 = [(-1,-1),(1,1)];
- S4 = [(1,1),(-1,-0.9)];
- S7 = [(-1,1),(1,-1)];
- S8 = [(1,-1),(-1,1.2)].

S3 e S4 compartilham (1,1). S7 e S8 compartilham (1,-1). As direções de S3 e S4 são próximas de 45 graus; as de S7 e S8 são próximas de 135 graus.

As retas-suporte são:

- S3: y=x;
- S4: y=0.95x+0.05;
- S7: y=-x;
- S8: y=-1.1x+0.1.

## Quatro interseções

1. S3 ∩ S7: (0,0).
2. S3 ∩ S8: (1/21,1/21).
3. S4 ∩ S7: (-1/39,1/39).
4. S4 ∩ S8: (1/41,3/41).

Os quatro pontos são distintos. Cada ponto pertence ao interior dos dois segmentos correspondentes, pois as abscissas estão estritamente entre -1 e 1 em todos os quatro segmentos. Como as retas de cada par são distintas e não paralelas, cada interseção é transversal. Não há concorrência tripla.

## Conclusão lógica

Este modelo demonstra que a configuração local de dois pares de segmentos consecutivos, cada par quase colinear e com vértice compartilhado, pode acomodar os quatro cruzamentos próprios e distintos entre os pares.

Portanto, a convergência dos quatro cruzamentos a um único ponto no limite não gera, por si só, contradição. Pontos de cruzamento distintos em cada configuração finita podem coalescer no limite.

O modelo é apenas local: não fornece uma trajetória completa admissível de oito segmentos e não prova que o ramo global seja realizável. As demais condições de cruzamento dos 21 pares não consecutivos, a ausência de concorrências triplas e a restrição angular global continuam por verificar.

## Próximo alvo

Incorporar as restrições dos segmentos S1, S2, S5 e S6 ao modelo local. A possível obstrução deverá surgir das posições relativas dos cruzamentos adicionais e dos vértices compartilhados, não apenas dos quatro cruzamentos (3,7), (3,8), (4,7), (4,8).
