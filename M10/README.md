# M10 — dez segmentos

## Correção editorial — 13/12/2026

A classificação vigente decorre do teorema geral: \(A_{10}=\sin(\pi/5)\), mas o supremo **não é atingido**. A antiga afirmação de que a construção igualmente espaçada atinge a cota estava incorreta: para \(\theta_i=(i-1)\pi/10\), o par não consecutivo \((S_1,S_{10})\) tem distância projetiva \(\pi/10\), não \(\pi/5\). Assim, essa construção, mesmo quando admissível, tem funcional \(a(P)=\sin(\pi/10)\) e não prova atingibilidade.

O resultado correto é o caso M=10 de [TEOREMA_GERAL_VALOR_EXATO_A_M.md](../TEOREMA_GERAL_VALOR_EXATO_A_M.md). Os artefatos abaixo são preservados como histórico da tentativa anterior; seus certificados geométricos não certificam a alegação angular antiga.

## Artefatos históricos

- Demonstração anterior, com a alegação de atingibilidade agora corrigida: [demonstracao_A10_sin36_atingido.md](demonstracao_A10_sin36_atingido.md)
- Verificador simbólico da configuração: [verificar_A10.py](verificadores/verificar_A10.py)
- Auditoria da primeira construção simétrica: [auditoria_primeira_construcao_simetrica.md](auditoria_primeira_construcao_simetrica.md)
