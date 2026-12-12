# M13 — correção da auditoria e construção ótima

## Correção importante da auditoria anterior

A conclusão anterior de que nenhuma orientação era viável estava errada. O LP original maximizava a margem comum δ. Em algumas orientações o objetivo era ilimitado; o código interpretava `result.success == False` como ausência de solução. Isso confunde `unbounded` com `infeasible`: um objetivo ilimitado pode ocorrer numa região viável.

O script `M13/scripts/auditoria_offsets_lp.py` foi corrigido para resolver um problema de viabilidade com objetivo zero. A versão anterior e o relatório anterior não devem ser usados como evidência de inviabilidade.

## Construção racional

Fixamos θ_i=(i−1)π/14 e as retas

L_i: −sin(θ_i)x + cos(θ_i)y = c_i,  i=1,...,13.

Os offsets racionais, na ordem i=1,...,13, são

0, −3565619/10000000, −23609/5000000, −3497767/10000000, 1/2500000, −694709/2000000, 3/5000000, −3221503/10000000, 43721/1250000, −2791561/10000000, 10479/125000, −2172329/10000000, 188459/1250000.

O padrão de orientação utilizado é

(−1,−1,+1,−1,+1,−1,+1,−1,+1,−1,+1,−1,+1).

## Verificação exata das incidências

Na reta L_i, a coordenada tangencial do cruzamento com L_j é

t_ij=(c_i cos(θ_j−θ_i)−c_j)/sin(θ_j−θ_i).

Com os offsets acima, o verificador SymPy exato confirma as 242 desigualdades estritas que asseguram:

- todos os cruzamentos não consecutivos de cada segmento interno ficam estritamente entre seus dois vértices consecutivos;
- todos os cruzamentos exigidos do primeiro segmento ficam estritamente de um mesmo lado do vértice P_1;
- todos os cruzamentos exigidos do último segmento ficam estritamente de um mesmo lado do vértice P_12.

Os endpoints livres P_0 e P_13 podem então ser escolhidos suficientemente além do cruzamento mais distante em cada reta extrema, de modo que todos esses cruzamentos fiquem no interior dos segmentos extremos.

O verificador também confirma exatamente que os 286 determinantes de triplas de retas são não nulos. Assim, não há concorrência de três retas; como as direções das 13 retas são distintas módulo π, os cruzamentos par a par são distintos. Os vértices consecutivos também são distintos, logo os segmentos não são degenerados.

Arquivo de verificação: `M13/verificadores/verificar_A13_exato.py`.

## Teorema

**Teorema.** Para M=13,

A_13 = sin(π/7),

e o máximo é atingido.

**Prova.** A cota superior geral já demonstrada dá A_13≤sin(π/7), pois ceil(13/2)=7. Na construção acima, as direções são θ_i=(i−1)π/14. Para quaisquer dois índices não consecutivos, a distância angular projetiva é pelo menos π/7, e há pares cuja distância é exatamente π/7. Portanto, o mínimo de |sin(θ_i−θ_j)| sobre os pares não consecutivos é sin(π/7). As 242 desigualdades estritas e os 286 determinantes não nulos certificam que os offsets definem uma trajetória admissível que realiza todos os cruzamentos próprios exigidos. Logo, a construção atinge a cota superior e A_13=sin(π/7).

## Reprodutibilidade e classificação

Esta conclusão é uma construção exata com offsets racionais e direções trigonométricas algébricas. O script usa expressões exatas do SymPy e verifica sinais estritos; não depende de tolerâncias de ponto flutuante para certificar as incidências ou a ausência de concorrência tripla.

Esta descoberta substitui a conclusão anterior de inviabilidade da configuração angular uniforme. O erro foi identificado na interpretação do status `unbounded` do solver LP.