# Auditoria independente da família-limite de M8

**Data:** 11/12/2026  
**Branch:** `m8-ordens-superiores`  
**Classificação:** verificação computacional independente do certificado polinomial; não substitui a revisão formal completa da prova angular.

## 1. Objeto

Foi revisado e executado independentemente o verificador
`M8/verificadores/verificar_familia_limite_A8.py`, reconstruindo a família a partir das coordenadas racionais publicadas em
`M8/construcao_limite_A8_raiz2_sobre_2_nao_atingido.md`.

Toda a aritmética foi exata (racionais e polinômios em epsilon), sem aproximação de ponto flutuante.

## 2. Resultado da execução independente

A reprodução independente confirmou:

- **21/21** pares não consecutivos;
- **42/42** produtos orientados com primeiro coeficiente não nulo estritamente negativo;
- **210/210** comparações de distinção entre os 21 pontos de cruzamento;
- **126/126** testes de não colinearidade de um terceiro suporte com cada ponto de cruzamento;
- **7/7** determinantes de pares consecutivos não identicamente nulos;
- **8/8** segmentos não degenerados para epsilon positivo suficientemente pequeno;
- identidade exata
  `S2(epsilon)=(3985648/1000000 epsilon,0)`.

Não foi encontrado contraexemplo algébrico nos testes executados.

## 3. Por que os testes implicam um intervalo comum

Cada condição usada é determinada por um polinômio ou numerador polinomial em epsilon. Em todos os casos de sinal, o primeiro coeficiente não nulo tem sinal estrito requerido; nos testes de distinção e não concorrência, o polinômio relevante não é identicamente nulo. Como a lista é finita, existe um epsilon_0 positivo comum suficientemente pequeno para que todas as condições permaneçam simultaneamente válidas em (0<epsilon<epsilon_0).

Assim, o certificado estabelece uma família admissível para todo epsilon positivo suficientemente pequeno, não apenas para uma amostra numérica.

## 4. Consequência para o funcional

Os vetores-limite dos oito segmentos têm direções projetivas
[
(0,0,pi/4,pi/4,pi/2,pi/2,3pi/4,3pi/4).
]
Logo, a família satisfaz
[
lim_{epsilon	o0^+}a(P(epsilon))=sin(pi/4)=sqrt2/2.
]
Com a cota superior angular (A_8lesqrt2/2), conclui-se
[
A_8=sqrt2/2.
]

A não atingibilidade é uma afirmação separada e depende da hipótese de admissibilidade que proíbe sobreposição colinear entre segmentos consecutivos. Sob essa definição, a prova geométrica registrada em `M8/nao_atingibilidade_limite_sqrt2_2.md` exclui o máximo.

## 5. Limites desta auditoria

Esta execução verifica a família e os predicados algébricos listados. Ela não constitui, por si só:

1. uma revisão independente linha a linha da prova da cota superior;
2. uma prova de novidade em relação à literatura;
3. uma validação de outros valores (M);
4. uma autorização para incorporar ou mesclar esta branch na branch de publicações.

## 6. Estado editorial

A documentação histórica de M8 foi corrigida para não manter simultaneamente a afirmação antiga de que o supremo estava em aberto e o resultado posterior de fechamento. A branch de publicações `integracao/quarto-publicacoes` ainda precisa receber a atualização editorial por procedimento separado; nenhuma mesclagem foi realizada.
