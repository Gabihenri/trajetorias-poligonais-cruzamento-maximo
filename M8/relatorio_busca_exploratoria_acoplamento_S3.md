# M8 — relatório exploratório da busca acoplada S3

## Objetivo

Testar se o subsistema dos seis cruzamentos finais pode ser acoplado aos cruzamentos de (S_3) com (S_5,S_6,S_7,S_8), no ramo (H_3<0), com direções estritamente ordenadas
[
r_4>r_5>r_6>r_7>r_8>0.
]

## Procedimento numérico

Foi realizada uma busca aleatória exploratória de 200.000 tentativas. Em cada tentativa:
1. foram sorteados cinco valores positivos distintos em ordem decrescente para (r_4,ldots,r_8);
2. foram sorteados (q_4,ldots,q_8>0) em escala logarítmica;
3. foi sorteado (H_3<0) e escolhido (V>\max q_j);
4. foram calculadas as alturas compartilhadas (H_4,ldots,H_7);
5. foram testados os sinais alternados e a interioridade de (q_4,ldots,q_7);
6. foi procurado um (H_8>q_8) que satisfizesse as 24 comparações dos seis cruzamentos finais;
7. foram calculadas as interseções (H_{3j}), (j=5,ldots,8), e testada sua interioridade simultânea em (S_3) e (S_j).

## Contagens observadas

| Etapa | Tentativas aprovadas |
|---|---:|
| Sinais alternados de (H_4,ldots,H_7) | 21.623 |
| Sinais + interioridade de (q_4,ldots,q_7) | 19.358 |
| Etapas anteriores + seis cruzamentos finais | 5.156 |
| Todas as condições de (S_3\cap S_j), (j=5,ldots,8) | 0 |

Na etapa de acoplamento, todas as 5.156 candidatas falharam primeiro no teste (S_3\cap S_5). Não se observou falha inicial em (S_3\cap S_6), (S_3\cap S_7) ou (S_3\cap S_8), porque o teste parava no primeiro cruzamento impossível.

## Estatuto lógico

Este é um resultado **exploratório e dependente da distribuição de amostragem**, não uma prova de impossibilidade. A busca:
- cobre apenas a célula de ordem total estritamente decrescente;
- não cobre paredes (r_i=r_j);
- não é uma enumeração exaustiva nem um certificado de Farkas/Gordan;
- usa uma busca finita por (H_8), não uma prova analítica de inexistência;
- não exclui outras distribuições dos parâmetros.

A observação motiva isolar analiticamente (S_3\cap S_5). O alvo imediato é combinar (D_5<0) e (H_{35}\in I_5) com as condições que já definem (H_5<0), (q_5\in I_5) e os cruzamentos finais. Qualquer conclusão global exige uma demonstração independente da busca numérica.
