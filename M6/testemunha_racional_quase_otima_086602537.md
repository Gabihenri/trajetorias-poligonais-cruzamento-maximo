# Testemunha racional M6 quase ótima — (a(P)approx0.8660253749)

**Data:** 11/12/2026  
**Classificação:** testemunha admissível exata; otimização numérica exploratória; não é prova de otimalidade.

## 1. Origem e método

O candidato histórico reportado como 0,86598 tinha apenas vértices arredondados e não podia ser certificado. A nova busca foi feita diretamente nas seis direções e seis comprimentos dos segmentos. Para cada par não consecutivo foram impostos parâmetros de interseção (t,sin[delta,1-delta]), além de maximizar uma variável (z) limitada pelos dez senos absolutos. A otimização foi repetida com (delta=10^{-4},10^{-5},10^{-6},10^{-7}).

Valores numéricos obtidos:
| Margem (delta) | Melhor valor numérico de (z) |
|---:|---:|
| (10^{-4}) | 0.8659965430029196 |
| (10^{-5}) | 0.8660225171004464 |
| (10^{-6}) | 0.8660251151099776 |
| (10^{-7}) | 0.8660253749169324 |

A tendência é compatível com aproximação a (sqrt3/2), mas uma sequência de otimizações numéricas não prova a existência de família exata nem identifica o supremo.

## 2. Coordenadas racionais exatas da testemunha

As coordenadas foram arredondadas para 12 casas decimais e interpretadas como decimais finitos exatos, isto é, números racionais. A validação foi então refeita exatamente:

[
egin{aligned}
P_0&=(0,0),\
P_1&=(-3.573300780639,-6.833823248873),\
P_2&=(-1.524245486478,-2.915069000709),\
P_3&=(1.777631895484,-8.118873954378),\
P_4&=(-1.524246387803,-2.915069572611),\
P_5&=(4.627182022399,-2.657719482800),\
P_6&=(-7.841832470785,-3.179373169416).
end{aligned}
]
Cada coordenada acima é um decimal finito exato, não um valor de ponto flutuante aproximado.

## 3. Certificação de cruzamentos

Para os dez pares não consecutivos
[
(1,3),(1,4),(1,5),(1,6),(2,4),(2,5),(2,6),(3,5),(3,6),(4,6),
]
foram recalculados com frações exatas os quatro determinantes orientados. Em todos os pares, os produtos dos determinantes que caracterizam cruzamento próprio são estritamente negativos.

Os parâmetros afins exatos (t,s), definidos por
[
P_{i-1}+t(P_i-P_{i-1})=P_{j-1}+s(P_j-P_{j-1}),
]
são:

| Par | (t) | (s) |
|---|---:|---:|
| (1,3) | (17557076613441447597798840/41159206721018363334243317) | (5906633073005766243/41159206721018363334243317) |
| (1,4) | (2926180824636125136440043/6859868472822706679282444) | (20579600407192645164238537/20579605418468120037847332) |
| (1,5) | (5038660396977740002069/11812176158172117758757) | (10022550949747217590/41118185206597141918233117) |
| (1,6) | (4444116163809800205468373/10418376951055880165994251) | (41118175184046192171015527/83347015608447041327954008) |
| (2,4) | (7867375296373163085684802/7867377489263089207199185) | (23602130107576915736444477/23602132467789267621597555) |
| (2,5) | (6773515761194377756688/6773516705192694605997) | (2360212351885153078/23578611650775769923475557) |
| (2,6) | (5974260787246079960525878/5974263283413020929233125) | (23578609290563418038322479/47794106267304167433865000) |
| (3,5) | (943998316849309/9439980486625170694720) | (6578669778364543149/32860572073942219188320320) |
| (3,6) | (2496166940968707247/8326094487006989789439086) | (32860565495272440823777171/66608755896055918315512688) |
| (4,6) | (8326091990840048820731839/8326093654397637590470365) | (10953522929294692745291897/22202916411727033574587640) |

Todos os vinte parâmetros estão estritamente entre 0 e 1. Os dez pontos de interseção foram calculados como pares de racionais e são dois a dois distintos. Logo, a trajetória é admissível e realiza os dez cruzamentos próprios possíveis.

## 4. Funcional angular exato

Para cada par não consecutivo, o quadrado do seno absoluto é
[
rac{(u_i	imes u_j)^2}{|u_i|^2|u_j|^2}.
]
A comparação exata das dez frações mostra que o mínimo ocorre no par ((S_1,S_6)):
[
oxed{
a(P)^2=
rac{108542578294292417667828239826768947045851365051001}
{144723447373960613168090197484072760772692640918850}.
}
]
Portanto,
[
oxed{a(P)=0.8660253749169021ldots}
]
e
[
a(P)<sqrt3/2
]
por uma margem aproximada de (2.886	imes10^{-8}).

## 5. Interpretação

Esta é uma testemunha rigorosa que melhora o registro histórico 0,86598 e fica extremamente próxima do limite superior universal (sqrt3/2). Ela prova:
[
0.8660253749169021ldotsle A_6lesqrt3/2.
]
O limite inferior é certificado por uma trajetória racional específica. O limite superior é o teorema angular já registrado.

Não se conclui que (A_6=sqrt3/2). A não atingibilidade do limite continua válida; a questão em aberto é se existe uma sequência admissível com funcional tendendo a esse valor. A otimização observada, em que os parâmetros de alguns cruzamentos se aproximam das extremidades, é evidência numérica compatível com essa possibilidade, não uma demonstração.

## 6. Reprodutibilidade e cautelas

- A testemunha é reproduzível diretamente pelas coordenadas racionais decimais acima.
- As verificações de cruzamento, parâmetros interiores, distinção dos dez pontos e comparação do mínimo foram feitas com frações exatas.
- Os valores de otimização por margem (delta) são resultados numéricos de SLSQP e não certificados globais.
- O documento não substitui a prova analítica de uma família quase ótima nem a classificação global das degenerações.
