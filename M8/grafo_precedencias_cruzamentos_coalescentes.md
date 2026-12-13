# M8 — grafo de precedências dos seis cruzamentos coalescentes

## Grafo de incidência

No Caso A, sob a hipótese de S4*,...,S8* não degenerados, os seis cruzamentos que convergem a P1* são:
[
X_{46},X_{47},X_{48},X_{57},X_{58},X_{68}.
]
Suas incidências são:
- S4: X46, X47, X48;
- S5: X57, X58;
- S6: X46, X68;
- S7: X47, X57;
- S8: X48, X58, X68.

Cada nó do grafo pertence a exatamente dois segmentos. A distinção de cruzamentos exige que os pontos incidentes a um mesmo segmento sejam distintos em cada configuração finita.

## Modelo afim local

Em coordenadas locais no plano, escreva os suportes finitos como retas
[
L_i^{(n)}: y=m_i^{(n)}x+b_i^{(n)}.
]
Para direções não paralelas, a abscissa da interseção é
[
x_{ij}^{(n)}=\frac{b_j^{(n)}-b_i^{(n)}}{m_i^{(n)}-m_j^{(n)}}.
]
A coordenada ao longo de L_i é obtida substituindo essa abscissa em sua equação.

As direções-limite dividem as retas em três classes:
- S4: direção pi/4;
- S5,S6: direção pi/2;
- S7,S8: direção 3pi/4.

As diferenças de inclinação dentro das classes {S5,S6} e {S7,S8} tendem a zero. Por isso, as taxas de aproximação dos numeradores e denominadores nas fórmulas de interseção são relevantes. A configuração angular-limite não determina essas taxas.

## Conclusão combinatória

O grafo de incidência, isoladamente, não fornece uma orientação obrigatória para as ordens locais. Em cada segmento, os cruzamentos incidentes são distintos e podem ser ordenados; mas não se deduz uma precedência universal apenas do fato de todos convergirem a P1*.

Uma contradição exige uma desigualdade geométrica adicional entre os parâmetros (inclinações e interceptos), não apenas a lista de incidências. Não se declara, portanto, a existência ou inexistência de ciclo impossível nesta etapa.

## Próximo passo técnico

Parametrizar as inclinações e interceptos por escalas assintóticas, respeitando as classes de direções quase paralelas. Derivar as seis interseções e testar se as condições de interioridade dos segmentos impõem desigualdades incompatíveis. A análise deve também manter a condição de que P1* é extremo em S4*,S5*,S6*,S7* e interior em S8*.
