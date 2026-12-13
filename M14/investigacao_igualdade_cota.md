# M14 — registro histórico da investigação de igualdade (superado pelo teorema geral)

## Correção de estado — 13/12/2026

O teorema geral agora determina \(A_{14}=\\sin(\\pi/7)\), com supremo não atingido. Esta investigação é um registro histórico da tentativa de igualdade. A sequência de direções igualmente espaçadas \(\\theta_i=(i-1)\\pi/14\) não atinge a cota: o par não consecutivo \((S_1,S_{14})\) tem distância projetiva \(\\pi/14\). Portanto, mesmo que os offsets tornem a trajetória admissível, seu funcional é no máximo \(\\sin(\\pi/14)\), e não \(\\sin(\\pi/7)\). Ver [teorema geral](../TEOREMA_GERAL_VALOR_EXATO_A_M.md).

## Cota superior já disponível

A cota geral provada para todo M >= 3 é

A_M <= sin(pi / ceil(M/2)).

Logo,

A_14 <= sin(pi/7).

## Candidato angular

Considere 14 direções de retas-suporte

theta_i = (i-1)pi/14,  i=1,...,14.

Para qualquer par não consecutivo, |i-j| >= 2. A distância angular projetiva entre essas direções é

min(|i-j|pi/14, pi-|i-j|pi/14) >= pi/7.

Há pares não consecutivos com distância exatamente pi/7. Portanto, se for possível escolher offsets e endpoints que produzam uma trajetória admissível com essas 14 direções, o valor angular será exatamente sin(pi/7), atingindo a cota superior.

Essa observação reduz a questão de igualdade a um problema de existência geométrica: encontrar offsets c_i para as retas

L_i: -sin(theta_i)x + cos(theta_i)y = c_i

tais que, tomando P_i = L_i intersect L_{i+1} como vértices internos, todos os cruzamentos de pares não consecutivos ocorram no interior dos segmentos correspondentes, sem concorrência tripla.

## Formulação das verificações

Na coordenada tangencial da reta L_i, o cruzamento com L_j tem coordenada

t_ij = (c_i cos(theta_j-theta_i)-c_j)/sin(theta_j-theta_i).

Para cada segmento interno i=2,...,13, os cruzamentos com todas as retas L_j, j diferente de i-1,i,i+1, devem ficar estritamente entre os parâmetros dos vértices L_i intersect L_{i-1} e L_i intersect L_{i+1}. Nas duas retas extremas, os endpoints livres podem ser prolongados, desde que todos os cruzamentos exigidos estejam num intervalo finito do mesmo lado do vértice interno.

A admissibilidade também exige:
- todos os segmentos não degenerados;
- ausência de concorrência de quaisquer três retas-suporte;
- cruzamentos exigidos distintos e próprios;
- desigualdades estritas, não apenas satisfeitas dentro de tolerância numérica.

## Método de busca e cautelas

1. Usar LPs de viabilidade para os offsets, com objetivo zero. Não interpretar status `unbounded` como inviabilidade: um objetivo ilimitado pode corresponder a uma região viável.
2. Explorar padrões de sinais/orientações e registrar separadamente inviabilidade certificada, viabilidade numérica e construção racional certificada.
3. Após encontrar candidato numérico, procurar offsets racionais próximos.
4. Verificar com SymPy exato todas as desigualdades de incidência e todos os determinantes de triplas. Para 14 retas há C(14,3)=364 triplas.
5. Somente declarar A_14 = sin(pi/7) depois de uma construção admissível exata ou de um argumento rigoroso equivalente.

## Relação com M13

O caso M13 já possui construção racional exata e verificador independente em `M13/verificadores/verificar_A13_exato.py`. O documento M13 mostrou que a interpretação incorreta de `unbounded` como inviabilidade pode eliminar candidatos válidos; essa falha não deve ser repetida.

## Classificação atual

- Cota superior: demonstrada, A_14 <= sin(pi/7).
- Configuração angular candidata: demonstrada como suficiente para atingir a cota no funcional, caso seja geometricamente realizável.
- Existência de offsets admissíveis para M14: em aberto.
- Valor exato: determinado pelo teorema geral; o supremo não é atingido.
- A configuração angular igualmente espaçada acima não atinge a cota por causa do par não consecutivo de extremidades.
- Novidade bibliográfica: não avaliada nesta etapa.
