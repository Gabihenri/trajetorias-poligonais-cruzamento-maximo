# M=8 — ordem unilateral dos pontos-limite Q5,...,Q8

**Classificação:** lema geométrico condicional para limites compactos; não determina o supremo.

## Hipóteses

Considere uma sequência admissível quase ótima (a(P^{(n)})\to\sqrt2/2), normalizada e convergente em vértices. Suponha:
1. (S_3^ast) é não degenerado;
2. os pontos de coalescência (Q_j=lim(S_j^{(n)}\cap S_1^{(n)})=lim(S_j^{(n)}\cap S_2^{(n)})) existem para (j=5,6,7,8);
3. as direções-limite são as impostas pela rigidez: (S_3^ast) tem direção (45^\circ) módulo (180^\circ), (S_5^ast,S_6^ast) têm direção (90^\circ), e (S_7^ast,S_8^ast) têm direção (135^\circ).

## Enunciado

Os quatro pontos (Q_5,Q_6,Q_7,Q_8) pertencem à mesma semirreta fechada de (L) com origem em (P_2^ast), onde (L) é a reta-limite comum de (S_1,S_2).

## Prova

Escolha coordenadas ortonormais com (P_2^ast=(0,0)) e (L) como eixo (x). Como a direção de (S_3^ast) faz (45^\circ) com (L), sua reta-suporte é (y=x) ou (y=-x). Refletindo o eixo (y), se necessário, podemos tomar (y=x).

Como (S_3^ast) começa em (P_2^ast) e é não degenerado, existe (r\ne0) tal que
[
S_3^ast=\{(t,t):t\text{ entre }0\text{ e }r\}.
]

Escreva (Q_j=(q_j,0)). A reta-suporte de (S_5^ast) ou (S_6^ast) é vertical, pois sua direção-limite é (90^\circ). Sua interseção com (y=x) é ((q_j,q_j)). Como (S_3^{(n)}) e (S_j^{(n)}) cruzam propriamente para (j=5,6), qualquer limite dos pontos de cruzamento pertence a (S_3^ast\cap S_j^ast). A interseção das retas-suporte-limite é única, logo ((q_j,q_j)in S_3^ast). Portanto (q_j) está entre (0) e (r).

Para (j=7,8), a reta-suporte de (S_j^ast) tem inclinação (-1) e passa por (Q_j=(q_j,0)), isto é, (y=-x+q_j). Sua interseção com (y=x) é ((q_j/2,q_j/2)). Novamente, o cruzamento obrigatório de (S_3^{(n)}) com (S_j^{(n)}) converge para essa interseção, que deve pertencer a (S_3^ast). Logo (q_j/2) está entre (0) e (r), e (q_j) tem o mesmo sinal de (r) (ou é zero).

Conclui-se que (q_5,q_6,q_7,q_8) pertencem todos ao intervalo fechado com extremidade (0) e (r). Em particular, estão na mesma semirreta fechada de (L) a partir de (P_2^ast).

## Observações

- A conclusão usa que (S_3^ast) é não degenerado. Se ele degenera, o argumento não fornece uma semirreta não trivial.
- Os pontos (Q_j) podem coincidir entre si ou com (P_2^ast) no limite. Isso não viola a distinção de cruzamentos nas trajetórias finitas.
- O lema usa os cruzamentos obrigatórios (S_3\times S_j) para (j=5,6,7,8), e complementa as cinco coalescências com (S_1,S_2).
- A restrição de mesma semirreta é necessária, mas ainda não produz contradição.

## Próximo teste

Combinar a ordem (q_5,q_6,q_7,q_8\in[\min(0,r),\max(0,r)]) com os cruzamentos entre (S_5,S_7), (S_5,S_8), (S_6,S_7) e (S_6,S_8), exigindo que os pontos de interseção pertençam aos segmentos-limite e não se confundam com os pontos-limite dos cruzamentos com (S_3).
