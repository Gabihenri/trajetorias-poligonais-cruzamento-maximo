# M=13 — redução combinatória das orientações do LP

## Resultado

Na hipótese de igualdade angular com direções uniformes, o lema de alternância das inclinações duais força o padrão de orientação dos 11 segmentos internos. Assim, em vez de enumerar livremente 2^13=8192 padrões de sinais no LP, bastam no máximo 8 padrões candidatos: duas escolhas para o sinal inicial da alternância interna e duas escolhas independentes para cada um dos dois segmentos extremos.

## Justificativa

Na representação dual, Q_i=(m_i,b_i), m_1<...<m_13, defina d_i=s_{i,i+1}. A coordenada do cruzamento das retas-suporte i e j ao longo da reta i é t_ij=-s_ij.

Para um segmento interno i, as duas extremidades do intervalo admissível são os cruzamentos com as retas i-1 e i+1. Suas coordenadas são

t_{i,i-1}=-d_{i-1},   t_{i,i+1}=-d_i.

O sinal da ordem dessas duas extremidades é, portanto, o sinal de d_{i-1}-d_i (com a convenção de sinal do LP ajustada pela ordem t_{ij}-t_{i,i-1} e t_{i,i+1}-t_{ij}).

O lema registrado em M13/alternancia_inclinacoes_consecutivas.md estabelece que, sob a hipótese geométrica de igualdade, D está estritamente entre d_{i-1} e d_i para cada i=2,...,12. Consequentemente, d_{i-1}-D e d_i-D têm sinais opostos. Logo, o sinal de d_{i-1}-d_i é o sinal de d_{i-1}-D, e esses sinais alternam com i.

Portanto, as escolhas de orientação dos 11 segmentos internos são determinadas por uma única escolha binária (o sinal de d_1-D). Os dois segmentos extremos ainda têm condições unilaterais próprias; sem deduzir restrições adicionais para eles, mantemos duas escolhas para cada extremo. O total de padrões candidatos é, assim, no máximo 2×2×2=8.

## Consequência computacional

A enumeração de 8192 orientações do script M13/scripts/auditoria_offsets_lp.py pode ser substituída, para a hipótese de direções uniformes, por uma enumeração restrita a esses oito padrões. Isso reduz substancialmente a busca por certificados duais exatos.

Este argumento não demonstra que qualquer um dos oito padrões seja inviável. A redução é uma condição necessária; ainda é preciso testar os sistemas restantes, preferencialmente em aritmética exata no campo real ciclotômico. Tampouco resolve a possibilidade de uma família de trajetórias com direções variáveis que se aproxime da configuração uniforme. O valor de A_13 permanece em aberto.