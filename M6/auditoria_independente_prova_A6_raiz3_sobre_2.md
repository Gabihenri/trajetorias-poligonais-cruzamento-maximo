# Auditoria independente da prova de A6 = sqrt(3)/2

**Data:** 11/12/2026  
**Classificação:** reprodução independente dos testes simbólicos e auditoria lógica da construção.  
**Escopo:** família interpolante, cruzamentos, não concorrência tripla, segmentos não degenerados, transformação linear e dependência da definição de admissibilidade.

## 1. Reprodução independente

O script `M6/verificar_familia_interpolante.py` foi reimplementado e executado independentemente com SymPy, usando as sete coordenadas decimais finitas como racionais exatos e a mesma definição da família.

Resultados:
- 10 pares não consecutivos examinados;
- 40 determinantes de orientação;
- sinais confirmados para cada par;
- contagem exata de raízes em (0<e<1): zero para cada um dos 40 determinantes;
- 20 trios de retas-suporte examinados;
- todos os 20 determinantes de concorrência são polinômios não nulos;
- contagem exata de raízes em (0<e<1): zero para cada um dos 20 determinantes.

Os sinais reproduzidos são:
| Par | Sinais dos quatro determinantes |
|---|---|
| (1,3) | − + + − |
| (1,4) | + − − + |
| (1,5) | − + + − |
| (1,6) | + − − + |
| (2,4) | − + + − |
| (2,5) | + − − + |
| (2,6) | − + + − |
| (3,5) | − + + − |
| (3,6) | + − − + |
| (4,6) | − + + − |

A contagem foi refeita por `sympy.polys.polytools.count_roots` após remover a potência máxima de (e) e os fatores (e-1). Como o polinômio reduzido não se anula em (e=0), zero raízes contadas em ([0,1]) após a remoção dos fatores de (e=1) implica ausência de raízes em ((0,1)).

## 2. Segmentos não degenerados e pares consecutivos

As seis diferenças (P_i(e)-P_{i-1}(e)) foram examinadas. Os segmentos 1, 3 e 5 são constantes e não nulos; os quadrados das normas dos segmentos 2, 4 e 6 são quadráticas estritamente positivas para (ein[0,1]), sem raízes reais. Logo não há segmento degenerado.

Também foram calculados os determinantes entre vetores consecutivos. Nenhum deles se anula em (0<ele1). Portanto, nenhum par consecutivo é colinear nesse intervalo. A família não introduz sobreposição colinear entre segmentos consecutivos.

## 3. Transformação linear

A recomputação racional exata fornece:
[
alpha=-rac{32860572073942219188320320}{41159206721018363334243317},
]
[
eta=rac{41118185206597141918233117}{41159206721018363334243317}.
]
Ambos são não nulos, e (det(u,v)
e0). A ação
[
Tu=-2eta(1,0),qquad Tv=alpha(1,sqrt3)
]
define uma transformação linear invertível. Como (w=alpha u+eta v),
[
Tw=alphaeta(-1,sqrt3).
]
As direções projetivas são exatamente (0,pi/3,2pi/3).

Uma transformação linear invertível preserva os sinais de incidência até um fator comum (det T), e portanto preserva cruzamentos próprios, não concorrência, distinção dos pontos e não degeneração. O limite do funcional transformado é (sqrt3/2).

## 4. Auditoria lógica da não atingibilidade

A prova de não atingibilidade compara quatro trios independentes:
[
(1,3,5), (1,3,6), (1,4,6), (2,4,6).
]
Se o valor do funcional fosse (sqrt3/2), cada trio teria três direções equiespaçadas no círculo projetivo. A unicidade da terceira direção dado um par equiespaçado força:
[
	heta_1equiv	heta_2,quad
	heta_3equiv	heta_4,quad
	heta_5equiv	heta_6pmodpi.
]
Os segmentos (S_3,S_4) ficam sobre a mesma reta e compartilham (P_3). A admissibilidade impede que seus interiores se sobreponham. Porém, (S_1) deve cruzar propriamente ambos; como sua direção não é paralela à reta comum, a interseção com essa reta é um único ponto e teria de pertencer aos interiores de ambos os segmentos, contradição.

**Dependência formal:** esta demonstração usa que a definição proíbe sobreposição colinear também entre segmentos consecutivos. A formulação consolidada do projeto diz genericamente “não há sobreposições colineares”, o que inclui pares consecutivos. Se o documento normativo vigente restringir a proibição a pares não consecutivos, a prova de não atingibilidade precisará de revisão. Essa convenção deve permanecer escrita explicitamente na definição formal.

## 5. Conclusão auditada

Sob a definição de admissibilidade acima:
[
oxed{A_6=\frac{\sqrt3}{2},quad\text{supremo não atingido}.}
]
A construção do limite inferior e sua admissibilidade foram reproduzidas independentemente. O limite superior e a não atingibilidade dependem das demonstrações geométricas registradas em `limite_superior_A6_raiz3_2.md` e `nao_atingibilidade_limite_raiz3_2.md`.

A conclusão não deve ser extrapolada automaticamente para (M=8). O próximo caso exige nova prova de limite superior e uma família admissível própria.
