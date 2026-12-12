# M=13 — alternância obrigatória das inclinações consecutivas

## Enunciado

Considere pontos duais Q_i=(m_i,b_i), i=1,...,13, com m_1<...<m_13. Defina

d_i=(b_{i+1}-b_i)/(m_{i+1}-m_i), i=1,...,12,

e a inclinação da corda extrema

D=(b_13-b_1)/(m_13-m_1).

Se, para cada ponto interno Q_i, as inclinações das cordas Q_iQ_1 e Q_iQ_13 estiverem estritamente entre d_{i-1} e d_i, então

min(d_{i-1},d_i)<D<max(d_{i-1},d_i), para i=2,...,12.

Em particular, (d_{i-1}-D)(d_i-D)<0 para todo i=2,...,12. Logo, as doze inclinações consecutivas alternam estritamente de lado em relação a D.

## Demonstração

Fixe i entre 2 e 12. Ponha

x=m_i-m_1>0, y=m_13-m_i>0,

u=(b_i-b_1)/(m_i-m_1), v=(b_13-b_i)/(m_13-m_i).

Por hipótese de interioridade no ponto Q_i, u e v pertencem ambos ao intervalo aberto cujos extremos são d_{i-1} e d_i.

Por decomposição da diferença total,

D=(x u+y v)/(x+y).

Como x e y são positivos e u,v pertencem ao mesmo intervalo aberto, sua média ponderada D também pertence a esse intervalo. Isso prova a desigualdade. O produto negativo é equivalente a D estar estritamente entre os dois extremos.

## Normalização

Substituir cada b_i por b_i-D m_i não altera as diferenças de inclinação entre cordas que compartilham o ponto, e transforma a inclinação extrema D em zero. Nessa normalização, d_1,...,d_12 têm sinais estritamente alternados.

## Alcance e limitações

A conclusão é uma condição necessária exata para a configuração dual com direções fixas. Não prova que essa configuração seja impossível: sequências alternadas de inclinações existem. Ainda é necessário combinar a alternância com as demais condições de interioridade para cordas Q_iQ_j, incluindo as condições unilaterais dos extremos.

Também não exclui uma família de trajetórias cujas direções variem e apenas se aproximem da configuração angular uniforme. Portanto, não determina A_13 nem sua atingibilidade.

## Próximo passo

Combinar a alternância com as condições para cordas de comprimento dois e três na ordem dos índices, procurando uma desigualdade cíclica incompatível ou um certificado exato de inviabilidade.